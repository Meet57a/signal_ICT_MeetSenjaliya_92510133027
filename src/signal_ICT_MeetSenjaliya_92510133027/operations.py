import numpy as np
import matplotlib.pyplot as plt

def time_shift(signal, k):
    """
    Perform time shifting operation on a signal.
    
    Time shifting delays (k > 0) or advances (k < 0) the signal by k units.
    For discrete signals: y[n] = x[n-k]
    
    Parameters:
    signal (array-like): Input signal
    k (int): Shift amount (positive for delay, negative for advance)
    
    Returns:
    numpy.ndarray: Time-shifted signal
    """
    signal = np.array(signal)
    n = np.arange(len(signal))
    shifted_n = n - k
    
    # Create an array for the shifted signal with zeros
    shifted_signal = np.zeros_like(signal)
    
    # Assign values to the shifted signal where indices are valid
    for i in range(len(signal)):
        if 0 <= shifted_n[i] < len(signal):
            shifted_signal[shifted_n[i]] = signal[i]
    
    # Plot the original and shifted signals
    plt.figure(figsize=(12, 6))
    plt.stem(n, signal, linefmt='b-', markerfmt='bo', basefmt=" ", label='Original Signal')
    plt.stem(n, shifted_signal, linefmt='r-', markerfmt='ro', basefmt=" ", label='Shifted Signal')
    plt.title(f'Time Shift Operation (k={k})')
    plt.xlabel('Sample Index (n)')
    plt.ylabel('Amplitude')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.axvline(x=0, color='k', linewidth=0.5)
    plt.show()
    
    return shifted_signal

def time_scale(signal, k):
    """
    Perform time scaling operation on a signal.
    
    Time scaling compresses (|a| > 1) or expands (0 < |a| < 1) the signal by a factor of a.
    For discrete signals: y[n] = x[n/a] (only for integer n/a)
    
    Parameters:
    signal (array-like): Input signal
    a (float): Scaling factor (a > 1 for compression, 0 < a < 1 for expansion)
    
    Returns:
    numpy.ndarray: Time-scaled signal
    """
    signal = np.array(signal)
    n = np.arange(len(signal))
    
    if k == 0:
        raise ValueError("Scaling factor 'k' cannot be zero.")
    
    scaled_n = np.round(n / k).astype(int)
    
    # Create an array for the scaled signal with zeros
    scaled_signal = np.zeros_like(signal)
    
    # Assign values to the scaled signal where indices are valid
    for i in range(len(signal)):
        if 0 <= scaled_n[i] < len(signal):
            scaled_signal[scaled_n[i]] = signal[i]
    
    # Plot the original and scaled signals
    plt.figure(figsize=(12, 6))
    plt.stem(n, signal, linefmt='b-', markerfmt='bo', basefmt=" ", label='Original Signal')
    plt.stem(n, scaled_signal, linefmt='g-', markerfmt='go', basefmt=" ", label='Scaled Signal')
    plt.title(f'Time Scale Operation (a={k})')
    plt.xlabel('Sample Index (n)')
    plt.ylabel('Amplitude')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.axvline(x=0, color='k', linewidth=0.5)
    plt.show()
    
    return scaled_signal

def signal_addition(signal1, signal2):
    """
    Perform signal addition operation on two signals.
    
    Signal addition combines two signals by adding their corresponding values.
    For discrete signals: y[n] = x1[n] + x2[n]
    
    Parameters:
    signal1 (array-like): First input signal
    signal2 (array-like): Second input signal
    
    Returns:
    numpy.ndarray: Resultant signal after addition
    """
    signal1 = np.array(signal1)
    signal2 = np.array(signal2)
    
    if len(signal1) != len(signal2):
        raise ValueError("Both signals must have the same length for addition.")
    
    added_signal = signal1 + signal2
    
    # Plot the original and added signals
    n = np.arange(len(signal1))
    plt.figure(figsize=(12, 6))
    plt.stem(n, signal1, linefmt='b-', markerfmt='bo', basefmt=" ", label='Signal 1')
    plt.stem(n, signal2, linefmt='r-', markerfmt='ro', basefmt=" ", label='Signal 2')
    plt.stem(n, added_signal, linefmt='g-', markerfmt='go', basefmt=" ", label='Added Signal')
    plt.title('Signal Addition Operation')
    plt.xlabel('Sample Index (n)')
    plt.ylabel('Amplitude')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.axvline(x=0, color='k', linewidth=0.5)
    plt.show()
    
    return added_signal

def signal_multiplication(signal1, signal2):
    """
    Perform signal multiplication operation on two signals.
    
    Signal multiplication combines two signals by multiplying their corresponding values.
    For discrete signals: y[n] = x1[n] * x2[n]
    
    Parameters:
    signal1 (array-like): First input signal
    signal2 (array-like): Second input signal
    
    Returns:
    numpy.ndarray: Resultant signal after multiplication
    """
    signal1 = np.array(signal1)
    signal2 = np.array(signal2)
    
    if len(signal1) != len(signal2):
        raise ValueError("Both signals must have the same length for multiplication.")
    
    multiplied_signal = signal1 * signal2
    
    # Plot the original and multiplied signals
    n = np.arange(len(signal1))
    plt.figure(figsize=(12, 6))
    plt.stem(n, signal1, linefmt='b-', markerfmt='bo', basefmt=" ", label='Signal 1')
    plt.stem(n, signal2, linefmt='r-', markerfmt='ro', basefmt=" ", label='Signal 2')
    plt.stem(n, multiplied_signal, linefmt='m-', markerfmt='mo', basefmt=" ", label='Multiplied Signal')
    plt.title('Signal Multiplication Operation')
    plt.xlabel('Sample Index (n)')
    plt.ylabel('Amplitude')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.axvline(x=0, color='k', linewidth=0.5)
    plt.show()
    
    return multiplied_signal