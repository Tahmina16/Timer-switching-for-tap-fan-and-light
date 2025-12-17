from machine import Pin
import time

# =============================
# PIN SETUP
# =============================
# 555 timer output
signal_555 = Pin(10, Pin.IN)

# Controlled devices
Tap = Pin(2, Pin.OUT)
Fan = Pin(3, Pin.OUT)
Light = Pin(4, Pin.OUT)

# =============================
# MAIN LOOP
# =============================
while True:
    if signal_555.value() == 1:
        # When 555 output is HIGH
        Tap.on()
        Fan.off()
        Light.off()
        print("555 HIGH -> Tap ON")

    else:
        # When 555 output is LOW
        Tap.off()
        Fan.on()
        Light.on()
        print("555 LOW -> Fan & Light ON")

    time.sleep(0.1)
