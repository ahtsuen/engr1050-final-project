# Component 01: potentiometer angle sensor
# Streams the pendulum angle to the Thonny shell.
# Wiring: left pin -> GND, right pin -> 3V3, center pin -> GP26 (an ADC pin).
from machine import ADC, Pin
import time

potentiometer = ADC(Pin(26))

# Calibration: the raw readings at 0 and 90 degrees (measure these for your rig)
theta0 = 34000
theta90 = 9200

while True:
    pot_value = potentiometer.read_u16()  # raw reading, 0-65535
    theta_value = 90.0*(pot_value-theta0)/(theta90-theta0)
    print("Potentiometer value:", pot_value, "Angle:", theta_value)
    time.sleep(0.1)
