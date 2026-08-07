# Updating Over WiFi

> **Works on:** ESP32 · S2 · S3 · C3 · C6 — **not** a bare ESP32-P4  |  **No extra modules**

**Goal:** change the code on a board without plugging it in. Once a board is in an enclosure or on a wall, this stops being a convenience.

## The honest difference

The Arduino track uses **ArduinoOTA**, which uploads an entire compiled firmware image over the network — a genuinely involved process with progress, verification and a reboot into a second flash partition.

**MicroPython doesn't need any of that.** Your program is just `.py` files on a filesystem, so updating means *copying a file*. There's no compile step, no image, no partition juggling.

That's a real advantage of MicroPython, and worth noticing: the lesson that took the most work in the Arduino track is nearly free here.

## What you'll learn

- **WebREPL** — the REPL and a file transfer, over WiFi, built into the firmware
- **mpremote** — the command-line way, better once you're comfortable
- Why you should keep the WiFi connection code out of `main.py` once you rely on this

## Option 1 — WebREPL

One-time setup, over USB:

```python
>>> import webrepl_setup
```

Answer `E` to enable, set a password, let it reboot.

After that this lesson's script calls `webrepl.start()` on every boot. Connect using the web client at [micropython.org/webrepl](https://micropython.org/webrepl/) — point it at `ws://<your-board-ip>:8266`, enter the password, and you get a REPL plus **Send a file to device**.

## Option 2 — mpremote (recommended once you're used to it)

```bash
pip install mpremote

# copy a file over USB
mpremote connect /dev/cu.usbmodem101 cp main.py :main.py

# ...or run it without saving it at all
mpremote connect /dev/cu.usbmodem101 run main.py
```

`mpremote` is the tool you'll end up living in: it's scriptable, so "edit, push, reset" becomes one shell command or an editor shortcut.

## Try it

1. Run this script and note the IP it prints.
2. Change `HEARTBEAT_COLOUR` to `(40, 0, 0)`.
3. Push the file over WebREPL, then reset the board.
4. The heartbeat is red. No cable involved.

## The one real risk

**If `main.py` crashes before WiFi comes up, you lose remote access** and need a USB cable to recover. That's the MicroPython equivalent of bricking an OTA update.

Two habits that avoid it:

- Wrap risky startup code in `try` / `except` so a failure still reaches `webrepl.start()`.
- Keep the connect-and-start-WebREPL part in `boot.py` (which runs first) and your actual application in `main.py`. Then a bug in your app never costs you the ability to fix it remotely.

## Troubleshooting

| Problem | Fix |
|---|---|
| WebREPL client won't connect | Check the IP, and that your computer is on the same network. Confirm `webrepl_setup` was run once. |
| `ImportError: no module named 'webrepl'` | Very old firmware — update from [micropython.org/download](https://micropython.org/download/). |
| Board unreachable after pushing a broken file | Connect over USB, delete or fix the file. See the `boot.py` habit above. |
| File copied but nothing changed | MicroPython runs `main.py` at boot — you still need a reset. |

## Next

You've now covered everything the [ESP32-S3 Blueprints](https://github.com/Lonely-Binary/WordClock) products build on. Pick a Blueprint and build something real.

---

*Part of the **Lonely Binary** ESP32 tutorials.*
