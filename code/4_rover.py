# STEP 4: the full rover with lights. Hold a button to drive, let go to stop.
# Lights: green = driving forward, yellow blinks = turning, red = stopped or reversing,
# red blinks = something is in the way.
# Fill in the button codes you found in step 2 (the numbers below are placeholders).
from machine import Pin, PWM, time_pulse_us
from time import ticks_us, ticks_ms, ticks_diff, sleep_ms, sleep_us
from array import array

# ----- EDIT THESE: codes printed by 2_ir_codes.py -----
BTN_FORWARD = 0
BTN_BACK    = 1
BTN_LEFT    = 2
BTN_RIGHT   = 3
BTN_FASTER  = 4
BTN_SLOWER  = 5
# -------------------------------------------------------

STOP_DISTANCE_CM = 15      # forward is blocked closer than this
HOLD_TIMEOUT_MS = 300      # stop this long after the last signal
speed = 0.6                # 0.3 to 1.0

AIN1 = PWM(Pin(10)); AIN2 = PWM(Pin(11))   # left motor
BIN1 = PWM(Pin(12)); BIN2 = PWM(Pin(13))   # right motor
for p in (AIN1, AIN2, BIN1, BIN2):
    p.freq(1000)

def drive(in1, in2, s):
    duty = int(abs(s) * 65535)
    if s >= 0:
        in1.duty_u16(duty); in2.duty_u16(0)
    else:
        in1.duty_u16(0); in2.duty_u16(duty)

def move(left, right):
    drive(AIN1, AIN2, left)
    drive(BIN1, BIN2, right)

yellow_left  = Pin(2, Pin.OUT)
yellow_right = Pin(3, Pin.OUT)
red          = Pin(4, Pin.OUT)
green        = Pin(5, Pin.OUT)

def lights(command, blocked):
    blink = (ticks_ms() // 250) % 2          # flips every quarter second
    green.value(1 if command == BTN_FORWARD and not blocked else 0)
    yellow_left.value(blink if command == BTN_LEFT else 0)
    yellow_right.value(blink if command == BTN_RIGHT else 0)
    if command == BTN_FORWARD and blocked:
        red.value(blink)
    elif command == BTN_FORWARD or command in (BTN_LEFT, BTN_RIGHT):
        red.value(0)
    else:
        red.value(1)                          # stopped or reversing

trig = Pin(18, Pin.OUT); echo = Pin(19, Pin.IN)

def distance_cm():
    trig.low(); sleep_us(5)
    trig.high(); sleep_us(10); trig.low()
    t = time_pulse_us(echo, 1, 30000)
    if t < 0:
        return 999
    return t * 0.0343 / 2

edges = array('I', [0] * 40)
count = 0

def on_fall(pin):
    global count
    if count < 40:
        edges[count] = ticks_us()
        count += 1

ir = Pin(15, Pin.IN, Pin.PULL_UP)
ir.irq(trigger=Pin.IRQ_FALLING, handler=on_fall)

def decode():
    n = count
    if n == 2 and 10000 < ticks_diff(edges[1], edges[0]) < 12500:
        return 'repeat'
    if n < 34:
        return None
    if not 12500 < ticks_diff(edges[1], edges[0]) < 14500:
        return None
    value = 0
    for k in range(32):
        if ticks_diff(edges[k + 2], edges[k + 1]) > 1700:
            value |= 1 << k
    cmd = (value >> 16) & 0xFF
    if cmd ^ ((value >> 24) & 0xFF) != 0xFF:
        return None
    return cmd

command = None             # current driving button
last_signal = ticks_ms()
last_dist_check = 0
blocked = False

print("Rover ready")
while True:
    # 1. read the remote
    if count > 0 and ticks_diff(ticks_us(), edges[count - 1]) > 30000:
        code = decode()
        count = 0
        now = ticks_ms()
        if code == 'repeat':
            last_signal = now
        elif code is not None:
            last_signal = now
            if code == BTN_FASTER:
                speed = min(1.0, speed + 0.1); print("speed", round(speed, 1))
            elif code == BTN_SLOWER:
                speed = max(0.3, speed - 0.1); print("speed", round(speed, 1))
            else:
                command = code

    # 2. stop if the button was released
    if ticks_diff(ticks_ms(), last_signal) > HOLD_TIMEOUT_MS:
        command = None

    # 3. check distance 10 times a second
    if ticks_diff(ticks_ms(), last_dist_check) > 100:
        last_dist_check = ticks_ms()
        blocked = distance_cm() < STOP_DISTANCE_CM

    # 4. drive
    if command == BTN_FORWARD and not blocked:
        move(speed, speed)
    elif command == BTN_BACK:
        move(-speed, -speed)
    elif command == BTN_LEFT:
        move(-speed, speed)
    elif command == BTN_RIGHT:
        move(speed, -speed)
    else:
        move(0, 0)
    lights(command, blocked)
    sleep_ms(5)
