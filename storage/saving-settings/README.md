# Saving Settings

> **Works on:** every ESP32, including the P4 — no network needed  |  **No extra modules**

**Goal:** make the board remember something after it loses power. This is the difference between a demo and a product: a device that forgets its settings every time it's unplugged is not one anyone wants to own.

## What you'll learn

- MicroPython gives you a **real filesystem** in flash — durable storage is just a file
- `json.dump()` / `json.load()` for settings
- Handling the two failure cases that actually happen: file missing, file corrupt
- Merging loaded values over defaults so old saves survive a code update
- Why you write on change, not in a loop

## The idea

The Arduino track uses `Preferences`, a key/value API over ESP-IDF's NVS. MicroPython doesn't need one: it mounts a small filesystem in flash, so `open("settings.json", "w")` just works, and you can inspect the file from Thonny.

It's meant for *settings* — a chosen colour, a WiFi password, a boot counter — not for logging. Flash wears out after many write cycles, so write when something changes rather than every loop.

> MicroPython on ESP32 also exposes NVS directly via `esp32.NVS` if you want key/value semantics closer to the Arduino track. For most projects a JSON file is simpler and easier to debug, which is why it's used here.

## Line by line

- `except (OSError, ValueError)` — the two things that genuinely go wrong. `OSError` means the file doesn't exist (a brand new board), `ValueError` means it exists but isn't valid JSON (power lost mid-write). Catching both is what stops a corrupt save from bricking your script into an unbootable loop.
- `merged = dict(DEFAULTS); merged.update(data)` — load *over* the defaults rather than replacing them. When you later add a new setting, boards with an older `settings.json` still get a sensible value instead of a `KeyError`.
- `json.dump(settings, f)` — writes immediately; there's no commit step.
- `set_hue()` and `forget()` are plain functions — because the script runs in the REPL, you can call them by name from the shell. That's a MicroPython habit worth picking up: your program and your debugging console are the same place.

## What you should see

The shell reports the boot count, going up by one each time you power-cycle. Call `set_hue(90)` and the LED changes — then unplug the board, plug it back in, and **the colour comes back**. `forget()` wipes it.

You can also open Thonny's file browser and read `settings.json` on the board directly.

## Where this leads

The [Word Clock](https://github.com/Lonely-Binary/WordClock) uses the Arduino equivalent of this to remember your timezone and whether the unit has ever been set up — which is how it knows to run its factory LED test only on a genuinely new board.

One caveat worth knowing: **erasing flash erases this file too.** If you reflash MicroPython firmware with `erase-flash`, saved settings go with it. That's usually what you want, but it surprises people.

## Troubleshooting

| Problem | Fix |
|---|---|
| `OSError: [Errno 2] ENOENT` on first run | Expected — the file doesn't exist yet. The `try` handles it. |
| Settings vanish after reflashing | `erase-flash` wipes the filesystem. Flash without erasing to keep it. |
| `ValueError` every boot | `settings.json` is corrupt. Call `forget()` or delete it in Thonny. |
| Changes don't survive | You changed the dict but never called `save()`. |

## Next

[wifi/provisioning-portal](../../wifi/provisioning-portal/) — stop hardcoding WiFi credentials altogether.

---

*Part of the **Lonely Binary** ESP32 tutorials.*
