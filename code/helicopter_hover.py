# Final demo: make the helicopter hover at a target angle
# Proportional control: the fan's power is proportional to the angle error.
# Wiring: potentiometer center pin -> GP26 (outer pins to 3V3 and GND on the Pico,
#         NOT the battery rail); GP15 -> transistor base; motor and battery on the
#         breadboard rails, switched by the transistor. See demo.html for photos.
from machine import Pin, PWM, ADC
from time import sleep

pwm = PWM(Pin(15))
pwm.freq(10000)
adc = ADC(Pin(26))

setpoint = 45
invert_flag = True

if invert_flag:
    theta0 = 34000
    theta90 = 9200
else:
    theta0 = 9200
    theta90 = 34000

while True:
    pot_value = adc.read_u16()

    theta_value = 90.0*(pot_value-theta0)/(theta90-theta0)

    error = setpoint - theta_value
    control_signal = 65535 * (-1*error / 90)

    out_val = min(65535, int(control_signal))
    out_val = max(0, out_val)
    pwm.duty_u16(out_val)


    print(f"theta: {theta_value}, setpoint: {setpoint}, pot: {pot_value}")
    print(f"control {control_signal} Error: {error}, Duty: {out_val}")
    sleep(0.05)
