"""
WiFi Station Mode - joining a network
--------------------------------------
Connects to your WiFi and reports progress on the onboard LED:
  blue pulse = trying     green = connected     red = failed

"Station mode" means the board joins an existing network as a client, the
same way a phone does. The opposite, access-point mode, is where the board
*is* the network - that's the provisioning-portal lesson.

Does not apply to a bare ESP32-P4, which has no radio of its own.
"""

from machine import Pin
import neopixel
import network
import time

# ---------------------------------------------------------------------------
# EDIT THESE - and never commit real credentials to a public repository.
# ---------------------------------------------------------------------------
WIFI_SSID = "YOUR_WIFI_NAME"
WIFI_PASSWORD = "YOUR_WIFI_PASSWORD"

RGB_LED_PIN = 48
np = neopixel.NeoPixel(Pin(RGB_LED_PIN), 1)


def led(colour):
    np[0] = colour
    np.write()


def connect(timeout_s=20):
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)                       # power up the radio

    if wlan.isconnected():                  # MicroPython remembers the last
        return wlan                         # network across a soft reset

    wlan.connect(WIFI_SSID, WIFI_PASSWORD)  # returns immediately
    print("Connecting to '{}'".format(WIFI_SSID), end="")

    deadline = time.ticks_add(time.ticks_ms(), timeout_s * 1000)
    blue = False
    while not wlan.isconnected():
        if time.ticks_diff(deadline, time.ticks_ms()) <= 0:
            return None                     # give up rather than hang forever
        blue = not blue
        led((0, 0, 120) if blue else (0, 0, 0))
        print(".", end="")
        time.sleep_ms(250)
    return wlan


wlan = connect()

if wlan:
    led((0, 60, 0))
    ip, netmask, gateway, dns = wlan.ifconfig()
    print("\nConnected.")
    print("  IP address:", ip)
    print("  Gateway:   ", gateway)
    print("  Signal:    ", wlan.status("rssi"), "dBm")
else:
    led((60, 0, 0))
    print("\nCouldn't connect. Check the name and password, and remember")
    print("the ESP32 cannot see 5GHz networks - use your 2.4GHz SSID.")

# Watch the link and keep the LED honest about it.
was_connected = bool(wlan)
while True:
    now = network.WLAN(network.STA_IF).isconnected()
    if now != was_connected:
        was_connected = now
        led((0, 60, 0) if now else (60, 30, 0))   # amber = dropped
        print("reconnected" if now else "connection lost, retrying...")
    time.sleep_ms(500)
