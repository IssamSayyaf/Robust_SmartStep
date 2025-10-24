import numpy as np
import pandas as pd
from mat4py import loadmat
from sklearn.base import BaseEstimator, TransformerMixin

from src.input_data.DataConnector import FileDataConnector


class ULISSInput(BaseEstimator, TransformerMixin):
    """
    sklearn styled Transformer.

    Signal downsampling 200Hz -> 100Hz
    """

    def fit(self, X: pd.DataFrame, y: pd.Series):
        return self

    def transform(self, X: pd.DataFrame):
        # ===============  This part is using for dowsampling ( 200 Hz --> 100Hz ) Keep in your mind
        X['line_del'] = range(len(X))
        X['line_del'] = np.where(X['line_del'] % 2 == 0, 1, 0)
        data = X[X.line_del == 1]
        del data['line_del']
        data = data.reset_index(drop=True)
        return data


class ULISSFileDataConnector(FileDataConnector):
    """
    ULISS file data connector.
    """

    @staticmethod
    def _read_data(fname):
        data = loadmat(fname)
        imu_data = data['IMU']
        data = pd.DataFrame({
            "Time": imu_data['time'],
            "Accx": imu_data['Acc'][0],
            "Accy": imu_data['Acc'][1],
            "Accz": imu_data['Acc'][2],
            "Gyrx": imu_data['Gyro'][0],
            "Gyry": imu_data['Gyro'][1],
            "Gyrz": imu_data['Gyro'][2],
        })

        transformer = ULISSInput()
        return transformer.transform(data)
