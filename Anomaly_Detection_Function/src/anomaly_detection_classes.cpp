    #include "anomaly_detection_classes.hpp"
    //GOOGLE PIXEL 6
    const Eigen::VectorXd PREDEFINED_MAX_VALUES = (Eigen::VectorXd(3) << 25, 25, 25).finished();
    const Eigen::VectorXd PREDEFINED_MIN_VALUES = (Eigen::VectorXd(3) << -25, -25, -25).finished();


    const double GLOBAL_MIN = -140;
    const double GLOBAL_MAX = -3;

    

    /**
     * @brief Reads a CSV file and returns its data as an Eigen::MatrixXd.
     *
     * This function reads the specified CSV file, extracts the numerical data 
     * from the first three columns, and stores it in an Eigen::MatrixXd object.
     *
     * @param filename The path to the CSV file to read.
     * @return An Eigen::MatrixXd containing the numerical data from the first 
     *         three columns of the CSV file.
     */
    MatrixXd CSVReader::readCSV(const std::string& filename) {
        std::cout << "Reading CSV file: " << filename << std::endl;
        std::ifstream file(filename); // Open the file
        if (!file.is_open()) { // Check if the file is open
            std::cerr << "Error: Unable to open file " << filename << std::endl;
            return MatrixXd(); // Return an empty matrix if the file can't be opened
        }

        std::stringstream ss;
        ss << file.rdbuf(); // Read the entire file content into a stringstream

        MatrixXd data; // Matrix to store the data
        std::string line;
        std::vector<std::vector<double>> values; // Vector to store the parsed values
        while (std::getline(ss, line)) { // Read the file line by line
            std::istringstream iss(line); // Create a stringstream from the line
            std::vector<double> row; // Vector to store the parsed row
            std::string token;
            bool first = true; // Flag to skip the first column
            int colCount = 0; // Column counter
            while (std::getline(iss, token, ',')) { // Parse the line token by token
                if (first) { // Skip the first column
                    first = false;
                    continue;
                }
                if (colCount < 3) { // Only take the first three columns
                    row.push_back(std::stod(token)); // Convert the token to double and add to the row
                }
                ++colCount; // Increment the column counter
            }
            values.push_back(row); // Add the parsed row to the values vector
        }

        data.resize(values.size(), std::min(values[0].size(), size_t(3))); // Resize the matrix to match the number of rows and up to three columns
        for (size_t i = 0; i < values.size(); ++i) { // Fill the matrix with the parsed data
            for (size_t j = 0; j < std::min(values[i].size(), size_t(3)); ++j) { // Only consider up to three columns
                data(i, j) = values[i][j]; // Assign the value to the matrix
            }
        }

        return data; // Return the populated matrix
    }
    /**
     * @brief Normalizes the data using Min-Max normalization.
     *
     * This function performs Min-Max normalization on the given data matrix. Each column of the data is normalized 
     * based on the provided minimum and maximum values for that column. The normalization formula is:
     * normalized_value = (value - min) / (max - min)
     *
     * @param data The data matrix to be normalized.
     * @param min_values A vector containing the minimum values for each column.
     * @param max_values A vector containing the maximum values for each column.
     * @return A MatrixXd containing the normalized data. If there is a dimension mismatch, an empty matrix is returned.
     */
    MatrixXd DataProcessor::min_max_normalize(const MatrixXd& data, const VectorXd& min_values, const VectorXd& max_values) {
        if (data.cols() != min_values.size() || data.cols() != max_values.size()) {
            std::cerr << "Error: Dimensions of data and min/max values do not match." << std::endl;
            return MatrixXd();
        }

        MatrixXd normalized_data(data.rows(), data.cols());

        for (int col = 0; col < data.cols(); ++col) {
            VectorXd min_col = min_values(col) * VectorXd::Ones(data.rows());
            VectorXd max_col = max_values(col) * VectorXd::Ones(data.rows());

            normalized_data.col(col) = (data.col(col) - min_col).array() / (max_col - min_col).array();
        }

        return normalized_data;
    }

    /**
     * @brief Removes rows containing NaN values from the data matrix.
     *
     * This function iterates through the data matrix and marks rows containing NaN values.
     * It then creates a new matrix excluding those rows.
     *
     * @param data The data matrix from which NaN values are to be removed.
     * @return A MatrixXd containing the data with rows containing NaN values removed.
     */
    MatrixXd DataProcessor::remove_nan(const MatrixXd& data) {
        // Vector to keep track of rows that are valid (do not contain NaN values)
        std::vector<bool> valid_rows(data.rows(), true);

        // Iterate over each row and column to check for NaN values
        for (int row = 0; row < data.rows(); ++row) {
            for (int col = 0; col < data.cols(); ++col) {
                if (std::isnan(data(row, col))) {
                    valid_rows[row] = false; // Mark row as invalid if NaN is found
                    break; // Break the inner loop and move to the next row
                }
            }
        }

        // Create a new matrix with the same number of columns as the original data
        MatrixXd cleaned_data(valid_rows.size(), data.cols());
        int idx = 0; // Index for inserting valid rows into the new matrix

        // Fill the new matrix with valid rows from the original data matrix
        for (int row = 0; row < data.rows(); ++row) {
            if (valid_rows[row]) {
                cleaned_data.row(idx++) = data.row(row);
            }
        }

        // Resize the matrix to remove unused rows
        cleaned_data.conservativeResize(idx, Eigen::NoChange);
        return cleaned_data; // Return the cleaned data matrix
    }


    /**
     * @brief Normalizes a vector of Armadillo matrices using Min-Max normalization.
     *
     * This function normalizes each element in a vector of Armadillo matrices based on the provided minimum 
     * and maximum values. The normalization formula used is:
     * normalized_value = (value - min_val) / (max_val - min_val)
     *
     * @param data A vector of Armadillo matrices to be normalized.
     * @param min_val The minimum value used for normalization.
     * @param max_val The maximum value used for normalization.
     * @return A vector of normalized Armadillo matrices.
     */
    std::vector<arma::mat> SpectrogramGenerator::arma_min_max_normalize(const std::vector<arma::mat>& data, double min_val, double max_val) {
        std::vector<arma::mat> normalized_data; // Vector to store the normalized matrices

        // Iterate over each matrix in the input data
        for (const auto& mat : data) {
            arma::mat normalized_mat(mat.n_rows, mat.n_cols); // Create a new matrix with the same dimensions as the current matrix

            // Iterate over each element in the matrix to apply Min-Max normalization
            for (arma::uword i = 0; i < mat.n_rows; ++i) {
                for (arma::uword j = 0; j < mat.n_cols; ++j) {
                    // Apply the Min-Max normalization formula
                    normalized_mat(i, j) = (mat(i, j) - min_val) / (max_val - min_val);
                }
            }

            normalized_data.push_back(normalized_mat); // Add the normalized matrix to the vector
        }

        return normalized_data; // Return the vector of normalized matrices
    }


    /**
     * @brief Splits the data into overlapping windows.
     *
     * This function splits the input data matrix into overlapping windows of specified size and overlap.
     * Each window is a block of the original matrix.
     *
     * @param data The input data matrix to be split into windows.
     * @param windowSize The number of rows in each window.
     * @param overlap The overlap between consecutive windows.
     * @return A vector of Eigen::MatrixXd, where each matrix is a window of the original data.
     */
    std::vector<Eigen::MatrixXd> SpectrogramGenerator::create_windows(const MatrixXd& data, int windowSize, double overlap) {
    // Calculate the number of windows that can be created with the given window size and overlap
    int numWindows = (data.rows() - windowSize) / overlap + 1;

    // Initialize a vector to store the windows
    std::vector<Eigen::MatrixXd> windows(numWindows);

    // Iterate over the number of windows to create each window
    for (int i = 0; i < numWindows; ++i) {
        // Extract a block of the data matrix to create a window
        windows[i] = data.block(i * overlap, 0, windowSize, data.cols());
    }

    // Return the vector of windows
    return windows;
    }

    /**
     * @brief Generates spectrograms from a vector of data windows.
     *
     * This function generates spectrograms for each column of each data window using the specified FFT size and overlap.
     * The spectrograms are stored in a nested vector where each outer vector corresponds to a window and each inner vector
     * corresponds to the columns' spectrograms within that window.
     *
     * @param windows A vector of Eigen::MatrixXd, where each matrix is a window of the original data.
     * @param FFT_SIZE The size of the FFT to be used for generating the spectrogram.
     * @param FFT_OVERLAP The overlap between consecutive FFTs.
     * @return A nested vector of arma::mat, where each outer vector corresponds to a window and each inner vector
     *         corresponds to the spectrograms of the columns within that window.
     */
    std::vector<std::vector<arma::mat>> SpectrogramGenerator::generate_spectrograms(const std::vector<Eigen::MatrixXd>& windows, int FFT_SIZE, int FFT_OVERLAP) {
    // Initialize a nested vector to store the spectrograms for each window
    std::vector<std::vector<arma::mat>> spectroVectorVector;

    // Iterate over each window in the input vector
    for (const auto& window : windows) {
        // Initialize a vector to store the spectrograms for the current window's columns
        std::vector<arma::mat> spectroVector;

        // Iterate over each column in the current window
        for (int col = 0; col < window.cols(); ++col) {
            // Extract the column as an Eigen vector
            Eigen::VectorXd vCol = window.col(col);
            // Convert the Eigen vector to an Armadillo column vector
            arma::Col<double> armaCol(vCol.data(), vCol.size());
            // Compute the spectrogram using the FFT size and overlap
            arma::mat Pcol = 10 * log10(abs(specgram(armaCol, FFT_SIZE, FFT_OVERLAP)));
            // Extract the relevant rows from the spectrogram matrix
            arma::mat Qcol = Pcol.rows(0, FFT_SIZE / 2);
            // Add the spectrogram of the column to the vector
            spectroVector.push_back(Qcol);
        }

        // Add the vector of spectrograms for the current window to the nested vector
        spectroVectorVector.push_back(spectroVector);
    }

    // Return the nested vector of spectrograms
    return spectroVectorVector;
    }

    /**
     * @brief Finds the global minimum and maximum values in a nested vector of spectrogram matrices.
     *
     * This function iterates through each matrix in a nested vector of spectrograms and determines the
     * global minimum and maximum values across all matrices.
     *
     * @param spectrograms A nested vector of arma::mat, where each outer vector corresponds to a window and each inner vector
     *        corresponds to the spectrograms of the columns within that window.
     * @return A std::pair containing the global minimum and maximum values.
     */
    std::pair<double, double> SpectrogramGenerator::find_global_min_max(const std::vector<std::vector<arma::mat>>& spectrograms) {
    // Initialize global minimum to positive infinity and global maximum to negative infinity
    double global_min = std::numeric_limits<double>::infinity();
    double global_max = -std::numeric_limits<double>::infinity();

    // Iterate over each window in the nested vector
    for (const auto& window : spectrograms) {
        // Iterate over each matrix in the current window
        for (const auto& mat : window) {
            // Find the local minimum and maximum values in the current matrix
            double local_min = mat.min();
            double local_max = mat.max();
            // Update the global minimum and maximum values if necessary
            if (local_min < global_min) global_min = local_min;
            if (local_max > global_max) global_max = local_max;
        }
    }

    // Return the global minimum and maximum values as a pair
    return std::make_pair(global_min, global_max);
    }


    std::pair<double, double> SpectrogramGenerator::find_mean_std(const std::vector<std::vector<arma::mat>>& spectrograms) {
        // Vector to store all values from all matrices
        std::vector<double> all_values;

        // Iterate over each window in the nested vector
        for (const auto& window : spectrograms) {
            // Iterate over each matrix in the current window
            for (const auto& mat : window) {
                // Flatten the matrix and add its values to the all_values vector
                all_values.insert(all_values.end(), mat.begin(), mat.end());
            }
        }

        // Calculate the mean of all values
        double mean = std::accumulate(all_values.begin(), all_values.end(), 0.0) / all_values.size();

        // Calculate the standard deviation of all values
        double variance = std::accumulate(all_values.begin(), all_values.end(), 0.0, 
                                        [mean](double sum, double val) { return sum + (val - mean) * (val - mean); }) / all_values.size();
        double stddev = std::sqrt(variance);

        // Return the mean and standard deviation as a pair
        return std::make_pair(mean, stddev);
    }
    /**
     * @brief Normalizes a nested vector of spectrogram matrices using global min-max normalization.
     *
     * This function normalizes each matrix in a nested vector of spectrograms using the provided global minimum 
     * and maximum values. The normalization formula used is:
     * normalized_value = (value - global_min) / (global_max - global_min)
     *
     * @param spectrograms A nested vector of arma::mat, where each outer vector corresponds to a window and each inner vector
     *        corresponds to the spectrograms of the columns within that window.
     * @param global_min The global minimum value used for normalization.
     * @param global_max The global maximum value used for normalization.
     * @return A nested vector of normalized arma::mat, where each outer vector corresponds to a window and each inner vector
     *         corresponds to the normalized spectrograms of the columns within that window.
     */
    std::vector<std::vector<arma::mat>> SpectrogramGenerator::global_normalize(const std::vector<std::vector<arma::mat>>& spectrograms, double global_min, double global_max) {
    // Initialize a nested vector to store the normalized spectrograms
    std::vector<std::vector<arma::mat>> normalized_spectrograms;

    // Iterate over each window in the input spectrograms
    for (const auto& window : spectrograms) {
        // Normalize each matrix in the current window using the provided global min and max values
        normalized_spectrograms.push_back(arma_min_max_normalize(window, global_min, global_max));
    }

    // Return the nested vector of normalized spectrograms
    return normalized_spectrograms;
    }

    std::vector<std::vector<arma::mat>> SpectrogramGenerator::standardize_spectrograms(const std::vector<std::vector<arma::mat>>& spectrograms, double mean, double stddev) {
    std::vector<std::vector<arma::mat>> standardized_spectrograms;

    // Iterate over each window in the input spectrograms
    for (const auto& window : spectrograms) {
        std::vector<arma::mat> standardized_window;

        // Iterate over each matrix in the current window
        for (const auto& mat : window) {
            // Apply standardization to each element in the matrix
            arma::mat standardized_mat = (mat - mean) / stddev;
            standardized_window.push_back(standardized_mat);
        }

        standardized_spectrograms.push_back(standardized_window);
    }

    return standardized_spectrograms;
}


    /**
     * @brief Normalizes each spectrogram matrix locally using its own min-max values.
     *
     * This function normalizes each matrix in a nested vector of spectrograms using local min-max normalization.
     * The normalization formula used is:
     * normalized_value = (value - local_min) / (local_max - local_min)
     *
     * @param spectrograms A nested vector of arma::mat, where each outer vector corresponds to a window and each inner vector
     *        corresponds to the spectrograms of the columns within that window.
     * @return A nested vector of locally normalized arma::mat, where each outer vector corresponds to a window and each inner vector
     *         corresponds to the normalized spectrograms of the columns within that window.
     */
    std::vector<std::vector<arma::mat>> SpectrogramGenerator::local_normalize(const std::vector<std::vector<arma::mat>>& spectrograms) {
    // Initialize a nested vector to store the locally normalized spectrograms
    std::vector<std::vector<arma::mat>> normalized_spectrograms;

    // Iterate over each window in the input spectrograms
    for (const auto& window : spectrograms) {
        // Initialize a vector to store the locally normalized matrices for the current window
        std::vector<arma::mat> local_normalized_window;

        // Iterate over each matrix in the current window
        for (const auto& mat : window) {
            // Find the local minimum and maximum values for the current matrix
            double local_min = mat.min();
            double local_max = mat.max();

            // Normalize the current matrix using its local min and max values
            local_normalized_window.push_back(arma_min_max_normalize({mat}, local_min, local_max)[0]);
        }

        // Add the locally normalized window to the nested vector
        normalized_spectrograms.push_back(local_normalized_window);
    }

    // Return the nested vector of locally normalized spectrograms
    return normalized_spectrograms;
    }

    /**
     * @brief Concatenates global and local spectrograms into a 4D tensor.
     *
     * This function concatenates the global and local normalized spectrograms into a single 4D tensor. 
     * The tensor dimensions are [num_windows, rows, cols, channels], where channels consist of 3 global and 3 local spectrograms.
     *
     * @param global A nested vector of global arma::mat, where each outer vector corresponds to a window and each inner vector
     *        corresponds to the spectrograms of the columns within that window.
     * @param local A nested vector of local arma::mat, where each outer vector corresponds to a window and each inner vector
     *        corresponds to the spectrograms of the columns within that window.
     * @return A 4D tensor with the concatenated global and local spectrograms.
     */
    Tensor<double, 4> SpectrogramGenerator::concatenate_global_local(const std::vector<std::vector<arma::mat>>& global, const std::vector<std::vector<arma::mat>>& local) {
    // Get the dimensions for the tensor
    size_t num_windows = global.size();
    size_t rows = global[0][0].n_rows;
    size_t cols = global[0][0].n_cols;
    size_t channels = 6;  // 3 global + 3 local

    // Initialize the 4D tensor
    Tensor<double, 4> tensor(num_windows, rows, cols, channels);

    // Iterate over the number of windows
    for (size_t i = 0; i < num_windows; ++i) {
        // Iterate over the first three channels for global and the next three for local
        for (size_t ch = 0; ch < 3; ++ch) {
            // Iterate over the rows and columns of the spectrograms
            for (size_t r = 0; r < rows; ++r) {
                for (size_t c = 0; c < cols; ++c) {
                    // Assign global spectrogram values to the tensor
                    tensor(i, r, c, ch) = global[i][ch](r, c);
                    // Assign local spectrogram values to the tensor
                    tensor(i, r, c, ch + 3) = local[i][ch](r, c);
                }
            }
        }
    }

    // Return the concatenated tensor
    return tensor;
    }

    /**
     * @brief Applies max pooling to a 4D tensor.
     *
     * This function performs max pooling on the input 4D tensor with the specified pool height, pool width, and stride.
     * Max pooling reduces the dimensions of the tensor by taking the maximum value in each pooling window.
     *
     * @param tensor The input 4D tensor to be pooled.
     * @param pool_height The height of the pooling window.
     * @param pool_width The width of the pooling window.
     * @param stride The stride with which the pooling window moves across the tensor.
     * @return A 4D tensor with reduced dimensions after max pooling.
     */
    Eigen::Tensor<double, 4> SpectrogramGenerator::apply_max_pooling(const Eigen::Tensor<double, 4>& tensor, int pool_height, int pool_width, int stride) {
    // Get the dimensions of the input tensor
    int batch_size = tensor.dimension(0);
    int height = tensor.dimension(1);
    int width = tensor.dimension(2);
    int channels = tensor.dimension(3);

    // Calculate the dimensions of the output tensor after pooling
    int out_height = (height - pool_height) / stride + 1;
    int out_width = (width - pool_width) / stride + 1;

    // Initialize the output tensor with the calculated dimensions
    Eigen::Tensor<double, 4> pooled_tensor(batch_size, out_height, out_width, channels);

    // Iterate over each element in the batch
    for (int b = 0; b < batch_size; ++b) {
        // Iterate over each channel
        for (int c = 0; c < channels; ++c) {
            // Iterate over the height of the output tensor
            for (int h = 0; h < out_height; ++h) {
                // Iterate over the width of the output tensor
                for (int w = 0; w < out_width; ++w) {
                    // Initialize the maximum value for the current pooling window
                    double max_value = std::numeric_limits<double>::lowest();
                    // Iterate over the pooling window
                    for (int ph = 0; ph < pool_height; ++ph) {
                        for (int pw = 0; pw < pool_width; ++pw) {
                            // Calculate the index in the input tensor
                            int h_index = h * stride + ph;
                            int w_index = w * stride + pw;
                            // Check if the index is within the bounds of the input tensor
                            if (h_index < height && w_index < width) {
                                // Update the maximum value for the current pooling window
                                max_value = std::max(max_value, tensor(b, h_index, w_index, c));
                            }
                        }
                    }
                    // Assign the maximum value to the output tensor
                    pooled_tensor(b, h, w, c) = max_value;
                }
            }
        }
    }

    // Return the pooled tensor
    return pooled_tensor;
    }

    /**
     * @brief Applies mean pooling to a 4D tensor.
     *
     * This function performs mean pooling on the input 4D tensor with the specified pool height, pool width, and stride.
     * Mean pooling reduces the dimensions of the tensor by taking the average value in each pooling window.
     *
     * @param tensor The input 4D tensor to be pooled.
     * @param pool_height The height of the pooling window.
     * @param pool_width The width of the pooling window.
     * @param stride The stride with which the pooling window moves across the tensor.
     * @return A 4D tensor with reduced dimensions after mean pooling.
     */
    Eigen::Tensor<double, 4> SpectrogramGenerator::apply_mean_pooling(const Eigen::Tensor<double, 4>& tensor, int pool_height, int pool_width, int stride) {
    // Get the dimensions of the input tensor
    int batch_size = tensor.dimension(0);
    int height = tensor.dimension(1);
    int width = tensor.dimension(2);
    int channels = tensor.dimension(3);

    // Calculate the dimensions of the output tensor after pooling
    int out_height = (height - pool_height) / stride + 1;
    int out_width = (width - pool_width) / stride + 1;

    // Initialize the output tensor with the calculated dimensions
    Eigen::Tensor<double, 4> pooled_tensor(batch_size, out_height, out_width, channels);

    // Iterate over each element in the batch
    for (int b = 0; b < batch_size; ++b) {
        // Iterate over each channel
        for (int c = 0; c < channels; ++c) {
            // Iterate over the height of the output tensor
            for (int h = 0; h < out_height; ++h) {
                // Iterate over the width of the output tensor
                for (int w = 0; w < out_width; ++w) {
                    // Initialize the sum value for the current pooling window
                    double sum_value = 0.0;
                    // Iterate over the pooling window
                    for (int ph = 0; ph < pool_height; ++ph) {
                        for (int pw = 0; pw < pool_width; ++pw) {
                            // Calculate the index in the input tensor
                            int h_index = h * stride + ph;
                            int w_index = w * stride + pw;
                            // Check if the index is within the bounds of the input tensor
                            if (h_index < height && w_index < width) {
                                // Accumulate the value for the current pooling window
                                sum_value += tensor(b, h_index, w_index, c);
                            }
                        }
                    }
                    // Assign the average value to the output tensor
                    pooled_tensor(b, h, w, c) = sum_value / (pool_height * pool_width);
                }
            }
        }
    }

    // Return the pooled tensor
    return pooled_tensor;
    }
    /**
     * @brief Applies min pooling to a 4D tensor.
     *
     * This function performs min pooling on the input 4D tensor with the specified pool height, pool width, and stride.
     * Min pooling reduces the dimensions of the tensor by taking the minimum value in each pooling window.
     *
     * @param tensor The input 4D tensor to be pooled.
     * @param pool_height The height of the pooling window.
     * @param pool_width The width of the pooling window.
     * @param stride The stride with which the pooling window moves across the tensor.
     * @return A 4D tensor with reduced dimensions after min pooling.
     */
    Eigen::Tensor<double, 4> SpectrogramGenerator::apply_min_pooling(const Eigen::Tensor<double, 4>& tensor, int pool_height, int pool_width, int stride) {
    // Get the dimensions of the input tensor
    int batch_size = tensor.dimension(0);
    int height = tensor.dimension(1);
    int width = tensor.dimension(2);
    int channels = tensor.dimension(3);

    // Calculate the dimensions of the output tensor after pooling
    int out_height = (height - pool_height) / stride + 1;
    int out_width = (width - pool_width) / stride + 1;

    // Initialize the output tensor with the calculated dimensions
    Eigen::Tensor<double, 4> pooled_tensor(batch_size, out_height, out_width, channels);

    // Iterate over each element in the batch
    for (int b = 0; b < batch_size; ++b) {
        // Iterate over each channel
        for (int c = 0; c < channels; ++c) {
            // Iterate over the height of the output tensor
            for (int h = 0; h < out_height; ++h) {
                // Iterate over the width of the output tensor
                for (int w = 0; w < out_width; ++w) {
                    // Initialize the minimum value for the current pooling window
                    double min_value = std::numeric_limits<double>::max();
                    // Iterate over the pooling window
                    for (int ph = 0; ph < pool_height; ++ph) {
                        for (int pw = 0; pw < pool_width; ++pw) {
                            // Calculate the index in the input tensor
                            int h_index = h * stride + ph;
                            int w_index = w * stride + pw;
                            // Check if the index is within the bounds of the input tensor
                            if (h_index < height && w_index < width) {
                                // Update the minimum value for the current pooling window
                                min_value = std::min(min_value, tensor(b, h_index, w_index, c));
                            }
                        }
                    }
                    // Assign the minimum value to the output tensor
                    pooled_tensor(b, h, w, c) = min_value;
                }
            }
        }
    }

    // Return the pooled tensor
    return pooled_tensor;
    }

    /**
     * @brief Converts an Eigen::Tensor to a NumPy array using pybind11.
     *
     * This function converts a 4D Eigen::Tensor to a NumPy array. It is useful for integrating C++ preprocessing 
     * steps with Python-based machine learning frameworks.
     *
     * @param tensor The input 4D Eigen::Tensor to be converted.
     * @return A pybind11::array_t<double> representing the input tensor as a NumPy array.
     */
    pybind11::array_t<double> Train::tensor_to_numpy(const Eigen::Tensor<double, 4>& tensor) {
    // Get the dimensions of the tensor
    auto shape = tensor.dimensions();
    // Create a pybind11 array with the same shape as the tensor
    pybind11::array_t<double> array({shape[0], shape[1], shape[2], shape[3]});
    // Request a writable buffer from the pybind11 array
    auto buffer = array.request();
    // Get the pointer to the data buffer
    double *ptr = static_cast<double *>(buffer.ptr);

    // Copy data from the Eigen tensor to the pybind11 array
    for (int i = 0; i < shape[0]; ++i)
        for (int j = 0; j < shape[1]; ++j)
            for (int k = 0; k < shape[2]; ++k)
                for (int l = 0; l < shape[3]; ++l)
                    ptr[i * shape[1] * shape[2] * shape[3] + j * shape[2] * shape[3] + k * shape[3] + l] = tensor(i, j, k, l);

    // Return the pybind11 array
    return array;
    }

    pybind11::array_t<double> Train::tensor_to_numpy(const std::vector<Eigen::MatrixXd>& tensor) {
    // Determine the dimensions of the tensor
    // Assuming tensor is non-empty and all matrices have the same shape
    size_t dim0 = tensor.size();
    size_t dim1 = tensor[0].rows();
    size_t dim2 = tensor[0].cols();

    // Create a pybind11 array with the same shape as the tensor
    pybind11::array_t<double> array({dim0, dim1, dim2});

    // Request a writable buffer from the pybind11 array
    auto buffer = array.request();
    // Get the pointer to the data buffer
    double *ptr = static_cast<double *>(buffer.ptr);

    // Copy data from the std::vector<Eigen::MatrixXd> to the pybind11 array
    for (size_t i = 0; i < dim0; ++i) {
        for (size_t j = 0; j < dim1; ++j) {
            for (size_t k = 0; k < dim2; ++k) {
                ptr[i * dim1 * dim2 + j * dim2 + k] = tensor[i](j, k);
            }
        }
    }

    // Return the pybind11 array
    return array;
}

    /**
     * @brief Wrapper function to preprocess CSV data in C++ and return a tensor for training in Python.
     *
     * This function reads train and anomaly data from CSV files, preprocesses them by normalizing, cleaning, and generating spectrograms,
     * and then returns the data as a 4D NumPy array for training a model in Python.
     *
     * @param train_file The path to the training data CSV file.
     * @param anomaly_file The path to the anomaly data CSV file.
     * @return A pybind11::array_t<double> representing the preprocessed data as a 4D tensor.
     */
    pybind11::array_t<double> Train::process_csv_to_tensor(const std::string& train_file,int windowSize, int overlap, int FFT_SIZE, int FFT_OVERLAP) {
    // Reading CSV files
    MatrixXd train_data = CSVReader::readCSV(train_file);

    // Check if the data is read correctly
    if (train_data.size() == 0) {
        std::cerr << "Error: Failed to read CSV files." << std::endl;
        return pybind11::array_t<double>(); // Return an empty array if there's an error
    }



    // VectorXd max_values_global = max_values_train.cwiseMax(max_values_anomaly);
    // VectorXd min_values_global = min_values_train.cwiseMin(min_values_anomaly);

    VectorXd max_values_global = PREDEFINED_MAX_VALUES;
    VectorXd min_values_global = PREDEFINED_MIN_VALUES;

    
    // Normalize the data
    MatrixXd train_normalized = DataProcessor::min_max_normalize(train_data, min_values_global, max_values_global);

    // Remove rows with NaN values
    MatrixXd train_cleaned = DataProcessor::remove_nan(train_normalized);

   // std::vector<Eigen::MatrixXd> anomalyWindows = SpectrogramGenerator::create_windows(anomaly_cleaned, windowSize, overlap);
    std::vector<Eigen::MatrixXd> trainWindows = SpectrogramGenerator::create_windows(train_cleaned, windowSize, overlap);

    //std::vector<std::vector<arma::mat>> anomalySpectrograms = SpectrogramGenerator::generate_spectrograms(anomalyWindows, FFT_SIZE, FFT_OVERLAP);
    std::vector<std::vector<arma::mat>> trainSpectrograms = SpectrogramGenerator::generate_spectrograms(trainWindows, FFT_SIZE, FFT_OVERLAP);

    auto global_min=GLOBAL_MIN;
    auto global_max=GLOBAL_MAX;
    // Apply global normalization standardize_spectrograms
    std::vector<std::vector<arma::mat>> global_normalized_trainSpectrograms = SpectrogramGenerator::global_normalize(trainSpectrograms, global_min, global_max);
    //std::vector<std::vector<arma::mat>> global_normalized_trainSpectrograms = SpectrogramGenerator::standardize_spectrograms(trainSpectrograms, global_mean, global_std);
    // Apply local normalization
    std::vector<std::vector<arma::mat>> local_normalized_trainSpectrograms = SpectrogramGenerator::local_normalize(trainSpectrograms);

    // Concatenate global and local normalized spectrograms into one tensor
    Eigen::Tensor<double, 4> concatenated_tensor = SpectrogramGenerator::concatenate_global_local(global_normalized_trainSpectrograms, local_normalized_trainSpectrograms);



    // Apply max pooling    //VectorXd max_values_global = max_values_train.cwiseMax(max_values_anomaly);
    //VectorXd min_values_global = min_values_train.cwiseMin(min_values_anomaly);
    Eigen::Tensor<double, 4> pooled_tensor = SpectrogramGenerator::apply_max_pooling(concatenated_tensor, 3, 3, 2);

    Eigen::Tensor<double, 4> mean_tensor= SpectrogramGenerator::apply_mean_pooling(concatenated_tensor, 3, 3, 2);

    Eigen::Tensor<double, 4> min_tensor= SpectrogramGenerator::apply_min_pooling(concatenated_tensor, 3, 3, 2);
  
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
    // Convert the concatenated tensor to a NumPy array and return
    return Train::tensor_to_numpy(concatenated_result);
    }



pybind11::array_t<double> Train::process_window_realtime(Eigen::MatrixXd window ,int FFT_SIZE, int FFT_OVERLAP) {



    VectorXd max_values_global = PREDEFINED_MAX_VALUES;
    VectorXd min_values_global = PREDEFINED_MIN_VALUES;

    
    // Normalize the data
    MatrixXd window_normalized = DataProcessor::min_max_normalize(window, min_values_global, max_values_global);

    // Remove rows with NaN values
    MatrixXd window_cleaned = DataProcessor::remove_nan(window_normalized);



    //std::vector<std::vector<arma::mat>> anomalySpectrograms = SpectrogramGenerator::generate_spectrograms(anomalyWindows, FFT_SIZE, FFT_OVERLAP);
    std::vector<std::vector<arma::mat>> Spectrograms = SpectrogramGenerator::generate_spectrograms({window_cleaned}, FFT_SIZE, FFT_OVERLAP);

    auto global_min=GLOBAL_MIN;
    auto global_max=GLOBAL_MAX;
    // Apply global normalization standardize_spectrograms
    std::vector<std::vector<arma::mat>> global_normalized_trainSpectrograms = SpectrogramGenerator::global_normalize(Spectrograms, global_min, global_max);
    //std::vector<std::vector<arma::mat>> global_normalized_trainSpectrograms = SpectrogramGenerator::standardize_spectrograms(trainSpectrograms, global_mean, global_std);
    // Apply local normalization
    std::vector<std::vector<arma::mat>> local_normalized_trainSpectrograms = SpectrogramGenerator::local_normalize(Spectrograms);

    // Concatenate global and local normalized spectrograms into one tensor
    Eigen::Tensor<double, 4> concatenated_tensor = SpectrogramGenerator::concatenate_global_local(global_normalized_trainSpectrograms, local_normalized_trainSpectrograms);



    // Apply max pooling    //VectorXd max_values_global = max_values_train.cwiseMax(max_values_anomaly);
    //VectorXd min_values_global = min_values_train.cwiseMin(min_values_anomaly);
    Eigen::Tensor<double, 4> pooled_tensor = SpectrogramGenerator::apply_max_pooling(concatenated_tensor, 3, 3, 2);

    Eigen::Tensor<double, 4> mean_tensor= SpectrogramGenerator::apply_mean_pooling(concatenated_tensor, 3, 3, 2);

    Eigen::Tensor<double, 4> min_tensor= SpectrogramGenerator::apply_min_pooling(concatenated_tensor, 3, 3, 2);
  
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
    // Convert the concatenated tensor to a NumPy array and return
    return Train::tensor_to_numpy(concatenated_result);
    }

