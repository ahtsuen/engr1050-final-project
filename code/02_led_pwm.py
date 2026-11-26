# Component 02: LED brightness with pulse width modulation (PWM)
# Makes an LED "breathe" by switching it on and off 1000 times a second.
# Wiring: GP16 -> LED long leg, LED short leg -> GND (through the breadboard).
from machine import Pin, PWM
import time
import math

led_pwm = PWM(Pin(16))
led_pwm.freq(1000) # Set frequency to 1kHz to modulate brightness


# Smooth sine wave breathing effect
while True:

    for i in range(360):
        # Create sine wave from 0 to 1
        brightness = (math.sin(math.radians(i)) + 1) / 2
        # Convert to 16-bit PWM value
        duty = int(0.5*brightness * 65535)
        led_pwm.duty_u16(duty)
        time.sleep(0.02)  # 20ms for smooth effect
