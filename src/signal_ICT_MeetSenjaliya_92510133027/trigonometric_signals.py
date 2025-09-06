import numpy as np
import matplotlib.pyplot as plt

def sine_wave(A, f, phi, t):
    """
    Generate a sine wave signal.
    
    The sine wave is defined as:
    x(t) = A * sin(2πft + φ)
    
    Parameters:
    A (float): Amplitude of the sine wave
    f (float): Frequency in Hz
    phi (float): Phase shift in radians
    t (array-like): Time vector
    
    Returns:
    numpy.ndarray: Sine wave signal values
    """
    t = np.array(t)
    signal = A * np.sin(2 * np.pi * f * t + phi)
    
    # Plot the signal
    plt.figure(figsize=(12, 6))
    plt.plot(t, signal, 'b-', linewidth=2)
    plt.title(f'Sine Wave: A={A}, f={f}Hz, φ={phi:.2f}rad')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude') 
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.show()
    
    return signal

def cosine_wave(A, f, phi, t):
    """
    Generate a cosine wave signal.
    
    The cosine wave is defined as:
    x(t) = A * cos(2πft + φ)
    
    Parameters:
    A (float): Amplitude of the cosine wave
    f (float): Frequency in Hz
    phi (float): Phase shift in radians
    t (array-like): Time vector
    
    Returns:
    numpy.ndarray: Cosine wave signal values
    """
    t = np.array(t)
    signal = A * np.cos(2 * np.pi * f * t + phi)
    
    # Plot the signal
    plt.figure(figsize=(12, 6))
    plt.plot(t, signal, 'r-', linewidth=2)
    plt.title(f'Cosine Wave: A={A}, f={f}Hz, φ={phi:.2f}rad')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.show()
    
    return signal

def exponential_signal(A, a, t):
    """
    Generate an exponential signal.
    
    The exponential signal is defined as:
    x(t) = A * e^(at)
    
    Parameters:
    A (float): Amplitude scaling factor
    a (float): Exponential decay/growth parameter
    t (array-like): Time vector
    
    Returns:
    numpy.ndarray: Exponential signal values
    """
    t = np.array(t)
    signal = A * np.exp(a * t)
    
    # Plot the signal
    plt.figure(figsize=(12, 6))
    plt.plot(t, signal, 'g-', linewidth=2)
    plt.title(f'Exponential Signal: A={A}, a={a}')
    plt.xlabel('Time (s)')
    plt.ylabel('Amplitude')
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    
    # Handle different cases for better visualization
    if a > 0:
        plt.title(f'Exponential Growth Signal: A={A}, a={a}')
    elif a < 0:
        plt.title(f'Exponential Decay Signal: A={A}, a={a}')
    else:
        plt.title(f'Constant Signal: A={A}')
    
    plt.show()
    
    return signal