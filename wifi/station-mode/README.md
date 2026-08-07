# WiFi Station Mode

> **Works on:** ESP32 · S2 · S3 · C3 · C6 — **not** a bare ESP32-P4 (no radio; see [boards/](../../boards/))  |  **No extra modules**

**Goal:** get the board onto your WiFi, and show its status on the onboard LED so you don't need the shell open to know what's happening.

## What you'll learn

- `network.WLAN(network.STA_IF)` — station mode, and how it differs from access-point mode
- `wlan.connect()` is **non-blocking** — it returns before anything has connected
- Polling `isconnected()` with a proper timeout using `time.ticks_ms()`
- Reading back your IP address and signal strength
- That MicroPython remembers the last network across a soft reset

## Before you start

Put your own network in the two lines at the top:

```python
WIFI_SSID = "YOUR_WIFI_NAME"
WIFI_PASSWORD = "YOUR_WIFI_PASSWORD"
```

**Never commit real credentials to a public repository.** The [provisioning-portal](../provisioning-portal/) lesson removes them from the code entirely — which is what a real product does.

## Line by line

- `network.WLAN(network.STA_IF)` — **st**ation **i**nter**f**ace: join someone else's network. The alternative, `network.AP_IF`, makes the board broadcast its own.
- `wlan.active(True)` — powers the radio up. Nothing works until this is called.
- `if wlan.isconnected(): return wlan` — MicroPython keeps the connection across a *soft* reset (Ctrl-D, or re-running your script), so re-connecting when you're already connected just wastes time.
- `wlan.connect(ssid, password)` — starts the attempt and **returns straight away**. Connecting takes seconds in the background, which is why the next lines are a polling loop.
- `time.ticks_add()` / `time.ticks_diff()` — MicroPython's wraparound-safe timer arithmetic. Plain subtraction on `ticks_ms()` breaks when the counter wraps, which on a long-running board eventually happens. Use these rather than `a - b`.
- The timeout matters: without it, a typo in the password hangs the script forever with no explanation.
- `wlan.ifconfig()` — returns `(ip, netmask, gateway, dns)`.
- `wlan.status("rssi")` — signal strength in dBm. Closer to zero is better: **-50 excellent, -70 workable, -85 trouble.**

## What you should see

The LED pulses blue while connecting, then turns green. The shell prints your IP address, gateway and signal strength.

Turn your router off briefly: the LED goes amber, then back to green by itself when it returns.

## Troubleshooting

| Problem | Fix |
|---|---|
| LED ends up red | Check the name and password — both case-sensitive. |
| Red every time, password definitely right | **The ESP32 cannot see 5GHz networks.** Use your 2.4GHz SSID. This is by far the most common cause. |
| Connects, then drops constantly | Check the RSSI figure. Below about -80 dBm, move closer. |
| `OSError: Wifi Internal Error` | Usually calling `connect()` while already connecting. Call `wlan.disconnect()` first, or check `isconnected()`. |

## Next

[time/ntp-and-timezones](../../time/ntp-and-timezones/) — now that it's online, teach it what time it is.

---

*Part of the **Lonely Binary** ESP32 tutorials.*
