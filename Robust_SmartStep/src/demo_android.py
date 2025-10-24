import os
import sys
import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)
# Get the current file's directory
current_file_directory = os.path.dirname(os.path.abspath(__file__))

# Assuming the "src" folder is directly within the "python_smartstep-main" directory
project_directory = os.path.abspath(os.path.join(current_file_directory, os.pardir))

# Append the project directory to sys.path
sys.path.append(project_directory)

# Change the working directory to the project directory
os.chdir(project_directory)
from src.input_data import input_connector
from src.run_smartstep import run_smartstep


if __name__ == "__main__":
    # Ensure an input file is passed as a parameter
    if len(sys.argv) < 2:
        print("Usage: python3 src/demo_android.py <input_file_name>")
        sys.exit(1)

    # Get the input file name from the command line argument
    input_file_name = sys.argv[1]

    # Prepend 'input' directory to the input file name
    input_file_name = os.path.join("input", input_file_name)

    # Check if the input file exists
    if not os.path.exists(input_file_name):
        print(f"Error: Input file '{input_file_name}' does not exist.")
        sys.exit(1)

    # Create the output folder if it doesn't exist
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)

    # Derive the output file name by replacing .txt with .csv and saving it in the 'output' folder
    output_file_name = os.path.join(output_dir, os.path.splitext(os.path.basename(input_file_name))[0] + ".csv")

    # Build input data connectors
    input_source = "android"
    data_connector = input_connector[input_source](input_file_name)

    # Retrieve serialized models
    model_acc_fname = "model/acc_v2.onnx"
    model_gyro_fname = "model/gyro_v2.onnx"

    # Run the smart step function
    run_smartstep(input_data_streamer=data_connector,
                  model_acc_fname=model_acc_fname,
                  model_gyro_fname=model_gyro_fname,
                  output_fname=output_file_name,
                  debug=True)

    print(f"Processing completed! Results saved to: {output_file_name}")
