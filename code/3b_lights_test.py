# STEP 3b: light test. Each LED turns on in turn, then they all blink together.
from machine import Pin
from time import sleep

yellow_left  = Pin(2, Pin.OUT)
yellow_right = Pin(3, Pin.OUT)
red          = Pin(4, Pin.OUT)
green        = Pin(5, Pin.OUT)
leds = [("yellow left", yellow_left), ("yellow right", yellow_right),
        ("red", red), ("green", green)]

for name, led in leds:
    print(name)
    led.on(); sleep(1); led.off()

print("all blink")
for i in range(5):
    for name, led in leds: led.on()
    sleep(0.3)
    for name, led in leds: led.off()
    sleep(0.3)
print("done")
