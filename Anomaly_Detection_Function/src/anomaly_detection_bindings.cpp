#include <pybind11/pybind11.h>
#include <pybind11/eigen.h>
#include <pybind11/stl.h>
#include <pybind11/numpy.h>
#include <armadillo>
#include "anomaly_detection_classes.hpp"

namespace py = pybind11;

PYBIND11_MODULE(anomaly_detection_module, m) {
    m.doc() = "Anomaly Detection using Spectrogram Analysis";

    // Bind Train class and its static methods in a single class definition
    py::class_<Train>(m, "Train")
        .def_static("process_csv_to_tensor", &Train::process_csv_to_tensor)
        .def_static("process_window_realtime", &Train::process_window_realtime);
}