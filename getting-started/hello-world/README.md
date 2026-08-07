# Hello World

> **Works on:** every ESP32 with an onboard addressable RGB LED  |  **Pin:** `RGB_LED_PIN` — see [boards/](../../boards/)

**Goal:** get MicroPython onto the board, run your first script, and see the onboard LED change colour. Nothing to install beyond the tools themselves.

## What you'll learn

- Flashing MicroPython firmware with `esptool`
- The **REPL** — typing Python at the board and getting an answer immediately
- The `neopixel` module, and why `np.write()` is the line that matters
- The difference between *running* a script and *saving* it as `main.py`

## Step 1 — flash MicroPython

Only needed once per board.

1. Download the **ESP32_GENERIC_S3** build from [micropython.org/download](https://micropython.org/download/).
2. Install esptool and flash it:

```bash
pip install esptool
esptool --chip esp32s3 --port <YOUR_PORT> erase-flash
esptool --chip esp32s3 --port <YOUR_PORT> write-flash 0x0 ESP32_GENERIC_S3-<version>.bin
```

`<YOUR_PORT>` is `/dev/cu.usbmodem101`-ish on macOS, `COM5`-ish on Windows.

**Erase first.** If the board previously ran Arduino firmware, leftovers in flash can confuse MicroPython's filesystem.

## Step 2 — connect with Thonny

Install [Thonny](https://thonny.org/), then **Tools → Options → Interpreter → MicroPython (ESP32)** and pick the port.

The bottom pane is now a live Python prompt running *on the board*. Try it:

```python
>>> 2 + 2
4
>>> from machine import Pin
>>> Pin(48)
Pin(48)
```

That immediacy is the main reason people choose MicroPython — there's no compile-and-flash cycle between you and the hardware.

## The code

See [`main.py`](main.py).

```python
from machine import Pin
import neopixel

RGB_LED_PIN = 48
np = neopixel.NeoPixel(Pin(RGB_LED_PIN), 1)

np[0] = (40, 0, 0)   # red
np.write()
```

## Line by line

- `from machine import Pin` — `machine` is MicroPython's hardware module. `Pin` is one GPIO.
- `neopixel.NeoPixel(Pin(48), 1)` — an addressable LED strip of length 1. A real strip just changes that number; nothing else about the code changes.
- `np[0] = (40, 0, 0)` — set the first pixel to an `(r, g, b)` tuple, 0–255 each. **This only changes memory.**
- `np.write()` — **this is what actually sends the data to the LED.** Forgetting it is the most common first bug. If nothing lights up, check for a missing `write()` before anything else.
- `40` rather than `255` — the onboard LED at full power is genuinely hard to look at.
- Colour order is handled for you: unlike FastLED in C++, you don't specify GRB here.

## Running it vs saving it

- **Run** (Thonny's ▶) — the script runs now and stops when you disconnect. This is how you develop.
- **Save as `main.py` on the board** (File → Save as → MicroPython device) — MicroPython runs `main.py` automatically at every power-on. This is how you ship.

## What you should see

The LED cycling red → green → blue, half a second each, with matching text in Thonny's shell.

## Try it yourself

In the REPL, type these one at a time and watch the LED:

```python
np[0] = (40, 40, 0); np.write()    # red + green = yellow
np[0] = (0, 0, 0);   np.write()    # off
```

That live poking is the REPL's whole point — no upload cycle.

## Troubleshooting

| Problem | Fix |
|---|---|
| Thonny can't see the board | Charge-only cable, or another program holds the port. Try a different cable first. |
| `ImportError: no module named 'neopixel'` | You're running desktop Python, not the board's. Check the interpreter setting. |
| Nothing lights up | Missing `np.write()`, or the wrong pin — see [boards/](../../boards/). |
| Board stops responding | Unplug, hold **BOOT**, plug in, release, reflash. |
| Code runs at power-on and you can't stop it | Ctrl-C in the REPL, or delete `main.py` from the board. |

## Next

[leds/colour-and-brightness](../../leds/colour-and-brightness/) — proper colour handling, and writing the HSV helper MicroPython doesn't give you.

---

*Part of the **Lonely Binary** ESP32 tutorials.*
