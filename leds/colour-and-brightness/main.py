"""
Colour and Brightness - RGB vs HSV
------------------------------------
Same onboard LED, but now with a proper way to think about colour.

MicroPython has no equivalent of FastLED's CHSV, so we write hsv_to_rgb()
ourselves. It is worth the twenty lines: a rainbow becomes a loop over one
variable instead of juggling three.
"""

from machine import Pin
import neopixel
import time

RGB_LED_PIN = 48    # Lonely Binary ESP32-S3. Others: see ../../boards/
NUM_LEDS = 1
BRIGHTNESS = 40     # 0-255 ceiling, applied by scale() below

np = neopixel.NeoPixel(Pin(RGB_LED_PIN), NUM_LEDS)


def scale(colour, brightness=BRIGHTNESS):
    """MicroPython has no global brightness like FastLED, so scale by hand."""
    return tuple(c * brightness // 255 for c in colour)


def hsv_to_rgb(h, s, v):
    """h, s, v each 0-255 -> (r, g, b) each 0-255.

    Integer maths only: no floats, which keeps it fast on a microcontroller.
    Hue is 0-255 rather than 0-360 so it fits in a byte, the same convention
    FastLED uses in the Arduino track.
    """
    if s == 0:
        return (v, v, v)
    region = h // 43            # six 43-wide segments around the colour wheel
    rem = (h - region * 43) * 6
    p = (v * (255 - s)) >> 8
    q = (v * (255 - ((s * rem) >> 8))) >> 8
    t = (v * (255 - ((s * (255 - rem)) >> 8))) >> 8
    return [(v, t, p), (q, v, p), (p, v, t),
            (p, q, v), (t, p, v), (v, p, q)][region % 6]


def show(colour, name, delay=0.6):
    np[0] = scale(colour)
    np.write()
    print(name)
    time.sleep(delay)


while True:
    # 1. Straight RGB tuples - fine when the colour never changes.
    show((255, 0, 0), "red")
    show((0, 255, 0), "green")
    show((0, 0, 255), "blue")
    show((255, 140, 0), "orange (255,140,0)")

    # 2. HSV: walking hue alone covers the whole colour wheel.
    print("HSV sweep...")
    for hue in range(256):
        np[0] = scale(hsv_to_rgb(hue, 255, 255))
        np.write()
        time.sleep_ms(12)

    # 3. Fading is the value channel, with hue held still.
    print("fade out...")
    for v in range(255, -1, -3):
        np[0] = scale(hsv_to_rgb(160, 255, v))   # 160 is roughly blue
        np.write()
        time.sleep_ms(8)
    time.sleep(0.4)
