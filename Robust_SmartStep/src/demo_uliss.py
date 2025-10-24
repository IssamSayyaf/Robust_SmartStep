import os

from src.input_data import input_connector
from src.run_smartstep import run_smartstep

if __name__ == "__main__":
    # build input data connectors
    input_source = "uliss"
    input_file_name = os.path.join("input", "IMU_Hand.mat")
    data_connector = input_connector[input_source](input_file_name)

    # retrieve serialized models
    model_acc_fname = "model/acc_v2.onnx"
    model_gyro_fname = "model/gyro_v2.onnx"

    output_file_name = os.path.join("output", "Prediction_smartstep_uliss.csv")
    run_smartstep(input_data_streamer=data_connector,
                  model_acc_fname=model_acc_fname,
                  model_gyro_fname=model_gyro_fname,
                  output_fname=output_file_name,
                  debug=True)
    print("Done !")
