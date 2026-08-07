# Boards

Every lesson here is written for the **[Lonely Binary ESP32-S3](lonely-binary-esp32-s3.md)** and keeps its board-specific values in one constant at the top of the script. Using a different board? Change that one line.

## The pin most lessons care about

Almost every lesson uses the onboard addressable RGB LED, because it's the one output every modern ESP32 dev board has without wiring anything up.

| Board | Onboard RGB LED | Notes |
|---|---|---|
| **Lonely Binary ESP32-S3** | **GPIO 48** | The default in every script here |
| Espressif ESP32-S3-DevKitC-1 | GPIO 48 | Same pin |
| Espressif ESP32-C6-DevKitC-1 | GPIO 8 | |
| Seeed XIAO ESP32-C3 | *none* | Plain LED on GPIO 8, inverted (0 = on) |
| Classic ESP32 DevKit | *none* | Usually a plain LED on GPIO 2 |

If your board has a plain single-colour LED rather than an addressable one, the `neopixel` module won't drive it — use `Pin(n, Pin.OUT)` and `.value(0/1)` instead, and treat the colour lessons as reading material.

## Chip differences that actually matter

| | ESP32 | S2 | S3 | C3 | C6 | P4 |
|---|---|---|---|---|---|---|
| WiFi | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ **see below** |
| Bluetooth | ✅ | ❌ | ✅ | ✅ | ✅ | ❌ |
| Native USB (no USB-serial chip) | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ |

**The ESP32-P4 has no built-in WiFi or Bluetooth.** It reaches a network only through a companion chip — an ESP32-C6, for example — over SPI/SDIO/UART. Everything under `wifi/` assumes a chip with its own radio, so on a bare P4 those lessons don't apply.

**MicroPython support varies by chip.** The ESP32, S2, S3, C3 and C6 all have official builds on [micropython.org/download](https://micropython.org/download/). Newer or more unusual chips can lag behind — always download the build that names your exact chip.

## Getting the right firmware

MicroPython firmware is per-chip, not per-board. Download from [micropython.org/download](https://micropython.org/download/), pick your chip family, and take the latest stable `.bin`.

For the Lonely Binary ESP32-S3 that's the **ESP32_GENERIC_S3** build. Flashing instructions are in [getting-started/hello-world](../getting-started/hello-world/).

---

*Part of the **Lonely Binary** ESP32 tutorials.*
