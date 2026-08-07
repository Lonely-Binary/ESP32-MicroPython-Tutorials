"""
Saving Settings - remembering things across a power cycle
-----------------------------------------------------------
Variables die when the board reboots. MicroPython gives you a real
filesystem in flash, so the simplest durable storage is just... a file.

Counts boots, and remembers a colour you can change from the shell.

Works on every ESP32 - no network needed.
"""

from machine import Pin
import neopixel
import json
import time

RGB_LED_PIN = 48    # Lonely Binary ESP32-S3. Others: see ../../boards/
SETTINGS_FILE = "settings.json"
DEFAULTS = {"boots": 0, "hue": 0}

np = neopixel.NeoPixel(Pin(RGB_LED_PIN), 1)


def load():
    """Read settings, falling back to defaults on a fresh board."""
    try:
        with open(SETTINGS_FILE) as f:
            data = json.load(f)
    except (OSError, ValueError):
        # OSError  = file doesn't exist yet (brand new board)
        # ValueError = file is corrupt, e.g. power lost mid-write
        return dict(DEFAULTS)
    # Merge over defaults so a key added in a later version still works.
    merged = dict(DEFAULTS)
    merged.update(data)
    return merged


def save(settings):
    with open(SETTINGS_FILE, "w") as f:
        json.dump(settings, f)


def hsv_to_rgb(h, s, v):
    if s == 0:
        return (v, v, v)
    region = h // 43
    rem = (h - region * 43) * 6
    p = (v * (255 - s)) >> 8
    q = (v * (255 - ((s * rem) >> 8))) >> 8
    t = (v * (255 - ((s * (255 - rem)) >> 8))) >> 8
    return [(v, t, p), (q, v, p), (p, v, t),
            (p, q, v), (t, p, v), (v, p, q)][region % 6]


def show(hue):
    r, g, b = hsv_to_rgb(hue, 255, 255)
    np[0] = (r * 40 // 255, g * 40 // 255, b * 40 // 255)
    np.write()


settings = load()
settings["boots"] += 1
save(settings)

print("This board has booted {} time(s).".format(settings["boots"]))
print("Saved hue: {}".format(settings["hue"]))
show(settings["hue"])

print()
print("In the shell, try:")
print("  set_hue(90)   - save a new colour (0-255)")
print("  forget()      - erase everything")


def set_hue(value):
    value = max(0, min(255, int(value)))
    settings["hue"] = value
    save(settings)
    show(value)
    print("Saved hue {}. Unplug the board and plug it back in - it remembers.".format(value))


def forget():
    import os
    try:
        os.remove(SETTINGS_FILE)
        print("Erased. Reboot to see the counter start again.")
    except OSError:
        print("Nothing saved yet.")
