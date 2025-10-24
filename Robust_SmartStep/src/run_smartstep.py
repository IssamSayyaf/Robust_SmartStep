# -*- coding: utf-8 -*-
import os.path

import pandas as pd
import numpy as np
from tqdm import tqdm

from src.input_data.DataConnector import DataConnector
from src.features.feature_engineering import FeaturesCalculator
from src.models.LGBM import LGBM_ONNX_Inference
from src.decision.decision import DecisionProcess, IsStep
from src.utils import filter_signal, background

import tf2onnx
import matplotlib.pyplot as plt
from src.inference import load_onnx_model, evaluate_onnx_model
import onnx  # Add this import statement
# Add model directory to Python path
import libs.anomaly_detection_module as adm  # Designed by ISSAM :)

onnx_model_path="model/dense_autoencoder.onnx"
session = load_onnx_model(onnx_model_path)

# windows_size=200
# overlap_windows=20
# FFT_size=50
# FFT_Overlap=5
# averaging_window_second = 1
# # Assuming anomaly_detection_module is used here with cleaned CSV files
# tensor_train = adm.Train.process_csv_to_tensor(train_data_path,windows_size,overlap_windows,FFT_size,FFT_Overlap)
# tensor_test = adm.Train.process_csv_to_tensor(test_data_path,windows_size,overlap_windows,FFT_size,FFT_Overlap)
# tensor_anomaly = adm.Train.process_csv_to_tensor(anomaly_data_path,windows_size,overlap_windows,FFT_size,FFT_Overlap)
window_size = 200
shift_size = 20
threshold_1_sec= 0.0028
FFT_SIZE=50
FFT_OVERLAP=5

averaging_window_second = 1
batch_size = averaging_window_second * (window_size / shift_size)*0.5


def accumulate_errors(error, error_list, batch_size, last_average):
    """
    Accumulate errors and calculate the average every `batch_size` iterations.
    
    :param error: Current error (MSE or other error metric)
    :param error_list: List to store the errors
    :param batch_size: The size of batches over which to calculate the average
    :param last_average: The previous average error, to retain until a new one is calculated
    :return: The average error if `batch_size` is reached, otherwise the previous average
    """
    error_list.append(error)

    # Once batch_size is reached, calculate and return the average
    if len(error_list) == batch_size:
        average_error = sum(error_list) / len(error_list)
        error_list.clear()  # Clear the list for the next batch
        return average_error
    else:
        return last_average  # Return the previous average if batch is incomplete

@background
def run_smartstep_batch_wrap(*args, **kwds):
    return run_smartstep(*args, **kwds)


def run_smartstep(input_data_streamer: DataConnector, model_acc_fname: str, model_gyro_fname: str,
                  output_fname: str, debug=True):
    # be sure that output dir exists, otherwise create it
    output_dirname = os.path.dirname(output_fname)
    if not os.path.exists(output_dirname):
        os.makedirs(output_dirname, exist_ok=True)
    buffer = []
    anomaly_count = 0
    average_error = 0.0
    error_list = []  # To accumulate errors over batches
    # FIXME: a pipeline style should be implemented here, having (1) feature engineering, (2) prediction, (3) decision
    ####   build predictors   ####
    feature_calculator = FeaturesCalculator()
    model = LGBM_ONNX_Inference(model_acc_fname=model_acc_fname, model_gyro_fname=model_gyro_fname)
    # FIXME: init_step_dt should be hyperparameters already optimized. sample_freq should fitted at training (fit) when giving input data
    decision_process = DecisionProcess(prob_threshold=0.5, init_step_dt=0.4, sample_freq=100.)
    is_step = IsStep()

    # ------ Intialisation of results vectors
    res = []
    val_names = ['Time', 'Accx', 'Accy', 'Accz', 'acc_norm', 'Gyrx', 'Gyry', 'Gyrz', 'gyro_norm', 'prob_acc',
                 'prob_gyro', 'model_used']
    if debug:
        val_names.extend(['step'])
        val_names.extend(['stepAD'])
        val_names.extend(['MSE'])
    tmp = pd.Series(index=val_names)

    # ------ Loop on time
    # Iterate through the data stream
    for t, data in tqdm(enumerate(input_data_streamer)):
        # print("data \n", data)
        acc_data = [data['Accx'], data['Accy'], data['Accz']]  # Store only the values
        buffer.append(acc_data)  # Add the values to the buffer

        # Process the window once we have enough samples
        if len(buffer) == window_size:
            # Convert buffer to a NumPy array
            window_data = np.array(buffer)
            
            # Pass the window_data to C++ process_window function
            result = adm.Train.process_window_realtime(window_data, FFT_SIZE, FFT_OVERLAP)
            # print("result \n", result)
            mse = evaluate_onnx_model(session, result)
            # Accumulate the error and print the average every batch_size iterations
            average_error = accumulate_errors(mse, error_list, batch_size, average_error)
            tmp['MSE'] = average_error
            # if average_error is not None:
            #     print(f"Average error over last {batch_size} batches: {average_error}")

            # (Optional) Process the result from C++ function in Python
            # For example: handle the result, log it, etc.
            # print("average_mse_normal_onnx \n", average_mse_normal_onnx)

            # Shift the window by removing the first `shift_size` samples
            buffer = buffer[shift_size:]
        features = feature_calculator.transform(data)
        tmp['prob_acc'], tmp['prob_gyro'] = model.predict_proba(features)
        
        tmp['model_used'] = decision_process.predict(tmp[["prob_acc", 'prob_gyro']])
        if debug:
            tmp['step'] = is_step.predict(tmp['model_used'])
        if(tmp['model_used'] > 0):
            # print("Step detected")
            # Check if average_error is not None before proceeding
            if average_error is not None:
                print(f"Average Error is available: {average_error}")
                if float(average_error) > threshold_1_sec:
                    print("Anomaly detected")
                    tmp['stepAD'] = 0
                else:
                    tmp['stepAD'] = 1
                    anomaly_count += 1
            else:
                tmp['stepAD'] = 0
                print("Average Error is not available yet, waiting for more data")
        else:
            tmp['stepAD'] = 0
        # store input signal
        tmp[['Time', 'Accx', 'Accy', 'Accz', 'Gyrx', 'Gyry', 'Gyrz']] = data[
            ['Time', 'Accx', 'Accy', 'Accz', 'Gyrx', 'Gyry', 'Gyrz']].copy().values
        tmp['acc_norm'] = np.linalg.norm(tmp[['Accx', 'Accy', 'Accz']])
        tmp['gyro_norm'] = np.linalg.norm(tmp[['Gyrx', 'Gyry', 'Gyrz']])
        res.append(tmp.copy())  # make a copy to avoid data to be overwritten as we use the same tmp object at each loop

    # ------ stack results for writting in file
    res = pd.concat(res, axis=1).T

    # TODO: should be get from cpp Features object (modify cpp accordingly)
    # compute norms for filtered acc and filtered gyro
    data_acc = res[['Accx', 'Accy', 'Accz']].values
    data_gyro = res[['Gyrx', 'Gyry', 'Gyrz']].values
    acc_filtered = filter_signal(data_acc)
    gyro_filtered = filter_signal(data_gyro)
    acc_norm_filtered = np.linalg.norm(acc_filtered, axis=1)
    gyro_norm_filtered = np.linalg.norm(gyro_filtered, axis=1)

    res['acc_norm_filtered'] = acc_norm_filtered
    res['gyro_norm_filtered'] = gyro_norm_filtered

    print('Detected Steps: ', sum(res["model_used"] > 0))
    print('Skipped Steps: ', decision_process.steps_skipped)
    print('Robust Steps: ', anomaly_count)
    # ------ write results
    res.to_csv(output_fname, header=True, index=False)
    return
