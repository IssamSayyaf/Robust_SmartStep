cmake_minimum_required(VERSION 3.18.1)

project(FeaturesPreProcessing)

# For Linux: sudo apt install libeigen3-dev cmake python3-pybind11
# For Windows: Eigen can be downloaded here: https://eigen.tuxfamily.org/index.php?title=Main_Page, it is a header only library
#              EXTERNAL_LIBS is an environment variable which points to a root directory to external libraries used in the project
if (WIN32)
    set(CMAKE_PREFIX_PATH "$ENV{EXTERNAL_LIBS}/eigen-3.4.0/cmake-build-debug")
endif ()

# build the features library which contains objects that computes the features
find_package(Eigen3 3.4 REQUIRED NO_MODULE)
add_library(features SHARED
        src/features/cpp/Features.cpp
        src/features/cpp/FeaturesCalculator.cpp
        src/features/cpp/FFT.cpp
        src/features/cpp/Filter.cpp
        src/features/cpp/PeakFinder.cpp
        src/features/cpp/Sensors.cpp
)
target_link_libraries(features PUBLIC Eigen3::Eigen)


# create python binding
# we use python to find pybind11 (installed with "pip install pybind11")
find_package(Python3 REQUIRED COMPONENTS Interpreter Development)
find_package(pybind11 REQUIRED HINTS "${Python3_SITEARCH}")


# see https://cython.readthedocs.io/en/latest/src/tutorial/appendix.html
if (WIN32)
    add_link_options(-static-libgcc -static-libstdc++ -Wl,-Bstatic,--whole-archive -lwinpthread -Wl,--no-whole-archive)
endif ()

pybind11_add_module(SmartStep_features src/features/cpp/pyFeatures.cpp)
target_link_libraries(SmartStep_features PRIVATE features)


install(TARGETS features SmartStep_features DESTINATION "${PROJECT_SOURCE_DIR}/libs")

# Windows specific for runtime libraries
if (MINGW)
    get_filename_component(Mingw_Path ${CMAKE_CXX_COMPILER} PATH)
    set(CMAKE_INSTALL_SYSTEM_RUNTIME_LIBS ${Mingw_Path}/libgcc_s_seh-1.dll ${Mingw_Path}/libstdc++-6.dll ${Mingw_Path}/libwinpthread-1.dll)
    install(PROGRAMS ${CMAKE_INSTALL_SYSTEM_RUNTIME_LIBS} DESTINATION "${PROJECT_SOURCE_DIR}/libs")
endif (MINGW)
