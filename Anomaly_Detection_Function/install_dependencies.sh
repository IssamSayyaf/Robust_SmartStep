#!/bin/bash

# Ensure the script is run with superuser privileges
if [ "$EUID" -ne 0 ]; then
  echo "Please run as root or use sudo"
  exit 1
fi

echo "Updating and upgrading system packages..."
sudo apt-get update
sudo apt-get upgrade -y

echo "Installing development tools..."
sudo apt-get install -y build-essential cmake libarmadillo-dev wget unzip

echo "Installing Eigen..."
sudo apt-get install -y libeigen3-dev

echo "Installing SigPack..."
sudo apt-get install -y libsigpack-dev

echo "Installing FFTW..."
sudo apt-get install -y libfftw3-dev

echo "Installing Armadillo..."
sudo apt-get install -y libarmadillo-dev

echo "Installing Doxygen..."
sudo apt-get install -y doxygen

echo "Installing LaTeX..."
sudo apt-get install -y texlive-full

echo "Installing Graphviz..."
sudo apt-get install -y graphviz

echo "Installing Python..."
sudo apt-get install -y python3.10





# Step 4: Move sigpack headers to /usr/include/sigpack
echo "Moving sigpack headers to /usr/include/sigpack..."
sudo mkdir -p /usr/include/sigpack
sudo cp -r   sigpack-1.2.7/sigpack/* /usr/include/sigpack/


echo "sigpack installation completed successfully."
echo "All dependencies installed successfully."

