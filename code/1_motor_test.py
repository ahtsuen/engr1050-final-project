# STEP 1: motor test. Each wheel spins forward, then backward, then stops.
from machine import Pin, PWM
from time import sleep

AIN1 = PWM(Pin(10)); AIN2 = PWM(Pin(11))   # left motor
BIN1 = PWM(Pin(12)); BIN2 = PWM(Pin(13))   # right motor
for p in (AIN1, AIN2, BIN1, BIN2):
    p.freq(1000)

def drive(in1, in2, speed):        # speed from -1.0 (back) to 1.0 (forward)
    duty = int(abs(speed) * 65535)
    if speed >= 0:
        in1.duty_u16(duty); in2.duty_u16(0)
    else:
        in1.duty_u16(0); in2.duty_u16(duty)

print("left forward");  drive(AIN1, AIN2, 0.6);  sleep(2); drive(AIN1, AIN2, 0)
print("left backward"); drive(AIN1, AIN2, -0.6); sleep(2); drive(AIN1, AIN2, 0)
print("right forward"); drive(BIN1, BIN2, 0.6);  sleep(2); drive(BIN1, BIN2, 0)
print("right backward");drive(BIN1, BIN2, -0.6); sleep(2); drive(BIN1, BIN2, 0)
print("done")
