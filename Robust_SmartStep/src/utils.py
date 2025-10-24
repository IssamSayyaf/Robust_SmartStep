import asyncio
from typing import Union

import numpy as np
from scipy import signal

A = np.asarray([1, -8.99594505535417, 36.4633075498862, -87.6908102873418, 138.559912556039, -150.302116273606,
                113.348650426591, -58.6790854259776, 19.9562604962225, -4.02604302102184, 0.365869040210561])

B = np.asarray(
    [5.51456216845228e-12, 5.51456216845228e-11, 2.48155297580353e-10, 6.61747460214274e-10, 1.15805805537498e-09,
     1.38966966644997e-09, 1.15805805537498e-09, 6.61747460214274e-10, 2.48155297580353e-10, 5.51456216845228e-11,
     5.51456216845228e-12])


def filter_signal(x: np.ndarray) -> np.ndarray:
    if len(x) == 0:
        return np.array([], dtype=x.dtype)
    res = np.empty(x.shape, dtype=x.dtype)
    for icol in range(x.shape[1]):
        res[:, icol] = signal.filtfilt(B, A, x[:, icol])
    return res


def calc_sma(data):
    return sum(list(map(abs, data)))


def calc_index_min(data):
    data = list(data)
    return data.index(max(list(data)))


def calc_index_max(data):
    data = list(data)
    return data.index(min(list(data)))


def find_middle(input_list):
    middle = float(len(input_list)) / 2
    return np.where(middle % 2 != 0, int(middle - .5), int(middle))


def dominant_frequency(signal_x, sampling_rate=100, Ns=10, nfft=1024, nfft2=512, fmin=0.5, fmax=4,
                       cutoff=12.0):  # 100

    signal_x = signal_x - np.mean(signal_x)
    dim = signal_x.shape

    # valerie from matlab

    freq = (np.fft.fftfreq(nfft) * sampling_rate)[0:nfft2]

    # valerie from matlab

    lowind = np.where(freq > fmin)[0][0]
    upind = np.max(np.where(freq < fmax))

    # fourier transform
    # valerie add hamming
    # nfft is used for padding
    haming = np.hamming(dim[0])
    sp_hat = np.fft.fft(signal_x * haming, nfft)
    furval = sp_hat[0:nfft2] * np.conjugate(sp_hat[0:nfft2])
    furval = furval / sum(furval)

    # from the internet
    # cutoff is 12
    idx_cutoff = np.argwhere(freq <= cutoff)
    # all freq less than cutoff
    freq = freq[idx_cutoff]
    # keep values less than cutoff
    sp = furval[idx_cutoff]
    # normalise
    sp_norm = sp / sum(sp)
    furval = furval / sum(furval)

    # from valerie matlab

    domfreq = np.zeros((1, 3))
    fourcoef = np.zeros((1, 3), dtype=complex)

    ind = lowind + np.argmax(np.abs(furval[lowind:upind]))
    fourcoef[0, 0] = (furval[ind])
    idx = np.where(furval == fourcoef[0, 0])[0][0]
    domfreq[0, 0] = freq[idx]  # it is equal to the maximum frequency ==Max_freq

    furval[np.maximum(1, ind - Ns):(ind + Ns)] = 0
    ind = lowind + np.argmax(np.abs(furval[lowind:upind]))
    fourcoef[0, 1] = (furval[lowind + np.argmax(np.abs(furval[lowind:upind]))])
    idx = np.where(furval == fourcoef[0, 1])[0][0]
    domfreq[0, 1] = freq[idx]  # second dominant freq

    furval[np.maximum(1, ind - Ns):(ind + Ns)] = 0
    fourcoef[0, 2] = (furval[lowind + np.argmax(np.abs(furval[lowind:upind]))])
    ind = lowind + np.argmax(np.abs(furval[lowind:upind]))
    idx = np.where(furval == fourcoef[0, 2])[0][0]
    domfreq[0, 2] = freq[idx]  # Third dominant freq

    return sp_norm.max().real, domfreq


def shift(xs, n):
    e = np.empty_like(xs)
    if n >= 0:
        e[:n] = np.nan
        e[n:] = xs[:-n]
    else:
        e[n:] = np.nan
        e[:n] = xs[-n:]
    return e


def background(f):
    def wrapped(*args, **kwargs):
        return asyncio.get_event_loop().run_in_executor(None, f, *args)

    return wrapped
