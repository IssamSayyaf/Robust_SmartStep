import os
import pandas as pd
import matplotlib.pyplot as plt

# Ground truth step counts for each file
ground_truth_steps = {
    "vision_people_Ni_sc_1_001_041024-13-45-30-950_processed.csv": 170
}

# Function to process each file
def process_file(csv_file_path, output_dir):
    try:
        file_name = os.path.basename(csv_file_path)
        print(f"Processing file: {file_name}")

        # Load the CSV file
        data = pd.read_csv(csv_file_path)
        data.columns = data.columns.str.strip()

        # Check if the necessary columns exist
        required_columns = ['acc_norm_filtered', 'step', 'stepAD', 'MSE']
        missing_columns = [col for col in required_columns if col not in data.columns]

        if missing_columns:
            print(f"Missing columns in {csv_file_path}: {missing_columns}")
            return

        # Generate Time column starting from 0 and incrementing by 0.01 seconds (10 ms)
        data['Time'] = data.index * 0.01  # each row represents 10 ms

        # Define threshold for abnormality
        mse_threshold = 0.0028

        # Identify when steps occur (step and stepAD columns are non-zero)
        step_count_data = data[data['step'] > 0]
        stepAD_count_data = data[data['stepAD'] > 0]

        # Identify abnormal and normal areas based on MSE
        data['Step_Status'] = data['MSE'].apply(lambda mse: 'Abnormal' if mse > mse_threshold else 'Normal')

        # Get ground truth for this file
        if file_name in ground_truth_steps:
            ground_truth = ground_truth_steps[file_name]
        else:
            print(f"Ground truth not found for file {file_name}, skipping...")
            return

        # Calculate error ratio
        smartstep_count = len(step_count_data)
        robust_smartstep_count = len(stepAD_count_data)
        smartstep_error = abs(smartstep_count - ground_truth) / ground_truth * 100
        robust_smartstep_error = abs(robust_smartstep_count - ground_truth) / ground_truth * 100

        # Create the plot
        plt.figure(figsize=(12, 6))

        # Plot the acceleration norm
        plt.plot(data['Time'], data['acc_norm_filtered'], 'b-', label='Acceleration Norm')

        # Shade areas where steps are normal (blue) or abnormal (orange) with transparency
        for i in range(len(data) - 1):
            color = 'lightblue' if data['Step_Status'].iloc[i] == 'Normal' else 'orange'
            plt.axvspan(data['Time'].iloc[i], data['Time'].iloc[i + 1], color=color, alpha=0.2)

        # Add step markers to the acceleration norm plot
        plt.plot(step_count_data['Time'], step_count_data['acc_norm_filtered'], 'co', label='Smartstep Model')
        plt.plot(stepAD_count_data['Time'], stepAD_count_data['acc_norm_filtered'], 'mo', label='Robust Smartstep Model')

        # Set labels and title for the plot, including error information
        plt.xlabel('Time [s]')
        plt.ylabel('Acceleration Norm [m/s²]')
        plt.title(f'Step Detection (Smartstep & Robust) - {file_name}\n'
                  f'Smartstep Error: {smartstep_error:.2f}%, Robust Error: {robust_smartstep_error:.2f}%')
        plt.legend()

        # Save the plot
        plot_filename = os.path.splitext(file_name)[0] + "_plot.png"
        plot_path = os.path.join(output_dir, plot_filename)
        plt.savefig(plot_path)
        plt.close()
        print(f"Saved plot to: {plot_path}")

        # Generate a summary CSV with step counts and errors
        summary_data = {
            'file_name': [file_name],
            'ground_truth': [ground_truth],
            'Smartstep Model Count': [smartstep_count],
            'Robust Smartstep Model Count': [robust_smartstep_count],
            'Smartstep Error (%)': [smartstep_error],
            'Robust Smartstep Error (%)': [robust_smartstep_error]
        }

        summary_df = pd.DataFrame(summary_data)

        # Save the summary CSV
        summary_csv_filename = os.path.splitext(file_name)[0] + "_summary.csv"
        summary_csv_path = os.path.join(output_dir, summary_csv_filename)
        summary_df.to_csv(summary_csv_path, index=False)
        print(f"Saved summary to: {summary_csv_path}")

    except Exception as e:
        print(f"Error processing file {csv_file_path}: {e}")

# Base directory where folders are located
base_dir = '.'

# Iterate over each folder
for i in range(1, 3):
    folder_name = f'windows_averaging_{i}'
    folder_path = os.path.join(base_dir, folder_name)

    if os.path.exists(folder_path):
        print(f"Processing folder: {folder_path}")
        for file_name in os.listdir(folder_path):
            if file_name.endswith('.csv'):
                csv_file_path = os.path.join(folder_path, file_name)
                process_file(csv_file_path, folder_path)
    else:
        print(f"Folder does not exist: {folder_path}")
