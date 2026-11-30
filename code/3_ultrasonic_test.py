# STEP 3: distance sensor test. Move your hand toward the sensor.
from machine import Pin, time_pulse_us
from time import sleep_ms, sleep_us

trig = Pin(18, Pin.OUT); echo = Pin(19, Pin.IN)

def distance_cm():
    trig.low(); sleep_us(5)
    trig.high(); sleep_us(10); trig.low()
    t = time_pulse_us(echo, 1, 30000)      # echo high time in microseconds
    if t < 0:
        return None                        # no echo (too far or nothing there)
    return t * 0.0343 / 2

while True:
    d = distance_cm()
    print("no echo" if d is None else "%.1f cm" % d)
    sleep_ms(200)
