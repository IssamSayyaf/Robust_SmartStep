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
    base_data_dir = os.path.join(os.path.dirname((__file__)), 'dataset')
    
    # Construct paths to data files
    train_data_path = os.path.join(base_data_dir, 'texting_train.csv')
    anomaly_data_path = os.path.join(base_data_dir, 'anomaly.csv')
    test_data_path = os.path.join(base_data_dir, 'texting_test.csv')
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
    tp_percentages = []
    tn_percentages = []
    fpr_list = []
    fnr_list = []
    tpr_list = []  # True Positive Rate list
    tnr_list = []  # True Negative Rate list

    for iteration in range(30):
        # Split the data into training and validation sets
        print(f"Training iteration {iteration + 1}/30")
        X_train, X_val = train_test_split(tensor_train, test_size=0.1, random_state=42)
        
        # Build and train the autoencoder
        dense_autoencoder = build_dense_autoencoder(input_shape)
        history = dense_autoencoder.fit(
            X_train, X_train,
            epochs=100,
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

        # Evaluate the model
        mse_normal = calculate_mse(dense_autoencoder, tensor_test)
        mse_abnormal = calculate_mse(dense_autoencoder, tensor_anomaly)

        # Define the range for averaging_window_second
        averaging_window_second = range(1,2)
        # Loop through each averaging window
        for avg_window_sec in averaging_window_second:
            averaging = 0.5 * avg_window_sec * (windows_size / overlap_windows)
            
            # Apply moving average
            average_mse_normal = moving_average(mse_normal, int(averaging))
            average_mse_abnormal = moving_average(mse_abnormal, int(averaging))
            
            # Evaluate the model
            metrics, cm, classification_report_df, thresolddd = evaluate_model(average_mse_normal, average_mse_abnormal)
            print(thresolddd)
            # Calculate and store the True Positives as a percentage
            # Calculate basic metrics
            total_positives = metrics["True Positives"] + metrics["False Negatives"]
            total_negatives = metrics["True Negatives"] + metrics["False Positives"]
            
            # Calculate TPR (Sensitivity/Recall) and TNR (Specificity)
            tpr = metrics["True Positives"] / total_positives if total_positives > 0 else 0
            tnr = metrics["True Negatives"] / total_negatives if total_negatives > 0 else 0

            # Calculate and store the False Positive Rate (FPR) and False Negative Rate (FNR)
            fpr = (metrics["False Positives"] / (metrics["False Positives"] + metrics["True Negatives"])) * 100
            fnr = (metrics["False Negatives"] / (metrics["False Negatives"] + metrics["True Positives"])) * 100
            fpr_list.append(fpr)
            fnr_list.append(fnr)
            tpr_list.append(tpr * 100)  # Convert to percentage
            tnr_list.append(tnr * 100)  # Convert to percentage

    # Calculate the mean and standard deviation for FPR and FNR
    print("\nModel Performance Metrics:")
    print("-" * 50)
    print(f"True Positive Rate (Sensitivity): {np.mean(tpr_list):.2f}% ± {np.std(tpr_list):.2f}%")
    print(f"True Negative Rate (Specificity): {np.mean(tnr_list):.2f}% ± {np.std(tnr_list):.2f}%")
    print(f"False Positive Rate: {np.mean(fpr_list):.2f}% ± {np.std(fpr_list):.2f}%")
    print(f"False Negative Rate: {np.mean(fnr_list):.2f}% ± {np.std(fnr_list):.2f}%")


    # # Create two separate plots
    # plt.figure(figsize=(12, 5))

    # box_data = [tpr_list, tnr_list, fpr_list, fnr_list]
    # bp = plt.boxplot(box_data, labels=['TPR', 'TNR', 'FPR', 'FNR'])
    # plt.title('Distribution of All Rates')
    # plt.ylabel('Rate (%)')
    
    # # Customize colors for the first plot
    # colors = ['green', 'blue', 'red', 'orange']
    # for i, box in enumerate(bp['boxes']):
    #     plt.setp(box, color=colors[i])
    #     plt.setp(bp['whiskers'][i*2:i*2+2], color=colors[i])
    #     plt.setp(bp['caps'][i*2:i*2+2], color=colors[i])
    #     plt.setp(bp['medians'][i], color='black')

    
    # plt.tight_layout()
    # plt.show()
    import matplotlib.pyplot as plt
    import numpy as np
    import matplotlib.gridspec as gridspec
    from matplotlib.patches import Rectangle

    # Set the style to a clean, scientific look
    plt.style.use('seaborn-v0_8-whitegrid')
    plt.rcParams.update({
        'font.family': 'serif',
        'font.size': 11,
        'axes.labelsize': 12,
        'axes.titlesize': 12,
        'xtick.labelsize': 10,
        'ytick.labelsize': 10,
        'axes.linewidth': 1.2,
        'grid.linestyle': '--',
        'grid.alpha': 0.7
    })

    # Create figure
    fig = plt.figure(figsize=(8, 6))
    gs = gridspec.GridSpec(1, 1)
    ax = plt.subplot(gs[0])

    # Create boxplot
    box_data = [tpr_list, tnr_list, fpr_list, fnr_list]
    bp = ax.boxplot(box_data, 
                    labels=['TPR', 'TNR', 'FPR', 'FNR'],
                    patch_artist=True,  # Fill boxes with color
                    medianprops=dict(color="black", linewidth=1.5),
                    flierprops=dict(marker='o', markerfacecolor='gray', markersize=4),
                    widths=0.7)

    # Color scheme using scientific color palette
    colors = ['#2ecc71', '#3498db', '#e74c3c', '#f39c12']

    # Customize box colors
    for i, box in enumerate(bp['boxes']):
        box.set(facecolor=colors[i], alpha=0.7)
        plt.setp(bp['whiskers'][i*2:i*2+2], color=colors[i], linewidth=1.5)
        plt.setp(bp['caps'][i*2:i*2+2], color=colors[i], linewidth=1.5)

    # Add individual points
    for i, data in enumerate(box_data):
        x = np.random.normal(i + 1, 0.04, size=len(data))
        ax.plot(x, data, '.', color=colors[i], alpha=0.3, markersize=4)

    # Customize the plot
    ax.set_title('Distribution of Performance Metrics', pad=20)
    ax.set_ylabel('Rate (%)')
    ax.set_ylim(0, 100)  # Set y-axis from 0 to 100%

    # Add grid but only on the y-axis
    ax.yaxis.grid(True, linestyle='--', alpha=0.7)
    ax.xaxis.grid(False)

    # Add light gray background for better readability
    ax.set_facecolor('#f8f9fa')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # Add means as diamonds
    for i, data in enumerate(box_data):
        mean = np.mean(data)
        ax.plot(i + 1, mean, 'D', color='black', markersize=8, 
                markerfacecolor=colors[i], markeredgecolor='black', zorder=10)

    # Add legend for mean marker
    dummy = Rectangle((0, 0), 1, 1, fc="white", fill=False, edgecolor='none', linewidth=0)
    ax.legend([dummy], ['◆ Mean'], loc='upper right', frameon=True, 
            facecolor='white', edgecolor='none', fontsize=10)

    # Adjust layout
    plt.tight_layout()

    # Add text annotations for mean and std values
    for i, data in enumerate(box_data):
        mean = np.mean(data)
        std = np.std(data)
        ax.text(i + 1, -5, f'{mean:.1f}±{std:.1f}%', 
                horizontalalignment='center', fontsize=9)

    plt.show()
