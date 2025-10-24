# Robust SmartStep Dataset for Mobility Analysis

## Overview
This dataset contains smartphone sensor data collected from participants with and without visual impairments performing various walking scenarios. The data includes inertial measurements, ground truth data, and video recordings for validation purposes.

## Dataset Structure

### Main Categories
- `/vision_impairment/` - Data from participants with visual impairments
- `/sighted_people/` - Data from participants without visual impairments
- `/Processed_Experiments/` - Contains processed sensor data and analysis results

### Data Organization
Each participant's data is organized as follows:
```
participant_ID/
├── GEOLOC_IMU/               # Raw sensor data
│   └── sc_X/                 # Scenario folders
│       └── experiment_data/  # Individual experiment recordings
├── Ground_truth/             # Ground truth data for validation
└── videos/                   # Video recordings of experiments
```

### Available Sensor Data
Each experiment includes:
- `ACC.txt` - Accelerometer data
- `GYR.txt` - Gyroscope data 
- `MAG.txt` - Magnetometer data
- `GRV.txt` - Gravity sensor data
- `ROT.txt` - Rotation data



## Data Processing
The Data is collected but Google Pixel 6
### Sensor Data Processing
The dataset includes a Python script (`process_dataset.py`) that:
1. Reads and normalizes sensor data
2. Converts gyroscope units from rad/s to m/s²
3. Processes ground truth data for step counting
4. Generates processed CSV files for analysis

### Processed Data Format
Processed files include the following columns:
- `Time [s]`
- `Accx_cali [m/s2]`
- `Accy_cali [m/s2]`
- `Accz_cali [m/s2]`
- `Gyrx_cali [m/s2]`
- `Gyry_cali [m/s2]`
- `Gyrz_cali [m/s2]`


## Ground Truth Data
- Located in `Ground_truth/` directories
- Contains step detection validation data
- CSV files with ZUPT (Zero-velocity Update) indicators, that collected using Pulse R
- Matched with experiment timestamps for accurate validation

### Pulse R

## Results and Analysis
- `processing_summary.csv` - Contains processing results and metadata
- `Results_with_video_correction.csv` - Analysis results with video validation

## File Naming Convention
Files follow these formats:
- Experiments: `[category]_[participant]_sc_[scenario]_[exp_num]_[timestamp]`
- Ground Truth: `[exp_num]_[date]_[time].csv`
- Processed Files: `[category]_[participant]_[scenario]_[exp_num]_[timestamp]_processed.csv`

## Usage Notes
1. Raw data files may use different delimiters (comma or whitespace)
2. Timestamp formats vary between different data collection sessions
3. Video recordings are available for most experiments for validation
4. Ground truth files include ZUPT markers for step detection validation

## Related Files
- `data_processing.log` - Processing log file
- `process_dataset.py` - Data processing script
- `Scenario Description.pdf` - Detailed experiment protocol

## Dataset Statistics
- Number of participants with visual impairments: 2 (005, 006)
- Number of participants sighted  people: 4 (001-004)
- Total number of processed experiments: 20
- Multiple scenarios per participant with repeated trials
