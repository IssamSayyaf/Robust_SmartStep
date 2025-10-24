#ifndef ANOMALY_DETECTION_CLASSES_HPP
#define ANOMALY_DETECTION_CLASSES_HPP

#include <iostream>
#include <fstream>
#include <sstream>
#include <Eigen/Dense>
#include <unsupported/Eigen/CXX11/Tensor>
#include <vector>
#include <pybind11/numpy.h>
#include "armadillo"
#include "sigpack.h"

using namespace sp;
using namespace arma;
using namespace Eigen;
using namespace std;

#define M_PI 3.14159265358979323846

using MatrixXd = Eigen::MatrixXd;
using VectorXd = Eigen::VectorXd;

/**
 * @brief Class for reading CSV files.
 */
class CSVReader {
public:
    /**
     * @brief Reads a CSV file and returns its contents as an Eigen matrix.
     * @param filename The path to the CSV file.
     * @return The contents of the CSV file as an Eigen matrix.
     */
    static MatrixXd readCSV(const std::string& filename);
};

/**
 * @brief Class for processing data.
 */
class DataProcessor {
public:
    /**
     * @brief Normalizes data using min-max scaling.
     * @param data The data to be normalized.
     * @param min_values The minimum values for each column.
     * @param max_values The maximum values for each column.
     * @return The normalized data.
     */
    static MatrixXd min_max_normalize(const MatrixXd& data, const VectorXd& min_values, const VectorXd& max_values);

    /**
     * @brief Removes rows with NaN values from the data.
     * @param data The data from which NaN values are to be removed.
     * @return The cleaned data.
     */
    static MatrixXd remove_nan(const MatrixXd& data);
};

/**
 * @brief Class for generating spectrograms.
 */
class SpectrogramGenerator {
public:
    /**
     * @brief Normalizes a vector of arma::mat using min-max scaling.
     * @param data The data to be normalized.
     * @param min_val The minimum value for scaling.
     * @param max_val The maximum value for scaling.
     * @return The normalized data.
     */
    static std::vector<arma::mat> arma_min_max_normalize(const std::vector<arma::mat>& data, double min_val, double max_val);

    /**
     * @brief Creates overlapping windows from the input data.
     * @param data The input data matrix.
     * @param windowSize The size of each window.
     * @param overlap The overlap between consecutive windows.
     * @return A vector of matrices representing the windows.
     */
    static std::vector<Eigen::MatrixXd> create_windows(const MatrixXd& data, int windowSize, double overlap);

    /**
     * @brief Generates spectrograms from the input windows.
     * @param windows A vector of matrices representing the windows.
     * @param FFT_SIZE The size of the FFT.
     * @param FFT_OVERLAP The overlap between consecutive FFTs.
     * @return A nested vector of spectrogram matrices.
     */
    static std::vector<std::vector<arma::mat>> generate_spectrograms(const std::vector<Eigen::MatrixXd>& windows, int FFT_SIZE, int FFT_OVERLAP);

    /**
     * @brief Finds the global minimum and maximum values in the spectrograms.
     * @param spectrograms A nested vector of spectrogram matrices.
     * @return A pair containing the global minimum and maximum values.
     */
    static std::pair<double, double> find_global_min_max(const std::vector<std::vector<arma::mat>>& spectrograms);
    static std::pair<double, double> find_mean_std(const std::vector<std::vector<arma::mat>>& spectrograms);
    /**
     * @brief Normalizes spectrograms using global min-max values.
     * @param spectrograms A nested vector of spectrogram matrices.
     * @param global_min The global minimum value for normalization.
     * @param global_max The global maximum value for normalization.
     * @return A nested vector of globally normalized spectrogram matrices.
     */
    static std::vector<std::vector<arma::mat>> global_normalize(const std::vector<std::vector<arma::mat>>& spectrograms, double global_min, double global_max);
    static std::vector<std::vector<arma::mat>> standardize_spectrograms(const std::vector<std::vector<arma::mat>>& spectrograms, double mean, double stddev);
    /**
     * @brief Normalizes spectrograms using local min-max values.
     * @param spectrograms A nested vector of spectrogram matrices.
     * @return A nested vector of locally normalized spectrogram matrices.
     */
    static std::vector<std::vector<arma::mat>> local_normalize(const std::vector<std::vector<arma::mat>>& spectrograms);

    /**
     * @brief Concatenates global and local normalized spectrograms into a 4D tensor.
     * @param global A nested vector of globally normalized spectrogram matrices.
     * @param local A nested vector of locally normalized spectrogram matrices.
     * @return A 4D tensor containing the concatenated spectrograms.
     */
    static Eigen::Tensor<double, 4> concatenate_global_local(const std::vector<std::vector<arma::mat>>& global, const std::vector<std::vector<arma::mat>>& local);

    /**
     * @brief Applies max pooling to a 4D tensor.
     * @param tensor The input 4D tensor.
     * @param pool_height The height of the pooling window.
     * @param pool_width The width of the pooling window.
     * @param stride The stride of the pooling window.
     * @return A 4D tensor after max pooling.
     */
    static Eigen::Tensor<double, 4> apply_max_pooling(const Eigen::Tensor<double, 4>& tensor, int pool_height, int pool_width, int stride);

    /**
     * @brief Applies min pooling to a 4D tensor.
     * @param tensor The input 4D tensor.
     * @param pool_height The height of the pooling window.
     * @param pool_width The width of the pooling window.
     * @param stride The stride of the pooling window.
     * @return A 4D tensor after min pooling.
     */
    static Eigen::Tensor<double, 4> apply_min_pooling(const Eigen::Tensor<double, 4>& tensor, int pool_height, int pool_width, int stride);

    /**
     * @brief Applies mean pooling to a 4D tensor.
     * @param tensor The input 4D tensor.
     * @param pool_height The height of the pooling window.
     * @param pool_width The width of the pooling window.
     * @param stride The stride of the pooling window.
     * @return A 4D tensor after mean pooling.
     */
    static Eigen::Tensor<double, 4> apply_mean_pooling(const Eigen::Tensor<double, 4>& tensor, int pool_height, int pool_width, int stride);
};

/**
 * @brief Class for preparing training data.
 */
class Train {
private:
/**
 * @brief Converts an Eigen::Tensor to a NumPy array using pybind11.
 *
 * This function converts a 4D Eigen::Tensor to a NumPy array. It is useful for integrating C++ preprocessing 
 * steps with Python-based machine learning frameworks.
 *
 * @param tensor The input 4D Eigen::Tensor to be converted.
 * @return A pybind11::array_t<double> representing the input tensor as a NumPy array.
 */
static pybind11::array_t<double> tensor_to_numpy(const Eigen::Tensor<double, 4>& tensor);

static pybind11::array_t<double> tensor_to_numpy(const std::vector<Eigen::MatrixXd>& tensor);
public:

    /**
     * @brief Prepares training and anomaly data for model training.
     * @param train_file The path to the training data CSV file.
     * @param anomaly_file The path to the anomaly data CSV file.
     * @return A 4D tensor of the preprocessed data as a NumPy array.
     */
    static pybind11::array_t<double> process_csv_to_tensor(const std::string& train_file,int windowSize, int overlap, int FFT_SIZE, int FFT_OVERLAP) ;
    static pybind11::array_t<double> process_window_realtime(Eigen::MatrixXd window ,int FFT_SIZE, int FFT_OVERLAP) ;

};



#endif // ANOMALY_DETECTION_CLASSES_HPP
