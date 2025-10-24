# src/inference.py

import onnx
import onnxruntime as rt
import numpy as np
from src.utilities import moving_average

def load_onnx_model(model_path):
    return rt.InferenceSession(model_path)

def run_inference(session, tensor_data):
    input_name = session.get_inputs()[0].name
    predictions = session.run(None, {input_name: tensor_data.astype(np.float32)})[0]
    return predictions

def calculate_mse_onnx(predictions, data):
    return np.mean(np.power(data - predictions, 2), axis=(1, 2, 3))

def evaluate_onnx_model(session, tensor_test, tensor_anomaly):
    pred_test = run_inference(session, tensor_test)
    pred_anomaly = run_inference(session, tensor_anomaly)

    mse_normal = calculate_mse_onnx(pred_test, tensor_test)
    mse_abnormal = calculate_mse_onnx(pred_anomaly, tensor_anomaly)

    average_mse_normal = moving_average(mse_normal)
    average_mse_abnormal = moving_average(mse_abnormal)

    return average_mse_normal, average_mse_abnormal
