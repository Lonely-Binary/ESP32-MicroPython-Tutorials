"""
Provisioning Portal - let the user enter their own WiFi
--------------------------------------------------------
Hardcoded credentials are fine on your bench and useless in a product: you
cannot ship one image to everyone with your own WiFi password baked in.

When no network is saved, the board becomes an access point called
"ESP32-Setup-XXXX". Connect a phone, open http://192.168.4.1, pick your
network, and it saves the details and reboots into normal operation.

There is no WiFiManager for MicroPython, so this is the whole thing written
out - about 100 lines. Worth reading once, because it demystifies what the
Arduino library is doing for you.

Does not apply to a bare ESP32-P4.
"""

from machine import Pin, reset
import neopixel
import network
import socket
import json
import time

RGB_LED_PIN = 48
SETTINGS_FILE = "wifi.json"

np = neopixel.NeoPixel(Pin(RGB_LED_PIN), 1)


def led(colour):
    np[0] = colour
    np.write()


# ---------------------------------------------------------------------------
# Saved credentials
# ---------------------------------------------------------------------------
def load_wifi():
    try:
        with open(SETTINGS_FILE) as f:
            d = json.load(f)
        return d.get("ssid"), d.get("password")
    except (OSError, ValueError):
        return None, None


def save_wifi(ssid, password):
    with open(SETTINGS_FILE, "w") as f:
        json.dump({"ssid": ssid, "password": password}, f)


def forget_wifi():
    import os
    try:
        os.remove(SETTINGS_FILE)
    except OSError:
        pass


# ---------------------------------------------------------------------------
# Normal operation: join the saved network
# ---------------------------------------------------------------------------
def try_connect(ssid, password, timeout_s=15):
    sta = network.WLAN(network.STA_IF)
    sta.active(True)
    sta.connect(ssid, password)
    deadline = time.ticks_add(time.ticks_ms(), timeout_s * 1000)
    while not sta.isconnected():
        if time.ticks_diff(deadline, time.ticks_ms()) <= 0:
            sta.disconnect()          # leave the driver in a clean state,
            return None               # or the next scan misbehaves
        led((0, 0, 120))
        time.sleep_ms(200)
        led((0, 0, 0))
        time.sleep_ms(200)
    return sta


# ---------------------------------------------------------------------------
# Setup mode: be an access point and serve a form
# ---------------------------------------------------------------------------
def url_decode(s):
    """Turn 'My+Net%21' back into 'My Net!'. Browsers encode form data."""
    s = s.replace("+", " ")
    out, i = "", 0
    while i < len(s):
        if s[i] == "%" and i + 2 < len(s):
            try:
                out += chr(int(s[i + 1:i + 3], 16))
                i += 3
                continue
            except ValueError:
                pass
        out += s[i]
        i += 1
    return out


def scan():
    sta = network.WLAN(network.STA_IF)
    sta.active(True)
    seen = []
    for net in sta.scan():
        name = net[0].decode()
        if name and name not in seen:
            seen.append(name)
    return seen


def page(networks):
    options = "".join("<option>{}</option>".format(n) for n in networks)
    return """HTTP/1.0 200 OK
Content-Type: text/html

<!DOCTYPE html><html><head><meta name=viewport content="width=device-width,initial-scale=1">
<title>WiFi Setup</title><style>
body{{font-family:sans-serif;background:#111;color:#eee;padding:24px;max-width:420px;margin:auto}}
h1{{font-size:20px}} label{{display:block;margin:14px 0 4px}}
select,input{{width:100%;padding:10px;font-size:16px;border-radius:6px;border:1px solid #444}}
button{{width:100%;margin-top:18px;padding:12px;font-size:16px;border:0;border-radius:6px;
background:#4da3ff;color:#08111d;font-weight:700}}
</style></head><body>
<h1>WiFi Setup</h1>
<form action="/save" method="get">
<label>Network</label><select name="s">{}</select>
<label>Password</label><input name="p" type="password">
<button type="submit">Save and connect</button>
</form></body></html>""".format(options)


def run_portal():
    ap = network.WLAN(network.AP_IF)
    ap.active(True)
    name = "ESP32-Setup-{:04X}".format(int.from_bytes(
        network.WLAN(network.STA_IF).config("mac")[-2:], "big"))
    ap.config(essid=name)          # open network, no password
    print("Setup mode. Join '{}' then open http://192.168.4.1".format(name))

    networks = scan()
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("", 80))
    s.listen(1)

    while True:
        led((0, 0, 120))
        conn, _ = s.accept()
        try:
            req = conn.recv(1024).decode()
            line = req.split("\r\n")[0]            # e.g. "GET /save?s=X&p=Y HTTP/1.1"
            path = line.split(" ")[1]

            if path.startswith("/save?"):
                args = {}
                for pair in path.split("?", 1)[1].split("&"):
                    if "=" in pair:
                        k, v = pair.split("=", 1)
                        args[k] = url_decode(v)
                ssid, password = args.get("s", ""), args.get("p", "")
                save_wifi(ssid, password)
                conn.send("HTTP/1.0 200 OK\r\nContent-Type: text/html\r\n\r\n"
                          "<body style='font-family:sans-serif;padding:24px'>"
                          "<h2>Saved</h2><p>Connecting to {}. You can close this."
                          "</p></body>".format(ssid))
                conn.close()
                time.sleep(1)
                s.close()
                ap.active(False)
                return ssid, password

            conn.send(page(networks))
        finally:
            conn.close()


# ---------------------------------------------------------------------------
ssid, password = load_wifi()

if ssid:
    print("Trying saved network '{}'...".format(ssid))
    if try_connect(ssid, password):
        led((0, 60, 0))
        print("Connected. IP:", network.WLAN(network.STA_IF).ifconfig()[0])
    else:
        led((60, 0, 0))
        print("Saved network failed. Type forget_wifi() then reset() to start over.")
else:
    ssid, password = run_portal()
    if try_connect(ssid, password):
        led((0, 60, 0))
        print("Connected. IP:", network.WLAN(network.STA_IF).ifconfig()[0])
    else:
        led((60, 0, 0))
        print("Could not connect with those details.")
        forget_wifi()
        print("Cleared them. Reset the board to try again.")
