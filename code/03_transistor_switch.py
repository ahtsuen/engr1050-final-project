# Component 03: transistor switch
# Blinks an LED whose power comes from the breadboard's power rail, not the GP pin.
# The GP pin only drives the transistor's base, which opens and closes the circuit.
# Wiring: GP16 -> base, collector -> + rail (3V3), emitter -> LED long leg,
#         LED short leg -> - rail (GND).
from machine import Pin
import time

# Set up the LED on GP16 as an output
led = Pin(16, Pin.OUT)

# Blink the LED continuously
while True:
    led.on()          # Turn LED on
    time.sleep(0.5)   # Wait 0.5 seconds
    led.off()         # Turn LED off
    time.sleep(0.5)   # Wait 0.5 seconds
