# src/main.py
import os
import sys
sys.path.append(os.path.join(os.path.dirname((__file__)), 'build'))
sys.path.append(os.path.join(os.path.dirname((__file__))))
import numpy as np
from sklearn.model_selection import train_test_split
from src.evaluation import plot_loss, calculate_mse, evaluate_model
from src.autoencoder import build_dense_autoencoder
from src.utilities import moving_average, check_python_version, check_required_libraries
from src.inference import load_onnx_model, evaluate_onnx_model
import pandas as pd
import tensorflow as tf  # Import TensorFlow
from src.inference import load_onnx_model, evaluate_onnx_model
import tf2onnx
import matplotlib.pyplot as plt
import onnx  # Add this import statement
# Add model directory to Python path
import anomaly_detection_module as adm  # Designed by ISSAM :)



if __name__ == "__main__":
    # Check Python version
    # check_python_version()

    # Check if required libraries are installed and have the correct versions
    # check_required_libraries('requirements.txt')
    # Base directory for data
    # Check if GPU is available
    print("Num GPUs Available: ", len(tf.config.list_physical_devices('GPU')))
    gpus = tf.config.experimental.list_physical_devices('GPU')
    if gpus:
        try:
            for gpu in gpus:
                tf.config.experimental.set_memory_growth(gpu, True)
        except RuntimeError as e:
            print(e)
    base_data_dir = os.path.join(os.path.dirname((__file__)), 'dataset')
    
    # Construct paths to data files
    train_data_path = os.path.join(base_data_dir, 'train.csv')
    anomaly_data_path = os.path.join(base_data_dir, 'anomaly.csv')
    test_data_path = os.path.join(base_data_dir, 'test.csv')
    print(train_data_path)
    windows_size=200
    overlap_windows=20
    FFT_size=50
    FFT_Overlap=5
    averaging_window_second = 1
    # Assuming anomaly_detection_module is used here with cleaned CSV files
    tensor_train = adm.Train.process_csv_to_tensor(train_data_path,windows_size,overlap_windows,FFT_size,FFT_Overlap)
    tensor_test = adm.Train.process_csv_to_tensor(test_data_path,windows_size,overlap_windows,FFT_size,FFT_Overlap)
    tensor_anomaly = adm.Train.process_csv_to_tensor(anomaly_data_path,windows_size,overlap_windows,FFT_size,FFT_Overlap)
    input_shape = tensor_train.shape[1:]  # Skip the first dimension (batch size)
    print("Sample shape:", input_shape)

    
    # Build and train the autoencoder
    dense_autoencoder = build_dense_autoencoder(input_shape)
    dense_autoencoder.summary()

    X_train, X_val = train_test_split(tensor_train, test_size=0.1, random_state=42)
    history = dense_autoencoder.fit(
        X_train, X_train,
        epochs=30,
        batch_size=64,
        shuffle=True,
        validation_data=(X_val, X_val),
        callbacks=[
            tf.keras.callbacks.EarlyStopping(
                monitor='val_loss',
                patience=3,
                restore_best_weights=True
            )
        ]
    )

    def plot_loss(history):
        plt.figure(figsize=(10, 6))
        plt.plot(history.history['loss'], label='Training Loss')
        plt.plot(history.history['val_loss'], label='Validation Loss')
        plt.xlabel('Epochs')
        plt.ylabel('Loss')
        plt.title('Training and Validation Loss')
        plt.legend()
        plt.show()


    # Evaluate the model
    mse_normal = calculate_mse(dense_autoencoder, tensor_test)
    mse_abnormal = calculate_mse(dense_autoencoder, tensor_anomaly)

    # averaging=averaging_window_second*(windows_size/overlap_windows)
    # average_mse_normal = moving_average(mse_normal,averaging)
    # average_mse_abnormal = moving_average(mse_abnormal,averaging)

    # # Call the evaluation function
    # metrics, cm, classification_report_df = evaluate_model(average_mse_normal, average_mse_abnormal)


    # Define the range for averaging_window_second
    # Define the range for averaging_window_second
    averaging_window_second = [1]

    # Initialize lists to store True Positives and True Negatives as percentages
    tp_percentages = []
    tn_percentages = []

    # Loop through each averaging window
    for avg_window_sec in averaging_window_second:
        averaging = 0.5*avg_window_sec * (windows_size / overlap_windows)
        
        # Apply moving average
        average_mse_normal = moving_average(mse_normal, int(averaging))
        average_mse_abnormal = moving_average(mse_abnormal, int(averaging))
        
        # Evaluate the model
        metrics, cm, classification_report_df ,thresolddd= evaluate_model(average_mse_normal, average_mse_abnormal)
        print(thresolddd)
        # Calculate and store the True Positives as a percentage
        tp_percentage = (metrics["True Positives"] / ( len(average_mse_abnormal))) * 100
        tp_percentages.append(tp_percentage)
        
        # Calculate and store the True Negatives as a percentage
        tn_percentage = (metrics["True Negatives"] / ( len(average_mse_abnormal))) * 100
        tn_percentages.append(tn_percentage)

    # Plot the True Positives (TP) and True Negatives (TN) as percentages for each averaging window
    plt.plot(averaging_window_second, tp_percentages, marker='o', label='True Positives (TP) Percentage')
    plt.plot(averaging_window_second, tn_percentages, marker='s', label='True Negatives (TN) Percentage', linestyle='--')
    plt.xlabel('Averaging Window (seconds)')
    plt.ylabel('Percentage')
    plt.title('True Positives and True Negatives Percentage vs Averaging Window')
    plt.grid(True)
    plt.legend()
    plt.show()
    print("finished testing")
    print(f"Evaluation Metrics: {metrics}")



    # Convert the TensorFlow model to ONNX format
    onnx_model_path = os.path.join('model', 'dense_autoencoder.onnx')
    dense_autoencoder.output_names = ['output']
    input_signature = [tf.TensorSpec([None, *input_shape], tf.float32, name='x')]
    onnx_model, _ = tf2onnx.convert.from_keras(dense_autoencoder, input_signature, opset=12)
    onnx.save(onnx_model, onnx_model_path)

    # Load and evaluate the ONNX model

    session = load_onnx_model(onnx_model_path)
    average_mse_normal_onnx, average_mse_abnormal_onnx = evaluate_onnx_model(session, tensor_test, tensor_anomaly)

    # Call the evaluation function for ONNX model
    metrics_onnx, confusion_matrix_onnx, classification_report_df_onnx = evaluate_model(average_mse_normal_onnx, average_mse_abnormal_onnx)
    print(f"ONNX Model Evaluation Metrics: {metrics_onnx}")
