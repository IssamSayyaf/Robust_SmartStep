# Minimum version of CMake required
cmake_minimum_required(VERSION 3.10)

# Project name and description
project(Anomaly_Detection_Project
    VERSION 1.0
    DESCRIPTION "Anomaly Detection using Spectrogram Analysis"
    LANGUAGES CXX
)

# Print CMake variables
message(STATUS "CMAKE_SOURCE_DIR: ${CMAKE_SOURCE_DIR}")
message(STATUS "CMAKE_BINARY_DIR: ${CMAKE_BINARY_DIR}")

# Set the C++ standard to C++17 and ensure it is required
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED True)

# Compiler flags to optimize and include warnings
set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -O2 -Wall")

# Include directories for Eigen, SigPack, and pybind11 libraries
include_directories(/usr/include/eigen3 /usr/include/sigpack include)

# Find Python and set PYBIND11_FINDPYTHON to ON
find_package(Python3 COMPONENTS Interpreter Development REQUIRED)
set(PYBIND11_FINDPYTHON ON)

# Include Python headersrm -
include_directories(${Python3_INCLUDE_DIRS})

# Add pybind11
find_package(pybind11 REQUIRED)

# List of source files for the project
set(SOURCES
    src/anomaly_detection_classes.cpp
    src/anomaly_detection_bindings.cpp
    main_feature_generate.cpp
)

# Name of the executable to be generated
set(EXECUTABLE anomaly_detection)

# Add the executable target with the specified source files
add_executable(${EXECUTABLE} ${SOURCES})

# Link the executable with the necessary libraries (FFTW, math library, and Python)
target_link_libraries(${EXECUTABLE} fftw3 m ${Python3_LIBRARIES})

# Create a Python module
pybind11_add_module(anomaly_detection_module src/anomaly_detection_bindings.cpp src/anomaly_detection_classes.cpp)

# Link the Python module with necessary libraries
target_link_libraries(anomaly_detection_module PRIVATE fftw3 m ${Python3_LIBRARIES})

# Add a custom target to generate documentation using Doxygen
find_package(Doxygen)

if (DOXYGEN_FOUND)
    set(DOXYGEN_IN ${CMAKE_CURRENT_SOURCE_DIR}/Doxyfile.in)
    set(DOXYGEN_OUT ${CMAKE_CURRENT_BINARY_DIR}/Doxyfile)

    # Configure the Doxyfile
    configure_file(${DOXYGEN_IN} ${DOXYGEN_OUT} @ONLY)

    # Add a custom target to run Doxygen
    add_custom_target(doc_doxygen ALL
        COMMAND ${DOXYGEN_EXECUTABLE} ${DOXYGEN_OUT}
        WORKING_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}
        COMMENT "Generating API documentation with Doxygen"
        VERBATIM
    )

    # Add a custom target to start a Python HTTP server for the HTML documentation
    add_custom_target(serve_html
        COMMAND ${CMAKE_COMMAND} -E echo "Starting Python HTTP server"
        COMMAND python3 -m http.server --directory ${CMAKE_BINARY_DIR}/docs/html 8000
        DEPENDS doc_doxygen
        WORKING_DIRECTORY ${CMAKE_BINARY_DIR}
        COMMENT "Serving HTML documentation at http://localhost:8000"
        VERBATIM
    )

    # Optionally build the LaTeX documentation
    find_program(PDFLATEX_COMPILER pdflatex)
    if (PDFLATEX_COMPILER)
        add_custom_target(doc_latex ALL
            COMMAND ${CMAKE_COMMAND} -E echo "Building LaTeX documentation with Doxygen"
            COMMAND ${CMAKE_COMMAND} -E chdir ${CMAKE_BINARY_DIR}/docs/latex make
            DEPENDS doc_doxygen
            WORKING_DIRECTORY ${CMAKE_BINARY_DIR}
            COMMENT "Building LaTeX documentation with Doxygen"
            VERBATIM
        )
    else()
        message(WARNING "pdflatex not found, skipping LaTeX documentation build")
    endif()
else()
    message("Doxygen needs to be installed to generate the doxygen documentation")
endif()
