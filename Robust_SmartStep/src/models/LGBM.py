# -*- coding: utf-8 -*-
"""
Created on Thu Oct 30 2023

@author: fsurmont
"""
import numpy as np
import onnxruntime as rt


# TODO: should derive from sklearn class
class LGBM_ONNX_Inference_base(object):
    def __init__(self, onnx_model_fname: str):
        # open the models
        self._model = rt.InferenceSession(onnx_model_fname)
        self._input_names_onnx = self._model.get_inputs()[0].name
        return

    def predict_proba(self, X):
        return \
            self._model.run(None, {self._input_names_onnx: np.array(X).reshape(1, -1).astype(np.float32)})[
                1][0][
                1]


# TODO acc and gyro LGBM models should not be contained in this object, but thought as inputs of predict/transform function to separate the feature calcultion from the ONNX evaluation to be used in a pipeline
# TODO basically use a StackingRegressor here
class LGBM_ONNX_Inference(object):
    def __init__(self, model_acc_fname: str, model_gyro_fname: str):
        # open the models
        self.model_acc = LGBM_ONNX_Inference_base(onnx_model_fname=model_acc_fname)
        self.model_gyro = LGBM_ONNX_Inference_base(onnx_model_fname=model_gyro_fname)
        return

    def predict_proba(self, imudata):
        # TODO: use a sklearn column separator here
        imudata_acc = imudata.loc[:, ["acc_median_win80", "acc_valley_prominences_win80", "acc_kurtosis_win30",
                                      "acc_peak_prominences_win50", "acc_skewness_win5", "acc_peak_prominences_win80",
                                      "acc_dominant_frequency", "acc_minElement_win30"]].iloc[0]
        prob_acc = self.model_acc.predict_proba(imudata_acc)

        imudata_gyro = imudata.loc[:, ["gyro_skewness_win70", "gyro_skewness_win30", "gyro_maxElement_win60",
                                       "gyro_sma_win80", "gyro_variance_win20", "gyro_maxValue_win70",
                                       "gyro_valley_prominences_win80", "gyro_max_frequency"]].iloc[0]
        prob_gyro = self.model_gyro.predict_proba(imudata_gyro)
        return prob_acc, prob_gyro
