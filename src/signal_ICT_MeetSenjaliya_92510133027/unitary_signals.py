import numpy as np
import matplotlib.pyplot as plt

def unit_step(n):
    """
    Generate a unit step signal.
    
    The unit step function u[n] is defined as:
    u[n] = 1 for n >= 0
    u[n] = 0 for n < 0
    
    Parameters:
    n (array-like): Array of sample indices
    
    Returns:
    numpy.ndarray: Unit step signal values
    """
    n = np.array(n)
    signal = np.where(n >= 0, 1, 0)
    
    plt.figure(figsize=(10, 6))
    plt.stem(n, signal, basefmt=" ")
    plt.title('Unit Step Signal u[n]')
    plt.xlabel('Sample Index (n)')
    plt.ylabel('Amplitude')
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.axvline(x=0, color='k', linewidth=0.5)
    plt.show()
    
    return signal

def unit_impulse(n):
    """
    Generate a unit impulse signal.
    
    The unit impulse function δ[n] is defined as:
    δ[n] = 1 for n = 0
    δ[n] = 0 for n ≠ 0
    
    Parameters:
    n (array-like): Array of sample indices
    
    Returns:
    numpy.ndarray: Unit impulse signal values
    """
    n = np.array(n)
    signal = np.where(n == 0,1,0)
    
    plt.figure(figsize=(10, 6))
    plt.stem(n, signal, basefmt=" ")
    plt.title('Unit Impulse Signal δ[n]')
    plt.xlabel('Sample Index (n)')
    plt.ylabel('Amplitude')
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.axvline(x=0, color='k', linewidth=0.5)
    plt.show()

    return signal

def ramp_signal(n):
    """
    Generate a ramp signal.

    The ramp function r[n] is defined as:
    r[n] = n for n >= 0
    r[n] = 0 for n < 0

    Parameters:
    n (array-like): Array of sample indices
    
    Returns:
    numpy.ndarray: Ramp signal values
    """
    
    n = np.array(n)
    signal = np.where(n >= 0,n,0)

    plt.figure(figsize=(10, 6))
    plt.stem(n, signal, basefmt=" ")
    plt.title('Unit Impulse Signal δ[n]')
    plt.xlabel('Sample Index (n)')
    plt.ylabel('Amplitude')
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.axvline(x=0, color='k', linewidth=0.5)
    plt.show()

    return signal