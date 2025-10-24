# Movement Pattern Detection Dataset

## Overview
This dataset contains smartphone sensor data collected from multiple participants performing various movement patterns. The data was collected using smartphone sensors including accelerometer, gyroscope, magnetometer, and gravity sensors.

## Dataset Structure

### Main Directories
- `/Normal` - Contains normal movement pattern data from 8 participants (ID_001 to ID_008)
- `/Anomaly` - Contains anomalous movement pattern data

### Data Categories
1. Pocket Placement
   - Right leg, 0 degree
   - Right leg, 0 degree with flipping
   - Right leg, 180 degree
   - Right leg, 180 degree with flipping

2. Texting Position
   - Right hand texting

3. Swinging Position
   - Right hand
   - Right hand with flipping
   - Left hand
   - Left hand with flipping
   - Combined right/left hand

### Sensor Data Files
Each experiment contains the following sensor data files:
- `ACC.txt` - Accelerometer data
- `GYR.txt` - Gyroscope data
- `MAG.txt` - Magnetometer data
- `GRV.txt` - Gravity sensor data
- `ROT.txt` - Rotation data

### CSV Files
- `anomaly.csv` - Compiled anomalous movement data
- `Full_Normal_data_test.csv` - Test dataset for normal movements
- `Full_Normal_data_train.csv` - Training dataset for normal movements
- Additional category-specific CSV files:
  - `pocket_test.csv`
  - `pocket_train.csv`
  - `texting_test.csv`
  - `texting_train.csv`

## Data Distribution

### Training Data (in meters)
| Participant ID | Pocket (0°) | Pocket (0° flip) | Pocket (180°) | Pocket (180° flip) | Texting | Swinging (R) | Swinging (R flip) | Swinging (L) | Swinging (L flip) |
|---------------|-------------|------------------|---------------|-------------------|---------|--------------|------------------|--------------|------------------|
| 001           | 2648.74     | 2878.50          | 2648.00      | 2204.00           | 10790.07| 2648.74      | 2648.74          | 2624.74      | 2600.00          |

### Testing Data (in meters)
| Participant ID | Pocket (0°) | Pocket (180°) | Texting  | Swinging (R) | Swinging (L) |
|---------------|-------------|---------------|----------|--------------|--------------|
| 002           | 662.00      | 1324.00       | 1324.74  | -            | -            |
| 003           | 662.37      | -             | -        | -            | 1324.74      |
| 004           | -           | -             | -        | -            | 270.00       |
| 005           | -           | -             | 400.00   | -            | -            |
| 006           | -           | -             | -        | 662.00       | 662.00       |
| 007           | 400.00      | -             | -        | -            | -            |
| 008           | -           | 1324.00       | -        | -            | -            |

## File Organization
Each participant's data is organized in the following structure:
```
ID_XXX/
├── ID_XXX.xlsx
├── pocket/
│   └── XXX_YYYYMMDD/
│       └── expN/
│           ├── sensor_data_files
│           ├── YYYYMMDD.csv
│           └── additional_documentation
├── texting/
└── swinging/
```

## Additional Information
- Each experiment includes supplementary files such as:
  - Google Maps PDFs showing movement paths
  - README.txt files with experiment-specific details
  - Pictures and figures documenting the experiment setup
  - Distance maps and measurement documentation

## Anomaly Data
The `/Anomaly` directory contains data for various anomalous movement patterns:
- Calling
- Nervous movement
- Random movement
- Static position
- Swinging variations

Each anomaly type follows a similar file structure to the normal data, containing sensor readings and documentation.