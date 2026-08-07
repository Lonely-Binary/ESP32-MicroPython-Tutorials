# ESP32 MicroPython Tutorials

Short, self-contained lessons for the **ESP32 family** in MicroPython — each one teaches a single idea, with a script you can run and a line-by-line explanation of *why* it's written that way.

Written and maintained by **[Lonely Binary](https://github.com/Lonely-Binary)**, and used as the foundation for the [ESP32-S3 Blueprints](#blueprint-paths) product series.

> Prefer C++? The same ground is covered in **[ESP32-Arduino-Tutorials](https://github.com/Lonely-Binary/ESP32-Arduino-Tutorials)**.

## How this repo is organised

Folders group lessons **by topic**, not by lesson number. There's no single correct order to learn the ESP32 in — someone building a sensor logger needs I²C and may never touch NTP — so the sequence lives in the **paths** below, and folder names stay stable so links never rot.

```
getting-started/   flashing MicroPython, the REPL, the onboard LED
leds/              colour, brightness, animation
wifi/              joining a network, self-serve setup, updating over the air
time/              NTP and timezones
storage/           keeping settings across reboots
boards/            per-chip pin maps and quirks
```

## Start here

New to MicroPython on the ESP32? This takes about 45 minutes:

1. [getting-started/hello-world](getting-started/hello-world/) — flash MicroPython, use the REPL, light the onboard LED
2. [leds/colour-and-brightness](leds/colour-and-brightness/) — RGB tuples, and rolling your own HSV
3. [wifi/station-mode](wifi/station-mode/) — join your WiFi
4. [time/ntp-and-timezones](time/ntp-and-timezones/) — get the real time

Then, for a device other people can actually use:

5. [storage/saving-settings](storage/saving-settings/) — remember settings across a power cycle
6. [wifi/provisioning-portal](wifi/provisioning-portal/) — let users enter their own WiFi
7. [wifi/updating-over-wifi](wifi/updating-over-wifi/) — change code without a cable

## Blueprint paths

Each **ESP32-S3 Blueprint** — a finished product you build and keep — names the lessons it depends on:

| Blueprint | Path |
|---|---|
| **[No.01 Word Clock](https://github.com/Lonely-Binary/WordClock)** | hello-world → colour-and-brightness → station-mode → ntp-and-timezones → saving-settings |

## What you need

- An ESP32 board. The scripts default to the **[Lonely Binary ESP32-S3](boards/lonely-binary-esp32-s3.md)**, which has an addressable RGB LED on **GPIO 48**. Using something else? See [boards/](boards/) and change the one constant at the top.
- **[Thonny](https://thonny.org/)** (or `mpremote`) to talk to the board.
- A USB-C **data** cable.

## How MicroPython differs from the Arduino track

Not everything maps across, and where it doesn't these lessons say so rather than pretending otherwise:

| | Arduino | MicroPython |
|---|---|---|
| Getting code on the board | Compile and flash the whole image | Copy a `.py` file — no compile step |
| Colour helpers | FastLED gives you `CHSV` | No equivalent; we write a small `hsv_to_rgb()` |
| Timezones | `configTzTime()` handles DST from a rule | **No timezone database** — you apply a UTC offset yourself |
| Self-serve WiFi setup | WiFiManager library | No equivalent; we build a small AP + web form |
| Wireless updates | ArduinoOTA firmware upload | WebREPL file copy — different mechanism, simpler |

The trade is real: MicroPython is far quicker to iterate in, and gives you less for free once you want a polished product.

## A note on chips

Lessons are chip-agnostic wherever the ESP32 family genuinely agrees, and each states which chips it applies to. The differences that matter live in [boards/](boards/).

One is big enough to mention here: **the ESP32-P4 has no built-in WiFi or Bluetooth.** It reaches a network only through a companion chip over SPI/SDIO/UART, so everything under `wifi/` assumes a chip with its own radio.

---

*Maintained by **Lonely Binary**. If these lessons helped, the [ESP32-S3 Blueprints](https://github.com/Lonely-Binary/WordClock) series is where they came from — finished products that teach you the chip while you build them.*
