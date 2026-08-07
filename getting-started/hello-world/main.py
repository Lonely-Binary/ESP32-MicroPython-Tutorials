"""
Hello World - your first MicroPython script
--------------------------------------------
Proves three things at once: MicroPython is running, the board accepts your
code, and the onboard LED works.

Nothing to install - `neopixel` and `machine` ship with the firmware.

Run it from Thonny, or save it to the board as main.py so it runs at power-on.
"""

from machine import Pin
import neopixel
import time

# The only board-specific line in this script.
# Lonely Binary ESP32-S3 = 48. Other boards: see ../../boards/
RGB_LED_PIN = 48
NUM_LEDS = 1

# NeoPixel(pin, count) - one addressable LED on that pin.
np = neopixel.NeoPixel(Pin(RGB_LED_PIN), NUM_LEDS)

print("Hello from the ESP32-S3!")


def show(colour, name):
    np[0] = colour        # only changes memory...
    np.write()            # ...this is what actually reaches the LED
    print(name)
    time.sleep(0.5)


while True:
    # (red, green, blue), each 0-255. Deliberately dim - this LED is
    # uncomfortably bright at full power.
    show((40, 0, 0), "red")
    show((0, 40, 0), "green")
    show((0, 0, 40), "blue")
    print("...still running")
