//
//  Features.cpp
//  labcom
//
//  Created by William OCCELLI on 08/04/2022.
//

#include "Features.hpp"

Features::Features() :
        _acc_median_win80(0.0), _acc_kurtosis_win30(0.0), _acc_skewness_win5(0.0), _acc_minElement_win30(0.0),
        _acc_peak_prominences_win50(0.0), _acc_peak_prominences_win80(0.0), _acc_valley_prominences_win80(0.0),
        _gyro_skewness_win70(0.0), _gyro_skewness_win30(0.0), _gyro_maxElement_win60(0.0), _gyro_sma_win80(0.0),
        _gyro_variance_win20(0.0), _gyro_maxValue_win70(0.0), _gyro_valley_prominences_win80(0.0),
        _acc_dominant_frequency(0.0), _gyro_max_frequency(0.0) {}

Features::~Features() {}

void Features::set_test_accx(double test_accx) {
    this->_test_accx = test_accx;
}

double Features::get_test_accx() const {
    return this->_test_accx;
}

//Accelerometer features
void Features::set_acc_median_win80(double acc_median_win80) {
    this->_acc_median_win80 = acc_median_win80;
}

void Features::set_acc_kurtosis_win30(double acc_kurtosis_win30) {
    this->_acc_kurtosis_win30 = acc_kurtosis_win30;
}

void Features::set_acc_skewness_win5(double acc_skewness_win5) {
    this->_acc_skewness_win5 = acc_skewness_win5;
}

void Features::set_acc_minElement_win30(double acc_minElement_win30) {
    this->_acc_minElement_win30 = acc_minElement_win30;
}

void Features::set_acc_valley_prominences_win80(double acc_valley_prominences80) {
    this->_acc_valley_prominences_win80 = acc_valley_prominences80;
}

void Features::set_acc_peak_prominences_win50(double acc_peak_prominences50) {
    this->_acc_peak_prominences_win50 = acc_peak_prominences50;
}

void Features::set_acc_peak_prominences_win80(double acc_peak_prominences80) {
    this->_acc_peak_prominences_win80 = acc_peak_prominences80;
}

void Features::set_acc_dominant_frequency(double acc_domfreq1) {
    this->_acc_dominant_frequency = acc_domfreq1;
}

double Features::get_acc_median_win80() const {
    return this->_acc_median_win80;
}

double Features::get_acc_kurtosis_win30() const {
    return this->_acc_kurtosis_win30;
}

double Features::get_acc_skewness_win5() const {
    return this->_acc_skewness_win5;
}

double Features::get_acc_minElement_win30() const {
    return this->_acc_minElement_win30;
}

double Features::get_acc_peak_prominences_win50() const {
    return this->_acc_peak_prominences_win50;
}

double Features::get_acc_peak_prominences_win80() const {
    return this->_acc_peak_prominences_win80;
}

double Features::get_acc_valley_prominences_win80() const {
    return this->_acc_valley_prominences_win80;
}

double Features::get_acc_dominant_frequency() const {
    return this->_acc_dominant_frequency;
}

// Gyroscope
void Features::set_gyro_skewness_win70(double gyro_skewness_win70) {
    this->_gyro_skewness_win70 = gyro_skewness_win70;
}

void Features::set_gyro_skewness_win30(double gyro_skewness_win30) {
    this->_gyro_skewness_win30 = gyro_skewness_win30;
}

void Features::set_gyro_maxElement_win60(double gyro_maxElement_win60) {
    this->_gyro_maxElement_win60 = gyro_maxElement_win60;
}

void Features::set_gyro_sma_win80(double gyro_sma_win80) {
    this->_gyro_sma_win80 = gyro_sma_win80;
}

void Features::set_gyro_maxValue_win70(double gyro_maxValue_win70) {
    this->_gyro_maxValue_win70 = gyro_maxValue_win70;
}

void Features::set_gyro_variance_win20(double gyro_variance_win20) {
    this->_gyro_variance_win20 = gyro_variance_win20;
}

void Features::set_gyro_valley_prominences_win80(double gyro_valley_prominences80) {
    this->_gyro_valley_prominences_win80 = gyro_valley_prominences80;
}

void Features::set_gyro_max_frequency(double gyro_max_freq_val) {
    this->_gyro_max_frequency = gyro_max_freq_val;
}

double Features::get_gyro_skewness_win70() const {
    return this->_gyro_skewness_win70;
}

double Features::get_gyro_skewness_win30() const {
    return this->_gyro_skewness_win30;
}

double Features::get_gyro_maxElement_win60() const {
    return this->_gyro_maxElement_win60;
}

double Features::get_gyro_sma_win80() const {
    return this->_gyro_sma_win80;
}

double Features::get_gyro_variance_win20() const {
    return this->_gyro_variance_win20;
}

double Features::get_gyro_maxValue_win70() const {
    return this->_gyro_maxValue_win70;
}

double Features::get_gyro_valley_prominences_win80() const {
    return this->_gyro_valley_prominences_win80;
}

double Features::get_gyro_max_frequency() const {
    return this->_gyro_max_frequency;
}
