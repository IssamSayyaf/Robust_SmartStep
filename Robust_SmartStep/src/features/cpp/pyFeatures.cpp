#include <pybind11/pybind11.h>

#include "Sensors.hpp"
#include "Features.hpp"
#include "FeaturesCalculator.hpp"

namespace py = pybind11;

PYBIND11_MODULE(SmartStep_features, m) {
    py::class_<Sensors>(m, "Sensor")
            .def(py::init<>())
            .def(py::init<double, double, double, double, double, double>())
            .def("set_acc_x", &Sensors::set_acc_x)
            .def("get_acc_x", &Sensors::get_acc_x)

            .def("set_acc_y", &Sensors::set_acc_y)
            .def("get_acc_y", &Sensors::get_acc_y)

            .def("set_acc_z", &Sensors::set_acc_z)
            .def("get_acc_z", &Sensors::get_acc_z)

            .def("set_gyro_x", &Sensors::set_gyro_x)
            .def("get_gyro_x", &Sensors::get_gyro_x)

            .def("set_gyro_y", &Sensors::set_gyro_y)
            .def("get_gyro_y", &Sensors::get_gyro_y)

            .def("set_gyro_z", &Sensors::set_gyro_z)
            .def("get_gyro_z", &Sensors::get_gyro_z)

            .def("set_acc_norm", &Sensors::set_acc_norm)
            .def("get_acc_norm", &Sensors::get_acc_norm)

            .def("set_gyro_norm", &Sensors::set_gyro_norm)
            .def("get_gyro_norm", &Sensors::get_gyro_norm)

            .def("get_sensors_acc_gyro_xyz", &Sensors::get_sensors_acc_gyro_xyz)
            .def("get_sensors_acc_xyz", &Sensors::get_sensors_acc_xyz)
            .def("get_sensors_gyro_xyz", &Sensors::get_sensors_gyro_xyz);

    py::class_<Features>(m, "Features")
            .def(py::init<>())
            .def("set_acc_median_win80", &Features::set_acc_median_win80)
            .def("get_acc_median_win80", &Features::get_acc_median_win80)

            .def("set_acc_kurtosis_win30", &Features::set_acc_kurtosis_win30)
            .def("get_acc_kurtosis_win30", &Features::get_acc_kurtosis_win30)

            .def("set_acc_skewness_win5", &Features::set_acc_skewness_win5)
            .def("get_acc_skewness_win5", &Features::get_acc_skewness_win5)

            .def("set_acc_minElement_win30", &Features::set_acc_minElement_win30)
            .def("get_acc_minElement_win30", &Features::get_acc_minElement_win30)

            .def("set_acc_valley_prominences_win80", &Features::set_acc_valley_prominences_win80)
            .def("get_acc_valley_prominences_win80", &Features::get_acc_valley_prominences_win80)

            .def("set_acc_peak_prominences_win80", &Features::set_acc_peak_prominences_win80)
            .def("get_acc_peak_prominences_win80", &Features::get_acc_peak_prominences_win80)

            .def("set_acc_peak_prominences_win50", &Features::set_acc_peak_prominences_win50)
            .def("get_acc_peak_prominences_win50", &Features::get_acc_peak_prominences_win50)

            .def("set_acc_dominant_frequency", &Features::set_acc_dominant_frequency)
            .def("get_acc_dominant_frequency", &Features::get_acc_dominant_frequency)

            .def("set_gyro_skewness_win70", &Features::set_gyro_skewness_win70)
            .def("get_gyro_skewness_win70", &Features::get_gyro_skewness_win70)

            .def("set_gyro_skewness_win30", &Features::set_gyro_skewness_win30)
            .def("get_gyro_skewness_win30", &Features::get_gyro_skewness_win30)

            .def("set_gyro_maxElement_win60", &Features::set_gyro_maxElement_win60)
            .def("get_gyro_maxElement_win60", &Features::get_gyro_maxElement_win60)

            .def("set_gyro_sma_win80", &Features::set_gyro_sma_win80)
            .def("get_gyro_sma_win80", &Features::get_gyro_sma_win80)

            .def("set_gyro_variance_win20", &Features::set_gyro_variance_win20)
            .def("get_gyro_variance_win20", &Features::get_gyro_variance_win20)

            .def("set_gyro_maxValue_win70", &Features::set_gyro_maxValue_win70)
            .def("get_gyro_maxValue_win70", &Features::get_gyro_maxValue_win70)

            .def("set_gyro_valley_prominences_win80", &Features::set_gyro_valley_prominences_win80)
            .def("get_gyro_valley_prominences_win80", &Features::get_gyro_valley_prominences_win80)

            .def("set_gyro_max_frequency", &Features::set_gyro_max_frequency)
            .def("get_gyro_max_frequency", &Features::get_gyro_max_frequency)

            .def("set_test_accx", &Features::set_test_accx)
            .def("get_test_accx", &Features::get_test_accx);

    py::class_<FeaturesCalculator>(m, "FeaturesCalculator")
            .def(py::init<>())
            .def("computeFeatures", &FeaturesCalculator::computeFeatures);
}