# Robust SmartStep

## Overview
The **Robust SmartStep** project processes real-time walking data to perform step detection combined with anomaly detection. The system simulates walking scenarios, detects steps, identifies anomalies, and generates output files for further analysis. It evaluates when step detection can be trusted and when anomalies require discarding results.

## Workflow
1. **Input Data**:
   - Place your dataset in the `input/` folder.
   - The dataset should include raw sensor data such as accelerometer and gyroscope readings.

2. **Execution**:
   - Run the program using the `run.sh` script:
     ```bash
     ./run.sh
     ```
   - The script will:
     - Scan the `input/` folder for available data files.
     - Simulate walking with step detection and anomaly detection in real time.
     - Generate an output file in the `output/` folder.

3. **Output**:
   - The output is a `.csv` file containing:
     - **Step Instances**: Detected step events.
     - **Anomaly Detection Bar**: Indicators of whether a step is normal or anomalous.
     - **Mean Squared Error (MSE)**: A metric used to determine anomalies.

---

## Post-Processing and Analysis
### Averaging Windows
- Use an averaging window to refine the anomaly detection results based on MSE values.
- Modify the averaging settings in the script to test window durations of one, two, three seconds, or more.
- Each output file is saved in a subfolder under `output/` named according to the averaging window (e.g., `averaging_window_1_second/`).

### Analyze Steps
- Use the Python script `analyze_step.py` to analyze the results:
  1. Pass the output file and its corresponding ground truth (number of steps) to the script.
  2. The script will:
     - Compare detected steps with the ground truth.
     - Analyze accelerometer signals to validate the steps.
     - Discard unreliable steps identified as anomalies.

### Results
The analysis generates:
1. **Plots**:
   - Visual representation of normal vs. anomalous steps.
   - Areas where step detection cannot be trusted due to anomalies.
   - Errors between the anomaly detection algorithm’s results and the ground truth.
2. **Evaluation Metrics**:
   - The effectiveness of step detection under normal and anomalous conditions.

---

## Key Features
- **Real-Time Simulation**: Simulates walking and detects steps with anomaly filtering.
- **Customizable Averaging**: Test different averaging window sizes for MSE-based decision-making.
- **Comprehensive Analysis**: Provides detailed plots and metrics for evaluating the step detection and anomaly detection performance.
- **User-Friendly**: Modular scripts for streamlined execution and analysis.

---

## Getting Started
1. Place your dataset in the `input/` folder.
2. Execute the `run.sh` script to process the data.
3. Use the `analyze_step.py` script for further analysis and validation.

