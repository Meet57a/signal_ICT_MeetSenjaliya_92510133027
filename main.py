#Import the above modules from the package
import signal_ICT_MeetSenjaliya_92510133027 as signals
import numpy as np

# Task 1 : 1.Generate and plot a unit step signal and a unit impulse signal of length 20.
signals.unit_step(range(-5,10,2))
signals.unit_impulse(range(-5,10,2))

# Task 2 : 2.Generate a sine wave of amplitude 2, frequency 5 Hz, phase 0, over t = 0 to 1 sec.
signals.sine_wave(A=1, f=5, phi=0, t=np.linspace(0, 1, 500))

# Task 3 : 3.Perform time shifting on the sine wave by +5 units and plot both original and shifted signals.
signal = signals.sine_wave(2, 5, 0, np.linspace(0, 1, 100))
signals.time_shift(signal, 5)

# Task 4 : 4.Perform addition of the unit step and ramp signal and plot the result.
ramp = signals.ramp_signal(np.arange(20))
step = signals.unit_step(np.arange(20))
signals.signal_addition(step, ramp)

# Task 5 : Multiply a sine and cosine wave of same frequency and plot the result
sine = signals.sine_wave(1, 5, 0, np.linspace(0, 1, 100))
cosine = signals.cosine_wave(1, 5, 0, np.linspace(0, 1, 100))
signals.signal_multiplication(sine, cosine)
