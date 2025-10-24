import numpy as np
from sklearn.base import BaseEstimator


class DecisionProcess(BaseEstimator):
    def __init__(self, prob_threshold: float = 0.5, init_step_dt: float = 0.4, sample_freq: float = 100.):
        # store constants
        self._prob_threshold = prob_threshold

        # initialize constants
        self._last_itime = 0
        self.steps_skipped = 0
        self._init = False
        self._n_time_steps = np.int8(init_step_dt * sample_freq)
        return

    def predict(self, X):
        detection = (X > self._prob_threshold)

        # new step registering logic: check that two consecutive steps are greater than self._n_time_steps
        # check that current dt step is greater than mean of n_steps_look_backard to register a new step
        model_id = 0
        if self._last_itime > self._n_time_steps:
            if np.all(detection):
                model_id = 3  # both detection
                self._last_itime = 0
            elif detection[0]:
                model_id = 1  # detected by acc model
                self._last_itime = 0
            elif detection[1]:
                model_id = 2  # detected by gyro model
                self._last_itime = 0
        else:
            if np.any(detection):
                self.steps_skipped += 1
        self._last_itime += 1
        return np.int8(model_id)


class IsStep(BaseEstimator):
    def predict(self, X):
        return (X > 0).astype(np.int8)
