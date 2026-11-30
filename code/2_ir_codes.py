# STEP 2: press remote buttons and read the code numbers printed in the Shell.
from machine import Pin
from time import ticks_us, ticks_diff, sleep_ms
from array import array

IR_PIN = 15
edges = array('I', [0] * 40)
count = 0

def on_fall(pin):
    global count
    if count < 40:
        edges[count] = ticks_us()
        count += 1

ir = Pin(IR_PIN, Pin.IN, Pin.PULL_UP)
ir.irq(trigger=Pin.IRQ_FALLING, handler=on_fall)

def decode():
    """Return button code (0-255), 'repeat', or None."""
    n = count
    if n == 2 and 10000 < ticks_diff(edges[1], edges[0]) < 12500:
        return 'repeat'
    if n < 34:
        return None
    if not 12500 < ticks_diff(edges[1], edges[0]) < 14500:
        return None
    value = 0
    for k in range(32):
        gap = ticks_diff(edges[k + 2], edges[k + 1])
        if gap > 1700:
            value |= 1 << k
    cmd = (value >> 16) & 0xFF
    inv = (value >> 24) & 0xFF
    if cmd ^ inv != 0xFF:
        return None
    return cmd

print("Press remote buttons. Write down the number for each one.")
while True:
    if count > 0 and ticks_diff(ticks_us(), edges[count - 1]) > 30000:
        code = decode()
        if code is not None and code != 'repeat':
            print("button code:", code)
        count = 0
    sleep_ms(5)
