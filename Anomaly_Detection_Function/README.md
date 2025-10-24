# Anomaly Detection Function
Please first of all install all dependencies using the script  called install_dependencies.sh
Then you can check the requirements.txt, the code automatically will check this files and give you if there is any library missing.

# Abstract

This project introduces a novel anomaly detection algorithm designed to enhance the accuracy of step detection by eliminating anomalies arising from signals that mimic walking (Hand Movements, Vibrations, Phone Drops, Quick Movements, Standing Up or Sitting Down, etc) which can compromise reliability. There are numerous anomalous movements that can mimic walking, making it impossible to identify and exclude all of them. This inherent challenge underscores the need for robust anomaly detection techniques capable of distinguishing genuine walking signals from a wide range of non-walking motions.
The proposed algorithm distinguishes normal walking from such anomalies with high precision, achieving a detection rate of 96\% for normal movements on a (40~\si{\km}) dataset recorded from 8 individuals using a smartphone in texting, in pocket and swinging modes. For anomaly movements, the algorithm achieves a detection rate of 80\%, effectively allowing for the removal of 80\% of these anomalous movements. These results are obtained with a 95\% confidence level. The paper emphasizes the model's suitability for mobile devices by evaluating its computational and energy efficiency, considering metrics such as Floating Point Operations per Second (FLOPs), CPU processing time, and energy consumption. It also highlights research gaps, particularly in performance evaluation and model analysis, underscoring the model's potential for use in resource-constrained environments. To the best of our knowledge, this work is the first to address the challenge of distinguishing between genuine and imitated walking motion in step detection.



# Anomaly Detection Project

This project is designed to detect anomalies using a machine learning model based on spectrogram analysis. The project includes both Python and C++ components, leveraging TensorFlow for model training and ONNX for model deployment.

## Project Structure

```
.
├── build                         # Directory for build files
├── custom.css                    # Custom CSS for documentation (if applicable)
├── dataset                       # Directory containing datasets (train, test, anomaly)
│   ├── train.csv                 # Normal walking (texting, swinging, pokcet) mode, 30Km
│   ├── test.csv                  # Normal walking (texting, swinging, pokcet) mode, 10Km
│   └── anomaly.csv               # Anoamly movmeant to test the performance of the model
├── dockerfile                    # Docker configuration file for replicate the work easily based any host OS.
├── Doxyfile.in                   # Doxygen configuration file for generating documentation
├── find_requirement.py           # Script to identify and list all project dependencies
├── include                       # Directory containing header files for C++ components
├── install_dependencies.sh       # Script to install necessary dependencies
├── main_feature_generate.cpp     # C++ source file for generating features
├── main.py                       # Main Python script for training and evaluating models
├── model                         # Directory to store trained models (ONNX format)
├── README.md                     # This README file
├── requirements.txt              # List of Python dependencies
├── sigpack-1.2.7                 # Directory containing SigPack library
└── src                           # Directory containing Python source files
    ├── autoencoder.py            # Python module for the autoencoder model
    ├── evaluation.py             # Python module for evaluating model performance
    ├── inference.py              # Python module for running inference using ONNX models
    └── utilities.py              # Python module with utility functions
```

## Requirements

- Python 3.10
- Required Python libraries are listed in `requirements.txt`

## Installation

### 1. Clone the Repository

```bash
git clone https://XXXXX.com/XXXXXXX.git
```

### 2. Install Dependencies

You can install the required dependencies using the `install_dependencies.sh` script:

```bash
./install_dependencies.sh
```

Alternatively, you can manually install the dependencies using `pip`:

```bash
pip install -r requirements.txt
```

### 3. Build the C++ Components

If your project includes C++ components, you can build them using CMake:

```bash
mkdir build
cd build
cmake ..
make -j12
```

## Usage

### 1. Preprocess the Data

Ensure your datasets (`train.csv`, `test.csv`, `anomaly.csv`) are placed in the `dataset` directory.

### 2. Run the Main Python Script

The main script `main.py` handles the model training, evaluation, and ONNX conversion:

```bash
python3 main.py
```

This script will:

- Check the Python version and required libraries.
- Train the autoencoder model using TensorFlow.
- Evaluate the model's performance.
- Convert the trained TensorFlow model to ONNX format.
- Run inference using the ONNX model and evaluate its performance.

### 3. Model Evaluation

The evaluation metrics, including the confusion matrix and ROC curve, will be displayed during the script's execution.

### 4. Generate Documentation (Optional)

If you want to generate code documentation using Doxygen, you can run:

```bash
cd build/doc
python3 -m http.server 8000
```

## Scripts

- `find_requirement.py`: Scans the project for all imported libraries and generates a `requirements.txt` file.
- `install_dependencies.sh`: Installs all necessary dependencies.
- `main.py`: The main entry point for training, evaluation, and model conversion.

## License

This project is licensed under the GPLV3 License. See the `LICENSE` file for more details.



---
This section provides detailed instructions on how to use Docker with your project, including building the Docker image, running the container, and handling ports. It ensures that users can easily replicate your development environment and run the project without manually setting up dependencies.

## Docker Usage

This section explains how to build and run the Anomaly Detection project using Docker. Docker allows you to create a consistent environment that encapsulates all the dependencies and tools required to run your project.

### Prerequisites

- **Docker**: Ensure that Docker is installed on your system. You can download Docker from the [official website](https://www.docker.com/get-started).

### Building the Docker Image

To build a Docker image for this project, follow these steps:

1. **Navigate to the Project Directory**: Open your terminal and navigate to the root directory of the project where the Dockerfile is located.

2. **Build the Docker Image**: Run the following command to build the Docker image:

   ```bash
   docker build -t anomaly-detection-project .
   ```

   - The `-t` flag tags the image with a name (`anomaly-detection-project`).
   - The `.` at the end specifies that the Dockerfile is in the current directory.

3. **Verify the Docker Image**: After the build is complete, you can verify that the image was created successfully by running:

   ```bash
   docker images
   ```

   You should see `anomaly-detection-project` listed among the available Docker images.

### Running the Docker Container

Once the Docker image is built, you can run the project inside a Docker container:

1. **Run the Docker Container**: Execute the following command to start the container and run the project:

   ```bash
   docker run -it --rm anomaly-detection-project
   ```

   - The `-it` flag runs the container in interactive mode, allowing you to see output and interact with the terminal.
   - The `--rm` flag ensures that the container is removed automatically after it stops.

2. **Project Execution**: The container will start, and the `main.py` script will be executed automatically. You will see the output directly in your terminal.

3. **Stopping the Container**: If you need to stop the container manually, you can press `CTRL+C` in the terminal.

### Exposing Ports (Optional)

If your application requires exposing a port (e.g., for a web server or API), you can modify the `docker run` command to include the `-p` flag. For example:

```bash
docker run -it --rm -p 8000:8000 anomaly-detection-project
```

This command maps port 8000 of your local machine to port 8000 of the Docker container.

### Cleaning Up

To remove the Docker image from your system when you no longer need it, run:

```bash
docker rmi anomaly-detection-project
```

This command deletes the `anomaly-detection-project` image from your Docker environment.

### Additional Information

For more information on using Docker, please refer to the [official Docker documentation](https://docs.docker.com/).

---



