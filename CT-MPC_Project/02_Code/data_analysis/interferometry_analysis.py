import numpy as np

def measure_phase_shift(signal, reference, f_start=10, f_end=100):
    """
    Measure phase shift between signal and reference.

    Parameters:
    signal (array): Measured signal.
    reference (array): Reference signal.
    f_start (int): Start index for frequency averaging (to avoid DC noise).
    f_end (int): End index for frequency averaging.

    Returns:
    float: Mean phase shift in radians.
    """
    if len(signal) != len(reference):
        raise ValueError("Signal and reference must have the same length.")

    # Cross-power spectrum
    cps = np.fft.fft(signal) * np.conj(np.fft.fft(reference))

    # Calculate phase difference
    phase_diff = np.angle(cps)

    # Average over specified frequency range
    mean_phase_shift = np.mean(phase_diff[f_start:f_end])

    return mean_phase_shift
