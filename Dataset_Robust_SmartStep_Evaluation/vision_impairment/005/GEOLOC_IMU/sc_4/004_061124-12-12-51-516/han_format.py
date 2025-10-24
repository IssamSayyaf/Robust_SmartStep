import os
import shutil
import pandas as pd

# Define source directory and destination directory
source_dir = "."
dest_dir = "android"

# Create the destination folder if it doesn't exist
if not os.path.exists(dest_dir):
    os.makedirs(dest_dir)

# Files to be copied as they are
files_to_copy = ['GRV.txt', 'GYR.txt', 'MAG.txt', 'ROT.txt']

# Copy these files to the android folder
for file_name in files_to_copy:
    src_file = os.path.join(source_dir, file_name)
    dest_file = os.path.join(dest_dir, file_name)
    shutil.copy(src_file, dest_file)

# Handle ACC.txt with column filtering and manipulation
acc_file = os.path.join(source_dir, 'ACC.txt')

# Load the ACC.txt file using pandas with the correct delimiter (comma-separated)
df = pd.read_csv(acc_file, delimiter=',')  # Adjust delimiter as needed

# Strip any extra spaces from the column names
df.columns = df.columns.str.strip()

# Replace 'numberStepsNoFiltre' values with 'numberSteps+AD' values
df['numberStepsFiltre'] = df['numberSteps+AD']

# Keep the specified columns, ensuring no leading/trailing spaces in column names
columns_to_keep = [
    'Mode', 'Time [s]', 'GPSTime', 'Accx_cali [m/s2]', 'Accy_cali [m/s2]', 'Accz_cali [m/s2]',
    'TimesExecSmartstep [ms]', 'numberStepsFiltre'
]

# Filter the DataFrame with the corrected columns
df_filtered = df[columns_to_keep]

# Create the new column 'numberStepsFiltre' as a copy of 'numberStepsNoFiltre'
df_filtered['numberStepsFiltre'] = df_filtered['numberStepsFiltre']

# Reorder the columns to match the desired format
df_filtered = df_filtered[
    ['Mode', 'Time [s]', 'GPSTime', 'Accx_cali [m/s2]', 'Accy_cali [m/s2]', 'Accz_cali [m/s2]',
     'TimesExecSmartstep [ms]', 'numberStepsFiltre']
]

# Save the new ACC file in the android folder
filtered_acc_file = os.path.join(dest_dir, 'ACC.txt')
df_filtered.to_csv(filtered_acc_file, index=False, sep=',')  # Adjust delimiter if necessary
