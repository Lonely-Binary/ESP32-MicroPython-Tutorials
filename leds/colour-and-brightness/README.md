# Colour and Brightness

> **Works on:** every ESP32 with an onboard addressable RGB LED  |  **No extra modules**

**Goal:** move past "set it to red" and learn the model that makes LED animation easy — **HSV** — including writing the conversion helper that MicroPython, unlike FastLED, doesn't hand you.

## What you'll learn

- `(r, g, b)` tuples, and scaling them for brightness by hand
- **HSV** — hue, saturation, value — and why a rainbow is a one-variable loop
- Writing `hsv_to_rgb()` with integer maths only, and why floats are worth avoiding here
- `time.sleep_ms()` for short delays

## The gap you're filling

In the Arduino track, FastLED gives you `CHSV(hue, sat, val)` and a global `setBrightness()` for free. MicroPython's `neopixel` module is deliberately minimal: it takes RGB tuples and nothing else.

So this lesson writes both:

```python
def scale(colour, brightness=BRIGHTNESS):
    return tuple(c * brightness // 255 for c in colour)
```

That's the brightness ceiling. And `hsv_to_rgb()` is the colour wheel. Twenty lines total, and you own them — which is arguably a better way to *learn* what the library was doing for you.

## Why HSV

`(255, 140, 0)` is orange. To shift it toward yellow you'd have to work out new values for all three channels at once. HSV separates the three things you actually want to change independently:

- **Hue** — position on the colour wheel, `0–255` here (a byte, not 0–360°)
- **Saturation** — `255` vivid, `0` white
- **Value** — brightness, `255` full, `0` off

A rainbow becomes `for hue in range(256)`. A fade becomes a loop over `v` with hue held still. Both would be fiddly in RGB.

## Line by line

- `region = h // 43` — the colour wheel in six 43-wide segments (6 × 43 ≈ 256). Each segment has one channel rising, one falling, one flat.
- `>> 8` instead of `/ 255` — a bit-shift is an integer divide by 256, close enough to 255 for LED work and much faster on a microcontroller with no floating-point unit. Keeping this integer-only is the difference between a smooth sweep and a visibly stuttering one.
- `scale()` uses `//` (integer division) deliberately — `/` in Python 3 returns a float, and `np[0]` needs whole numbers.
- `time.sleep_ms(12)` — MicroPython's millisecond sleep. Clearer than `time.sleep(0.012)` and it's what you'll see in most MicroPython code.

## What you should see

Red, green, blue, orange — then a smooth sweep through the entire colour wheel, then a slow fade to black in blue. Thonny's shell names each step.

## Try it yourself

Change `hsv_to_rgb(hue, 255, 255)` to `hsv_to_rgb(hue, 128, 255)` and watch the sweep turn pastel — that's saturation. Then set `BRIGHTNESS = 10` versus `BRIGHTNESS = 120` to feel the difference between the *ceiling* and the *value* channel.

## Troubleshooting

| Problem | Fix |
|---|---|
| `TypeError` about floats | You used `/` where `//` was needed — `np[0]` wants integers. |
| Colours look wrong or washed out | Check `BRIGHTNESS`; very low values crush the difference between hues. |
| The sweep stutters | Something else is blocking, or `sleep_ms` is too large. |
| Nothing lights up | Missing `np.write()`. |

## Next

[wifi/station-mode](../../wifi/station-mode/) — get the board onto your network.

---

*Part of the **Lonely Binary** ESP32 tutorials.*
