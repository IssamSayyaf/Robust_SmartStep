import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load calibration data
calibration_data = pd.read_csv('calibration.csv')

# Assuming columns: 'Accx', 'Accy', 'Accz', 'Gyrx', 'Gyry', 'Gyrz', 'Magx', 'Magy', 'Magz'
# Step 1: Calculate calibration parameters

# Magnetometer calibration
mag_data = calibration_data[['Magx', 'Magy', 'Magz']].values
mag_offset = np.mean(mag_data, axis=0)
mag_adjusted = mag_data - mag_offset
mag_scale_factors = np.std(mag_adjusted, axis=0)

# Accelerometer calibration
acc_data = calibration_data[['Accx', 'Accy', 'Accz']].values
acc_offset = np.mean(acc_data, axis=0)

# Gyroscope calibration
gyro_data = calibration_data[['Gyrx', 'Gyry', 'Gyrz']].values
gyro_offset = np.mean(gyro_data, axis=0)

# Step 2: Load main data file and apply calibration
data = pd.read_csv('ACC.csv')

# Apply calibration
# Assuming columns in your file: 'Accx', 'Accy', 'Accz', 'Gyrx', 'Gyry', 'Gyrz', 'Magx', 'Magy', 'Magz', 'step'
accel_data = data[['Accx', 'Accy', 'Accz']]
gyro_data = data[['Gyrx', 'Gyry', 'Gyrz']]
mag_data = data[['Magx', 'Magy', 'Magz']]
step_data = data[' numberStepsNoAD']

# Step 1: Set initial conditions
x, y = [0], [0]  # Starting point at origin
step_length = 0.5  # Assumed step length, adjust as needed
heading = 0  # Initial heading in radians

# Function to calculate heading from magnetometer data
def calculate_heading(magx, magy):
    return np.arctan2(magy, magx)

# Step 2: Calculate trajectory based on step detection and heading updates
for i in range(1, len(data)):
    if step_data[i] == 1:  # Step detected
        # Update heading using both gyroscope and magnetometer
        # Update based on gyro (you may want to scale depending on your sample rate, e.g., 1/50 for 50 Hz)
        heading += gyro_data.iloc[i]['Gyrz'] * (1 / 100)

        # Update heading using magnetometer
        mag_heading = calculate_heading(mag_data.iloc[i]['Magx'], mag_data.iloc[i]['Magy'])

        # Complementary filter to combine gyro and mag readings
        alpha = 0.95  # Gyroscope weight
        heading = alpha * heading + (1 - alpha) * mag_heading

        # Calculate the next step's position
        dx = step_length * np.cos(heading)
        dy = step_length * np.sin(heading)
        x.append(x[-1] + dx)
        y.append(y[-1] + dy)

# Step 3: Plot the trajectory
plt.figure(figsize=(10, 8))
plt.plot(x, y, marker='o', linestyle='-', color='b')
plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")
plt.title("Trajectory based on Step Detection")
plt.grid()
plt.axis('equal')
plt.show()
