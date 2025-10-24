//
//  Features.hpp
//  labcom
//
//  Created by William OCCELLI on 08/04/2022.
//

#ifndef Features_hpp
#define Features_hpp

#include <stdio.h>
#include <vector>

using namespace std;

class Features {
public:
    Features();

    ~Features();


    void set_acc_median_win80(double);

    double get_acc_median_win80() const;

    void set_acc_kurtosis_win30(double);

    double get_acc_kurtosis_win30() const;

    void set_acc_skewness_win5(double);

    double get_acc_skewness_win5() const;

    void set_acc_minElement_win30(double);

    double get_acc_minElement_win30() const;

    void set_acc_valley_prominences_win80(double);

    double get_acc_valley_prominences_win80() const;

    void set_acc_peak_prominences_win80(double);

    double get_acc_peak_prominences_win80() const;

    void set_acc_peak_prominences_win50(double);

    double get_acc_peak_prominences_win50() const;

    void set_acc_dominant_frequency(double);

    double get_acc_dominant_frequency() const;

    void set_gyro_skewness_win70(double);

    double get_gyro_skewness_win70() const;

    void set_gyro_skewness_win30(double);

    double get_gyro_skewness_win30() const;

    void set_gyro_maxElement_win60(double);

    double get_gyro_maxElement_win60() const;

    void set_gyro_sma_win80(double);

    double get_gyro_sma_win80() const;

    void set_gyro_variance_win20(double);

    double get_gyro_variance_win20() const;

    void set_gyro_maxValue_win70(double);

    double get_gyro_maxValue_win70() const;

    void set_gyro_valley_prominences_win80(double);

    double get_gyro_valley_prominences_win80() const;

    void set_gyro_max_frequency(double);

    double get_gyro_max_frequency() const;

    void set_test_accx(double);

    double get_test_accx() const;

private:
    double _test_accx;
    double _acc_median_win80;
    double _acc_kurtosis_win30;
    double _acc_skewness_win5;
    double _acc_minElement_win30;
    double _acc_peak_prominences_win50;
    double _acc_peak_prominences_win80;
    double _acc_valley_prominences_win80;
    double _acc_dominant_frequency;

    double _gyro_skewness_win70;
    double _gyro_skewness_win30;
    double _gyro_maxElement_win60;
    double _gyro_sma_win80;
    double _gyro_variance_win20;
    double _gyro_maxValue_win70;
    double _gyro_valley_prominences_win80;
    double _gyro_max_frequency;
};


#endif /* Features_hpp */
