import numpy as np

import matplotlib.pyplot as plt
import pandas as pd


def plot_step(steps: np.ndarray,
              acc: np.ndarray,
              ax: plt.Axes = None,
              color_acc: str = "r",
              color_step: str = "b*") -> plt.Axes:
    delta_steps = np.diff(steps, prepend=np.nan)
    step_acc = np.where(delta_steps, acc, 0)

    print("Number of steps from acceleration = {:.1f}".format(np.nansum(delta_steps)))

    if ax is None:
        _, ax = plt.subplots(figsize=(12, 8))

    ax.plot(acc, color_acc, label="Acceleration")
    ax.plot(np.nonzero(step_acc)[0], step_acc[step_acc > 0], color_step, label="Steps instants")
    ax.set_xlabel("Samples")
    ax.set_ylabel("Acceleration norm [m/s]")
    ax.legend()
    return ax


def compare_steps(df: pd.DataFrame):
    non_filter_step = df.loc[:, "numberStepsNoFiltre"].diff().values
    filter_step = df.loc[:, "numberStepsFiltre"].diff().values

    # FIXME: what is it supposed to do?
    step_flag_Kotlin = np.zeros(len(filter_step))
    count = 0
    for j in range(1, len(filter_step)):
        step_flag_Kotlin[j] = non_filter_step[j]
        step_temp = np.nonzero(non_filter_step[:j - 1])[0]

        if non_filter_step[j] > 0:
            count += 1

            if count > 1:
                if abs(max(step_temp) - j) < 30:
                    step_flag_Kotlin[j] = 0
    step_acc_Kotlin = np.where(step_flag_Kotlin, df.iloc[:, 1], 0)

    # compute acceleration values at step points
    step_acc_non_filter = np.where(non_filter_step, df.iloc[:, 1], 0)
    step_acc_filter = np.where(filter_step, df.iloc[:, 1], 0)

    print("Number of steps from raw acceleration = {:.1f}".format(np.nansum(non_filter_step)))
    print("Number of steps from filtered acceleration = {:.1f}".format(np.nansum(filter_step)))
    print("Number of steps from Kotlin processing = {:.1f}".format(np.nansum(step_flag_Kotlin)))

    fig, axs = plt.subplots(2, 1, figsize=(12, 10))

    axs[0].plot(df.iloc[:, 0], "g", label='Raw acceleration')
    axs[0].plot(df.iloc[:, 1], "r", label='Filtered acceleration (butter)')
    axs[0].plot(np.nonzero(step_acc_non_filter)[0], step_acc_non_filter[step_acc_non_filter > 0],
                "b*",
                label='Steps instants')
    axs[0].set_title("Without decision")
    axs[0].set_xlabel("Samples")
    axs[0].set_ylabel("Acceleration norm [m/s]")
    axs[0].legend()

    axs[1].plot(df.iloc[:, 0], "g", label='Raw acceleration')
    axs[1].plot(df.iloc[:, 1], "r", label='Filtered acceleration (butter)')
    axs[1].plot(np.nonzero(step_acc_filter)[0], step_acc_non_filter[step_acc_filter > 0],
                "b*",
                label='Steps instants')
    axs[1].set_title("Without decision")
    axs[1].set_xlabel("Samples")
    axs[1].set_ylabel("Acceleration norm [m/s]")
    axs[1].legend()

    return fig, axs
