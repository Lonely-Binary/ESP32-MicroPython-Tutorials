# Provisioning Portal

> **Works on:** ESP32 · S2 · S3 · C3 · C6 — **not** a bare ESP32-P4  |  **No extra modules**

**Goal:** stop hardcoding WiFi credentials. The board hosts its own setup page, the user enters *their* network from a phone, and one image works for everybody.

This is the lesson that turns a project into something you can hand to another person.

## What you'll learn

- **Access-point mode** — the board being a network rather than joining one
- Writing a tiny HTTP server on a raw socket, with no web framework
- Scanning for nearby networks and offering them in a form
- URL-decoding form data (`My+Net%21` → `My Net!`)
- Saving credentials to a file, and the reset path when they turn out wrong

## The honest difference

The Arduino track hands this to **WiFiManager** — one library, three lines of setup. **There is no equivalent for MicroPython**, so this lesson writes the whole thing out: about 100 lines for the AP, the scan, the form, the parsing and the save.

That's more work, but it's also the clearest way to see what the Arduino library was actually doing.

**One thing this deliberately doesn't do:** a real captive portal also runs a DNS server that answers every lookup with its own address, which is what makes the setup page pop up by itself. That's another 20-odd lines and a lot of conceptual surface, so here the user opens `192.168.4.1` manually. If you want the automatic pop-up, adding a small DNS responder alongside the HTTP one is the missing piece.

## How it feels to the user

1. Power on a board that's never been set up → it becomes `ESP32-Setup-XXXX`
2. Join that network from a phone
3. Open `http://192.168.4.1`
4. Pick your WiFi from the list, type the password, submit
5. The board saves it and connects; from then on it joins your network at boot

## Line by line

- `network.WLAN(network.AP_IF)` — the **a**ccess **p**oint interface, the mirror image of `STA_IF`. A board can run both at once, which is how it scans for networks while being one.
- `ap.config(essid=name)` — no `password=` argument means an open network. Fine for a setup portal that's only up for a minute.
- The name comes from the last two bytes of the MAC, so two boards in one room don't collide.
- `s.setsockopt(SO_REUSEADDR, 1)` — lets you re-bind port 80 immediately after a restart instead of waiting for the OS to release it. Skip it and re-running the script throws `EADDRINUSE`.
- `req.split("\r\n")[0]` — the HTTP request line, like `GET /save?s=MyNet&p=secret HTTP/1.1`. Real servers parse far more; for a one-form portal, the first line carries everything.
- `url_decode()` — browsers encode form values, so spaces arrive as `+` and punctuation as `%XX`. Skip this and any password with a symbol in it is silently wrong — a genuinely nasty bug to chase.
- `sta.disconnect()` on timeout — leaves the WiFi driver in a clean state. Without it, a failed attempt can leave the driver mid-connect and the *next* scan comes back empty. (The Arduino track hits the same problem, which is why WiFiManager needs `setCleanConnect(true)`.)
- The form uses `method="get"` rather than POST, purely so everything arrives in that one request line and the parser stays readable.

## What you should see

First run: LED pulses blue, `ESP32-Setup-XXXX` appears in your phone's WiFi list. Join it, open `192.168.4.1`, pick your network and submit. The LED goes green and the shell prints your IP.

Power-cycle it: straight to green, no portal — it remembered.

## Troubleshooting

| Problem | Fix |
|---|---|
| No setup page at 192.168.4.1 | Confirm your phone actually joined `ESP32-Setup-XXXX`; phones often jump back to a known network. |
| Network list is empty | The scan ran while the station interface was busy. Reset the board and try again. |
| Password with symbols is rejected | Check `url_decode()` — that's exactly what it's for. |
| `EADDRINUSE` on re-run | Missing `SO_REUSEADDR`, or the previous socket wasn't closed. |
| Saved a wrong password and it's stuck | Call `forget_wifi()` in the shell, then `reset()`. |

## Next

[wifi/updating-over-wifi](../updating-over-wifi/) — change the code without plugging the board in.

---

*Part of the **Lonely Binary** ESP32 tutorials.*
