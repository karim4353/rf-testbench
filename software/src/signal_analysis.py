import numpy as np

def fft_magnitude(signal, fs_hz):
    signal = np.asarray(signal, dtype=float)
    n = len(signal)
    spec = np.fft.rfft(signal * np.hanning(n))
    mag = np.abs(spec) / n
    freqs = np.fft.rfftfreq(n, d=1.0/fs_hz)
    return freqs, mag
