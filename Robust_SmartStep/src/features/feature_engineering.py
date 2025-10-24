import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

from libs.SmartStep_features import Sensor, Features
from libs.SmartStep_features import FeaturesCalculator as FC


class FeaturesCalculator(BaseEstimator, TransformerMixin):
    def __init__(self):
        self._features_calculator = FC()
        self._it = 0
        return

    def transform(self, X, y=None):
        sensor = Sensor(X["Accx"], X["Accy"], X["Accz"], X["Gyrx"], X["Gyry"], X["Gyrz"])
        # TODO: check how the counter self._it is used in cpp, it is not clear what is its purpose
        features = self._features_calculator.computeFeatures(sensor, self._it)
        features = pd.DataFrame([[
            features.get_acc_median_win80(),
            features.get_acc_valley_prominences_win80(),
            features.get_acc_kurtosis_win30(),
            features.get_acc_peak_prominences_win50(),
            features.get_acc_skewness_win5(),
            features.get_acc_peak_prominences_win80(),
            features.get_acc_dominant_frequency(),
            features.get_acc_minElement_win30(),

            features.get_gyro_skewness_win70(),
            features.get_gyro_skewness_win30(),
            features.get_gyro_maxElement_win60(),
            features.get_gyro_sma_win80(),
            features.get_gyro_variance_win20(),
            features.get_gyro_maxValue_win70(),
            features.get_gyro_valley_prominences_win80(),
            features.get_gyro_max_frequency()
        ]],
            columns=["acc_median_win80", "acc_valley_prominences_win80", "acc_kurtosis_win30",
                     "acc_peak_prominences_win50", "acc_skewness_win5", "acc_peak_prominences_win80",
                     "acc_dominant_frequency", "acc_minElement_win30",
                     "gyro_skewness_win70", "gyro_skewness_win30", "gyro_maxElement_win60",
                     "gyro_sma_win80", "gyro_variance_win20", "gyro_maxValue_win70",
                     "gyro_valley_prominences_win80", "gyro_max_frequency"])

        self._it += 1
        return features
