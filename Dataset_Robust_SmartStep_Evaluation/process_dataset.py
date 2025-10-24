import os
import pandas as pd
import logging
from datetime import datetime
import re

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('data_processing.log'),
        logging.StreamHandler()
    ]
)

def extract_timestamp_from_folder(folder_name):
    """Extract timestamp components from experiment folder names with multiple formats."""
    # Pattern 1: "11-58-27-209" (Emali's format)
    pattern1 = r'(\d{2})-(\d{2})-(\d{2})-(\d{3})'
    # Pattern 2: "001_041024_15-30-05-107" (Benjamin's format)
    pattern2 = r'(\d+)_(\d{6})_(\d{2})-(\d{2})-(\d{2})-(\d{3})'
    # Pattern 3: "001_041024-13-48-56-687" (Ni's format)
    pattern3 = r'(\d+)_(\d{6})-(\d{2})-(\d{2})-(\d{2})-(\d{3})'

    match1 = re.match(pattern1, folder_name)
    match2 = re.match(pattern2, folder_name)
    match3 = re.match(pattern3, folder_name)

    if match1:
        hour, minute, second, ms = match1.groups()
        return {
            'exp_num': '001',
            'date': datetime.now().strftime('%d%m%y'),
            'time': f"{hour}{minute}{second}",
            'ms': ms
        }
    elif match2:
        exp_num, date, hour, minute, second, ms = match2.groups()
        return {
            'exp_num': exp_num,
            'date': date,
            'time': f"{hour}{minute}{second}",
            'ms': ms
        }
    elif match3:
        exp_num, date, hour, minute, second, ms = match3.groups()
        return {
            'exp_num': exp_num,
            'date': date,
            'time': f"{hour}{minute}{second}",
            'ms': ms
        }
    return None

def setup_processed_directory(base_path):
    """Create and return path to processed experiments directory."""
    processed_dir = os.path.join(base_path, 'Processed_Experiments')
    os.makedirs(processed_dir, exist_ok=True)
    return processed_dir

def read_imu_file(file_path):
    """Read IMU data file and rename gyro units."""
    try:
        # Read the raw data file
        with open(file_path, 'r') as f:
            header = f.readline().strip()
            logging.info(f"Raw header in file: {header}")

        # Try reading with different delimiters
        for delimiter in [',', '\s+']:
            try:
                data = pd.read_csv(file_path, delimiter=delimiter, skipinitialspace=True)
                if not data.empty:
                    break
            except:
                continue

        if data.empty:
            raise ValueError("Could not read data from file")

        # Clean column names
        data.columns = [col.strip().split('.')[0] for col in data.columns]

        # First rename gyro columns from [rad/s] to [m/s2]
        rename_dict = {
            'Gyrox_cali [rad/s]': 'Gyrx_cali [m/s2]',
            'Gyroy_cali [rad/s]': 'Gyry_cali [m/s2]',
            'Gyroz_cali [rad/s]': 'Gyrz_cali [m/s2]'
        }
        data = data.rename(columns=rename_dict)

        # Then select only the columns we want to keep
        columns_to_keep = [
            'Time [s]',
            'Accx_cali [m/s2]',
            'Accy_cali [m/s2]',
            'Accz_cali [m/s2]',
            'Gyrx_cali [m/s2]',
            'Gyry_cali [m/s2]',
            'Gyrz_cali [m/s2]'
        ]

        # Select columns
        try:
            data = data[columns_to_keep]
        except KeyError as e:
            logging.error(f"Missing columns in data: {e}")
            logging.info(f"Available columns: {data.columns.tolist()}")
            return None

        # Convert numeric columns
        for col in data.columns:
            if col != 'Time [s]':
                data[col] = pd.to_numeric(data[col], errors='coerce')

        logging.info(f"Successfully processed data with shape: {data.shape}")
        return data

    except Exception as e:
        logging.error(f"Error reading file {file_path}: {str(e)}")
        return None

def process_experiment_data(acc_path):
    """Process ACC data."""
    try:
        processed_data = read_imu_file(acc_path)
        if processed_data is None or processed_data.empty:
            logging.error("Failed to process data")
            return None

        logging.info(f"Successfully processed data with shape: {processed_data.shape}")
        return processed_data

    except Exception as e:
        logging.error(f"Error processing experiment data: {str(e)}")
        return None

def get_matching_ground_truth(gt_base_path, scenario, exp_timestamp):
    """Find matching ground truth file based on experiment timestamp."""
    try:
        scenario_path = os.path.join(gt_base_path, scenario)
        if not os.path.exists(scenario_path):
            return None

        expected_prefix = f"{exp_timestamp['exp_num']}_{exp_timestamp['date']}"

        for file in os.listdir(scenario_path):
            if file.startswith(expected_prefix) and file.endswith('.csv'):
                return os.path.join(scenario_path, file)

        # If exact match not found, try finding any CSV file
        csv_files = [f for f in os.listdir(scenario_path) if f.endswith('.csv')]
        return os.path.join(scenario_path, csv_files[0]) if csv_files else None

    except Exception as e:
        logging.error(f"Error finding ground truth for scenario {scenario}: {str(e)}")
        return None

def process_ground_truth(gt_file_path):
    """Process ground truth file and calculate step count."""
    try:
        data = pd.read_csv(gt_file_path)
        if 'zupt' not in data.columns:
            logging.warning(f"No 'zupt' column in ground truth file: {gt_file_path}")
            return None

        zupt_string = data['zupt'].astype(str).str.cat()
        step_count = count_ones_series_with_noise(zupt_string)
        return (step_count - 1) * 2
    except Exception as e:
        logging.error(f"Error processing ground truth file {gt_file_path}: {str(e)}")
        return None

def count_ones_series_with_noise(series, max_noise=30):
    """Count series of ones between zeros, allowing for noise."""
    count = 0
    in_series = False
    zero_count = 0
    for value in series:
        if value == '1':
            if not in_series:
                count += 1
                in_series = True
            zero_count = 0
        elif value == '0':
            zero_count += 1
            if zero_count > max_noise:
                in_series = False
    return count

def main():
    try:
        base_dir = input("Please enter the base directory path: ")
        if not os.path.exists(base_dir):
            raise ValueError("Base directory does not exist")

        processed_dir = setup_processed_directory(base_dir)
        results = []

        # Process both vision categories
        for vision_category in ['vision_impairment', 'vision_people']:
            vision_path = os.path.join(base_dir, vision_category)
            if not os.path.exists(vision_path):
                continue

            # Process each participant
            for participant in os.listdir(vision_path):
                participant_path = os.path.join(vision_path, participant)
                if not os.path.isdir(participant_path):
                    continue

                # Look for either GEOLOC_IMU or GEOLOC directory
                for geoloc_dir in ['GEOLOC_IMU', 'GEOLOC']:
                    geoloc_path = os.path.join(participant_path, geoloc_dir)
                    if os.path.exists(geoloc_path):
                        break
                else:
                    continue

                gt_base_path = os.path.join(participant_path, 'Ground_truth')
                logging.info(f"Processing participant: {participant}")

                # Process each scenario
                for scenario in os.listdir(geoloc_path):
                    if not scenario.startswith('sc_'):
                        continue

                    scenario_path = os.path.join(geoloc_path, scenario)
                    if not os.path.isdir(scenario_path):
                        continue

                    # Process each experiment in scenario
                    for exp_folder in os.listdir(scenario_path):
                        exp_path = os.path.join(scenario_path, exp_folder)
                        if not os.path.isdir(exp_path):
                            continue

                        # Extract timestamp information
                        timestamp_info = extract_timestamp_from_folder(exp_folder)
                        if not timestamp_info:
                            logging.warning(f"Could not parse timestamp from folder: {exp_folder}")
                            continue

                        # Process ACC file
                        acc_file = os.path.join(exp_path, 'ACC.txt')
                        if not os.path.exists(acc_file):
                            logging.warning(f"Missing ACC file in experiment: {exp_folder}")
                            continue

                        logging.info(f"Processing: {vision_category}/{participant}/{scenario}/{exp_folder}")

                        # Process data
                        processed_data = process_experiment_data(acc_file)
                        if processed_data is None or processed_data.empty:
                            logging.error(f"Failed to process data for {exp_folder}")
                            continue

                        # Save processed data
                        output_filename = f"{vision_category}_{participant}_{scenario}_{exp_folder}_processed.csv"
                        output_path = os.path.join(processed_dir, output_filename)
                        processed_data.to_csv(output_path, index=False)
                        logging.info(f"Saved processed data to: {output_path}")

                        # Find and process matching ground truth
                        gt_file = get_matching_ground_truth(gt_base_path, scenario, timestamp_info)
                        step_count = None
                        if gt_file:
                            step_count = process_ground_truth(gt_file)

                        results.append({
                            'vision_category': vision_category,
                            'participant': participant,
                            'scenario': scenario,
                            'experiment': exp_folder,
                            'processed_file': output_path,
                            'ground_truth_file': gt_file,
                            'step_count': step_count,
                            'timestamp': f"{timestamp_info['date']}_{timestamp_info['time']}"
                        })

        # Save results summary
        if results:
            results_df = pd.DataFrame(results)
            results_df.to_csv(os.path.join(processed_dir, 'processing_summary.csv'), index=False)
            logging.info("Processing complete. Results saved to processing_summary.csv")
        else:
            logging.warning("No experiments were successfully processed")

    except Exception as e:
        logging.error(f"Main execution error: {str(e)}")

if __name__ == "__main__":
    main()
