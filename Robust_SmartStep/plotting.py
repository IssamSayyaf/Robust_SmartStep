import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the CSV file
file_path = 'output/Prediction_smartstep_android_takeOff.csv'  # Replace with your file path
data = pd.read_csv(file_path)

# Adjust time to start from zero
initial_time = data['Time'].iloc[0]  # The initial timestamp
data['Time'] = data['Time'] - initial_time

# Extract relevant columns
times = data['Time'][0:2000]
acc_columns = ['Accx', 'Accy', 'Accz']
gyr_columns = ['Gyrx', 'Gyry', 'Gyrz']
acc_norm = data['acc_norm'][0:2000]
gyro_norm = data['gyro_norm'][0:2000]
acc_norm_filtered = data['acc_norm_filtered'][0:2000]
gyro_norm_filtered = data['gyro_norm_filtered'][0:2000]
step = data['step'][0:2000] * 60 - 30

# Combine acc_norm and gyro_norm in the same plot
plt.figure(figsize=(12, 6))

# Plot acc_norm
plt.plot(times, acc_norm, label='Acc Norm', color='blue')

# Plot gyro_norm
plt.plot(times, gyro_norm, label='Gyro Norm', color='red')

# Plot step data
plt.plot(times, step, label='Step', color='green', linestyle='--', alpha=0.5)

# Add title and labels
plt.title('Accelerometer and Gyroscope Norms')
plt.xlabel('Time (s)')
plt.ylabel('Norm')
plt.legend()

# Show the plot
plt.tight_layout()
plt.show()
