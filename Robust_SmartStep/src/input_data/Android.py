import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

from src.input_data.DataConnector import FileDataConnector


class AndroidInput(BaseEstimator, TransformerMixin):
    """
    sklearn styled Transformer.

    Columns selector, name changer and type modificator
    """

    names_mapping = {
        "Time [s]": "Time",
        "Accx_cali [m/s2]": "Accx",
        "Accy_cali [m/s2]": "Accy",
        "Accz_cali [m/s2]": "Accz",
        "Gyrx_cali [m/s2]": "Gyrx",
        "Gyry_cali [m/s2]": "Gyry",
        "Gyrz_cali [m/s2]": "Gyrz",
    }

    def fit(self, X: pd.DataFrame, y: pd.Series):
        return self

    def transform(self, X: pd.DataFrame):
        X = X.loc[:, self.names_mapping.keys()]
        return X.rename(self.names_mapping, axis=1, copy=False).astype(np.float64, copy=True)


class AndroidFileDataConnector(FileDataConnector):
    """
    Android file data connector.
    """

    @staticmethod
    def _read_data(fname: str):
        data = pd.read_csv(fname)
        # use of a "transformer" here to factorize code, in case such transformation is need in a sklearn pipeline
        transformer = AndroidInput()
        return transformer.transform(data)
