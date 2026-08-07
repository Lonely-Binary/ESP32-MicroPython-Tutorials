"""
Updating Over WiFi - change the code without a cable
------------------------------------------------------
The Arduino track uploads a whole new firmware image over the network with
ArduinoOTA. MicroPython does not need to: your program is just .py files on
a filesystem, so "updating" means copying a file. That is simpler, and it is
why this lesson is short.

Two ways to do it:
  WebREPL  - a browser/desktop client, built into the firmware (this script)
  mpremote - a command line tool, better once you are used to it (README)

This script enables WebREPL and shows a heartbeat so you can tell it is
still running while you push files at it.

Does not apply to a bare ESP32-P4.
"""

from machine import Pin
import neopixel
import network
import webrepl
import time

WIFI_SSID = "YOUR_WIFI_NAME"
WIFI_PASSWORD = "YOUR_WIFI_PASSWORD"

RGB_LED_PIN = 48
np = neopixel.NeoPixel(Pin(RGB_LED_PIN), 1)

# Change this line, push the file over WiFi, and watch the colour change.
# That is the whole demonstration.
HEARTBEAT_COLOUR = (0, 40, 0)      # green


def led(colour):
    np[0] = colour
    np.write()


def connect():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        wlan.connect(WIFI_SSID, WIFI_PASSWORD)
        print("WiFi", end="")
        while not wlan.isconnected():
            led((0, 0, 120))
            time.sleep_ms(200)
            led((0, 0, 0))
            time.sleep_ms(200)
            print(".", end="")
    return wlan


wlan = connect()
ip = wlan.ifconfig()[0]
print("\nConnected. IP:", ip)

# Requires a one-time setup first - see the README:
#   import webrepl_setup
webrepl.start()
print("WebREPL running. Connect to ws://{}:8266".format(ip))

while True:
    led(HEARTBEAT_COLOUR)
    time.sleep_ms(400)
    led((0, 0, 0))
    time.sleep_ms(1600)
