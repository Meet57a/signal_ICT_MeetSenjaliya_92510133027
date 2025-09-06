"""
Signal Processing Package for ICT Department
Marwadi University - Faculty of Engineering and Technology

This package provides fundamental signal generation and operations
for Signals and Systems concepts.

Modules:
- unitary_signals: Unit step, impulse, and ramp signals
- trigonometric_signals: Sine, cosine, and exponential signals  
- operations: Signal manipulation operations

Author: Meet Senjaliya
Enrollment No: 92510133027
Subject: Programming with Python (01CT1309)
"""

from .unitary_signals import unit_step, unit_impulse, ramp_signal
from .trigonometric_signals import sine_wave, cosine_wave, exponential_signal
from .operations import time_shift, time_scale, signal_addition, signal_multiplication

__version__ = "1.0.0"
__author__ = "Meet Senjaliya"
__email__ = "meet.senjaliya138082@marwadiuniversity.ac.in"

__all__ = [
    'unit_step', 'unit_impulse', 'ramp_signal',
    'sine_wave', 'cosine_wave', 'exponential_signal',
    'time_shift', 'time_scale', 'signal_addition', 'signal_multiplication'
]
