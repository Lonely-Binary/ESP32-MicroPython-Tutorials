# Lonely Binary ESP32-S3

The board these lessons are written for.

## What you need to know

| | |
|---|---|
| **Chip** | ESP32-S3 (dual-core Xtensa LX7, WiFi + Bluetooth LE) |
| **Onboard RGB LED** | **GPIO 48** — addressable WS2812-style, driven by the `neopixel` module |
| **USB** | Native USB-C on the board itself, no separate USB-serial chip |
| **Firmware** | ESP32_GENERIC_S3 from [micropython.org/download](https://micropython.org/download/) |

Every script in these tutorials starts with:

```python
RGB_LED_PIN = 48   # Lonely Binary ESP32-S3
```

That's the only board-specific line.

## Flashing MicroPython

One-time setup, if the board isn't already running MicroPython:

```bash
pip install esptool
esptool --chip esp32s3 --port <YOUR_PORT> erase-flash
esptool --chip esp32s3 --port <YOUR_PORT> write-flash 0x0 ESP32_GENERIC_S3-<version>.bin
```

`<YOUR_PORT>` looks like `/dev/cu.usbmodem101` on macOS or `COM5` on Windows.

**Erasing first matters.** If the board previously ran Arduino firmware, leftover data in flash can confuse MicroPython's filesystem.

## Which USB port am I on?

The port name tells you, and it changes how the board behaves:

| Port name | Connection |
|---|---|
| `usbmodem…` | the chip's **native USB** |
| `wchusbserial…` · `usbserial…` · `SLAB_USBtoUART` | a **USB-serial bridge** (CH340/CH343/CP210x) |

On **native USB**:

- **The port disappears and reappears when the board resets.** That's normal — Thonny sometimes needs reconnecting after a soft reset.
- **A crash can take the port with it.** Unplug, hold **BOOT**, plug back in, release, reflash.

On a **bridge**, the port stays put across resets, which makes it a little friendlier to work against.

Unlike the Arduino track, MicroPython needs no build-time setting for this — the REPL follows whichever port you connect to.

## Use mpremote, not copy-paste

Thonny is the friendliest way in, but for anything longer than a few lines use **`mpremote`**:

```bash
pip install mpremote
mpremote connect /dev/cu.wchusbserial10 run main.py     # run without saving
mpremote connect /dev/cu.wchusbserial10 cp main.py :    # copy onto the board
mpremote connect /dev/cu.wchusbserial10 fs ls           # list files on the board
```

Pasting a long script straight into the REPL can drop characters — serial has no flow control — and the result is a confusing `IndentationError` or `SyntaxError` in code that is perfectly valid. If a script fails to paste but looks right, try `mpremote run` before you go hunting for a bug. *(That exact false alarm happened while testing these lessons.)*

## No buttons

This board has no user button wired for general use. Lessons needing button input live in the product repos that ship buttons — for example [Word Clock](https://github.com/Lonely-Binary/WordClock), which has two.

The BOOT button is deliberately left alone: it's part of the flashing sequence, and double-purposing it invites confusing failures.

## Powering it

For these lessons the USB-C port on the board is all you need.

Products built on this board may add their own power input. The [Word Clock](https://github.com/Lonely-Binary/WordClock) has a second USB-C on its base for the LED panel, because 114 LEDs draw far more than a board's USB port should supply.

---

*Part of the **Lonely Binary** ESP32 tutorials.*
