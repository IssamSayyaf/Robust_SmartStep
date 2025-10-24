# Robust SmartStep Paper

This repository contains the complete implementation of a robust step detection system with anomaly detection capabilities, along with associated datasets and evaluation tools.

ِAll the expermints in this repo it was outside.

## Repository Structure

### Anomaly_Detection_Function/
Contains the implementation of the anomaly detection algorithm:
- Source code for the machine learning model using TensorFlow and ONNX
- Feature generation components in C++
- Docker configuration for easy deployment
- Installation scripts and dependency management
- Documentation and evaluation tools

### Dataset_Anomaly_Detection_Function/
Contains the movement pattern detection dataset:
- Normal movement data from 8 participants
- Various movement categories (pocket placement, texting position, swinging position)
- Anomalous movement data
- Raw sensor data (accelerometer, gyroscope, magnetometer, gravity sensors)
- Training and testing datasets
- Documentation of experimental setups

### Dataset_Robust_SmartStep_Evaluation/
Contains smartphone sensor data for mobility analysis:
- Data from participants with and without visual impairments
- Raw sensor measurements and ground truth data
- Processed experiment data
- Documentation of scenarios and protocols

### Robust_SmartStep/
Contains the implementation of the SmartStep system:
- Real-time step detection and anomaly filtering
- Customizable averaging window implementation
- Analysis tools for step validation
- Input/output processing scripts
- Evaluation metrics and visualization tools

## Requirements

- Python 3.10 or higher
- C++ compiler with C++11 support
- Docker (optional, for containerized deployment)
- See individual directory READMEs for specific requirements

## cite this repo using:
```latex
@inproceedings{sayyaf2025advanced,
  author    = {Sayyaf, Mohamad Issam and Zhu, Ni and Renaudin, Valerie},
  title     = {Advanced Step Detection with Anomaly Filtering for Enhanced Positioning Accuracy},
  booktitle = {Proceedings of the 2025 IEEE/ION Position, Location and Navigation Symposium (PLANS)},
  year      = {2025},
  month     = apr,
  address   = {Utah, USA},
  organization = {IEEE},
}
```

## License

This project is licensed under the GPLV3 License. See the LICENSE file for details.