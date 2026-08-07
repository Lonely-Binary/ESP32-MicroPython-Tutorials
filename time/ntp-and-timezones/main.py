"""
NTP and Timezones - what time is it, really?
----------------------------------------------
The ESP32 has no battery-backed clock: at power-on it thinks it is 2000.
This fetches the real time over the internet.

THE BIG DIFFERENCE FROM THE ARDUINO TRACK: MicroPython has no timezone
database. ntptime gives you UTC and nothing else, so the offset - and any
daylight saving - is yours to apply. This script shows both the simple
fixed-offset version and a real DST rule you can adapt.

Does not apply to a bare ESP32-P4, which has no radio of its own.
"""

import network
import ntptime
import time

# ---------------------------------------------------------------------------
# EDIT THESE
# ---------------------------------------------------------------------------
WIFI_SSID = "YOUR_WIFI_NAME"
WIFI_PASSWORD = "YOUR_WIFI_PASSWORD"

# Standard-time offset from UTC, in hours. Australia/Sydney = 10.
# US Eastern = -5, UK = 0, Central Europe = 1, India = 5.5, China = 8.
UTC_OFFSET_HOURS = 10

# Set False if your region has no daylight saving (China, India, Queensland...)
USE_DST = True

# Inside mainland China use "ntp.aliyun.com" - the global pool is unreliable there.
ntptime.host = "pool.ntp.org"


def connect_wifi():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        wlan.connect(WIFI_SSID, WIFI_PASSWORD)
        print("WiFi", end="")
        while not wlan.isconnected():
            print(".", end="")
            time.sleep_ms(250)
    print(" connected")


def sydney_dst(t):
    """True if Australian Eastern daylight saving is in effect.

    Runs from the first Sunday in October to the first Sunday in April.
    Replace this with your own region's rule - this is the part MicroPython
    cannot do for you.
    """
    year, month, mday, hour, _, _, weekday, _ = t
    if month in (11, 12, 1, 2, 3):
        return True
    if month in (5, 6, 7, 8, 9):
        return False
    # October: on after the first Sunday. April: off after the first Sunday.
    first_sunday = 1 + ((6 - time.localtime(time.mktime(
        (year, month, 1, 0, 0, 0, 0, 0)))[6]) % 7)
    return mday >= first_sunday if month == 10 else mday < first_sunday


def local_time():
    """UTC from the RTC, shifted into local time."""
    utc = time.localtime()                       # the RTC holds UTC
    offset = UTC_OFFSET_HOURS * 3600
    if USE_DST and sydney_dst(utc):
        offset += 3600
    return time.localtime(time.mktime(utc) + offset), (USE_DST and sydney_dst(utc))


connect_wifi()

print("NTP syncing...", end="")
for attempt in range(5):
    try:
        ntptime.settime()                        # sets the RTC to UTC
        print(" done")
        break
    except Exception as e:
        print(".", end="")
        time.sleep(2)
else:
    print("\nNTP failed - some networks block UDP port 123.")

while True:
    t, dst = local_time()
    print("{:04d}-{:02d}-{:02d} {:02d}:{:02d}:{:02d}  ({})".format(
        t[0], t[1], t[2], t[3], t[4], t[5],
        "daylight saving" if dst else "standard time"))
    time.sleep(1)
