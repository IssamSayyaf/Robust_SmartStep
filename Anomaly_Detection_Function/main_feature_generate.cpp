#include "anomaly_detection_classes.hpp"
#include <iostream>
#include <string>
#include <Eigen/Dense>
#include <unsupported/Eigen/CXX11/Tensor>

int main(int argc, char* argv[]) {
    if (argc != 2) {
        std::cerr << "Usage: " << argv[0] << " <path_to_csv_folder>" << std::endl;
        return 1;
    }






    std::string folder_path = argv[1];
    std::string train_file = folder_path + "train.csv";
    std::string anomaly_file = folder_path + "anomaly.csv";
    std::cout << "Reading CSV files..." << std::endl;
    // Reading CSV files
    MatrixXd train_data = CSVReader::readCSV(train_file);
    MatrixXd anomaly_data = CSVReader::readCSV(anomaly_file);

    // Check if the data is read correctly
    if (train_data.size() == 0 || anomaly_data.size() == 0) {
        std::cerr << "Error: Failed to read CSV files." << std::endl;
        return 1;
    }

    // Find max and min values
    VectorXd max_values_anomaly = anomaly_data.colwise().maxCoeff();
    VectorXd min_values_anomaly = anomaly_data.colwise().minCoeff();
    VectorXd max_values_train = train_data.colwise().maxCoeff();
    VectorXd min_values_train = train_data.colwise().minCoeff();

    VectorXd max_values_global = max_values_train.cwiseMax(max_values_anomaly);
    VectorXd min_values_global = min_values_train.cwiseMin(min_values_anomaly);

    // Normalize the data
    MatrixXd anomaly_normalized = DataProcessor::min_max_normalize(anomaly_data, min_values_global, max_values_global);
    MatrixXd train_normalized = DataProcessor::min_max_normalize(train_data, min_values_global, max_values_global);
    std::cout<<"max value window = " << max_values_global << std::endl;
     std::cout<<"max value window = " << min_values_global << std::endl;
    // Remove rows with NaN values
    MatrixXd anomaly_cleaned = DataProcessor::remove_nan(anomaly_normalized);
    MatrixXd train_cleaned = DataProcessor::remove_nan(train_normalized);

    // Create windows
    int windowSize = 200;
    double overlap = 20;
    std::vector<Eigen::MatrixXd> anomalyWindows = SpectrogramGenerator::create_windows(anomaly_cleaned, windowSize, overlap);
    std::vector<Eigen::MatrixXd> trainWindows = SpectrogramGenerator::create_windows(train_cleaned, windowSize, overlap);

    // Generate spectrograms
    const int FFT_SIZE = 25;
    const int FFT_OVERLAP = 3;
    std::vector<std::vector<arma::mat>> anomalySpectrograms = SpectrogramGenerator::generate_spectrograms(anomalyWindows, FFT_SIZE, FFT_OVERLAP);
    std::vector<std::vector<arma::mat>> trainSpectrograms = SpectrogramGenerator::generate_spectrograms(trainWindows, FFT_SIZE, FFT_OVERLAP);

    // Find global min and max values across all train spectrograms
    auto [global_min, global_max] = SpectrogramGenerator::find_global_min_max(trainSpectrograms);
    // Apply global normalization
    std::cout<<"max Spectrogram = " << global_max << std::endl;
     std::cout<<"mix Spectrogram = " << global_min << std::endl;

    auto [global_mean, global_std] = SpectrogramGenerator::find_mean_std(trainSpectrograms);
    std::cout<<"global_mean Spectrogram = " << global_mean << std::endl;
    std::cout<<"global_std Spectrogram = " << global_std << std::endl;
    //std::vector<std::vector<arma::mat>> global_normalized_trainSpectrograms = SpectrogramGenerator::global_normalize(trainSpectrograms,global_max,global_max);
    // std::cout << "Dimensions of global_normalized_trainSpectrograms:" << std::endl;
    // for (const auto& spectrogram_list : global_normalized_trainSpectrograms) {
    //     for (const auto& spectrogram : spectrogram_list) {
    //         std::cout << "Rows: " << spectrogram.n_rows << ", Cols: " << spectrogram.n_cols << std::endl;
    //     }
    // }

    // Apply local normalization
    std::vector<std::vector<arma::mat>> local_normalized_trainSpectrograms = SpectrogramGenerator::local_normalize(trainSpectrograms);
    // std::cout << "Dimensions of local_normalized_trainSpectrograms:" << std::endl;
    // for (const auto& spectrogram_list : local_normalized_trainSpectrograms) {
    //     for (const auto& spectrogram : spectrogram_list) {
    //         std::cout << "Rows: " << spectrogram.n_rows << ", Cols: " << spectrogram.n_cols << std::endl;
    //     }
    // }
    // Concatenate global and local normalized spectrograms into one tensor
    Eigen::Tensor<double, 4> concatenated_tensor = SpectrogramGenerator::concatenate_global_local(trainSpectrograms, local_normalized_trainSpectrograms);

 // Print dimensions of the concatenated tensor
    std::cout << "Concatenated Tensor Dimensions: " << concatenated_tensor.dimension(0) << "x" 
              << concatenated_tensor.dimension(1) << "x" << concatenated_tensor.dimension(2) << "x" << concatenated_tensor.dimension(3) << std::endl;


    // Apply max pooling
    Eigen::Tensor<double, 4> pooled_tensor = SpectrogramGenerator::apply_max_pooling(concatenated_tensor, 3, 3, 2);

     // Print dimensions of the concatenated tensor
    std::cout << "MAX Tensor Dimensions: " << pooled_tensor.dimension(0) << "x" 
              << pooled_tensor.dimension(1) << "x" << pooled_tensor.dimension(2) << "x" << pooled_tensor.dimension(3) << std::endl;
    Eigen::Tensor<double, 4> mean_tensor= SpectrogramGenerator::apply_mean_pooling(concatenated_tensor, 3, 3, 2);

// Print dimensions of the concatenated tensor
    std::cout << "MEAN Tensor Dimensions: " << mean_tensor.dimension(0) << "x" 
              << mean_tensor.dimension(1) << "x" << mean_tensor.dimension(2) << "x" << mean_tensor.dimension(3) << std::endl;
    Eigen::Tensor<double, 4> min_tensor= SpectrogramGenerator::apply_min_pooling(concatenated_tensor, 3, 3, 2);
    // Print dimensions of the concatenated tensor
    std::cout << "MIN Tensor Dimensions: " << min_tensor.dimension(0) << "x" 
              << min_tensor.dimension(1) << "x" << min_tensor.dimension(2) << "x" << min_tensor.dimension(3) << std::endl;
    
// Ensure that pooled_tensor, mean_tensor, and min_tensor have the same shape
assert(pooled_tensor.dimensions() == mean_tensor.dimensions());
assert(mean_tensor.dimensions() == min_tensor.dimensions());

// Get the shape of the tensors
Eigen::array<Eigen::Index, 4> shape = pooled_tensor.dimensions();

// Define the new shape for the concatenated tensor
Eigen::array<Eigen::Index, 4> new_shape = {shape[0], shape[1], shape[2], shape[3] * 3};

// Create a tensor to hold the concatenated result
Eigen::Tensor<double, 4> concatenated_result(new_shape);

// Concatenate along the last axis (axis 3)
concatenated_result.slice(Eigen::array<Eigen::Index, 4>({0, 0, 0, 0}), shape) = pooled_tensor;
concatenated_result.slice(Eigen::array<Eigen::Index, 4>({0, 0, 0, shape[3]}), shape) = mean_tensor;
concatenated_result.slice(Eigen::array<Eigen::Index, 4>({0, 0, 0, 2 * shape[3]}), shape) = min_tensor;
// Print dimensions of the concatenated tensor
    std::cout << "MIN Tensor Dimensions: " << concatenated_result.dimension(0) << "x" 
              << concatenated_result.dimension(1) << "x" << concatenated_result.dimension(2) << "x" << concatenated_result.dimension(3) << std::endl;
    return 0;
}
