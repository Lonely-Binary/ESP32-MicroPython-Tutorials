# NTP and Timezones

> **Works on:** ESP32 · S2 · S3 · C3 · C6 — **not** a bare ESP32-P4  |  **No extra modules**

**Goal:** get the real local time onto a board with no clock of its own — and understand the one place MicroPython genuinely gives you less than the Arduino track.

## What you'll learn

- Why the ESP32 thinks it's the year 2000 at every power-on
- `ntptime.settime()` — and that it sets the RTC to **UTC, only ever UTC**
- Applying a timezone offset yourself, because **MicroPython has no timezone database**
- Writing a daylight-saving rule by hand
- `time.mktime()` / `time.localtime()` for shifting between representations

## The honest difference

In the Arduino track, one string does everything:

```cpp
configTzTime("AEST-10AEDT,M10.1.0,M4.1.0/3", "pool.ntp.org");
```

That encodes the offset *and* the daylight-saving switchover dates, and the C library applies them forever. **MicroPython has no equivalent.** `ntptime` sets the clock to UTC and stops there.

So you do it yourself:

```python
UTC_OFFSET_HOURS = 10          # your standard-time offset
USE_DST = True                 # and your own rule, below
```

For a fixed-offset region (China, India, Queensland) that's the whole job. For a region with daylight saving you have to write the rule — this lesson includes a working Australian Eastern one you can adapt.

That's a real cost, and worth knowing before you pick a language for a product that has to tell the time.

## Line by line

- `ntptime.host = "pool.ntp.org"` — `ntptime` supports a **single** server, unlike the Arduino track's three-server fallback. Inside mainland China use `ntp.aliyun.com`.
- `ntptime.settime()` — reaches out over NTP and sets the RTC. It **raises an exception** on failure rather than returning a status, so it's wrapped in `try` with a few retries.
- `time.localtime()` with no argument — reads the RTC, which after `settime()` holds **UTC**.
- `time.mktime(t) + offset` then `time.localtime(...)` — the standard way to shift a time tuple: turn it into seconds, add the offset, turn it back.
- The time tuple is `(year, month, mday, hour, minute, second, weekday, yearday)`. Note it's **not** the same shape or order as C's `struct tm` — and unlike C, the year here is the real year and the month starts at 1.
- `sydney_dst()` — the part MicroPython can't do for you. Replace it with your own region's rule, or set `USE_DST = False`.

## What you should see

Shell output: WiFi dots, NTP sync, then a correct local timestamp once per second with a `daylight saving` / `standard time` marker.

Check it against your phone. If it's off by a whole number of hours, `UTC_OFFSET_HOURS` is wrong. Off by exactly one hour seasonally means your DST rule is wrong.

## Troubleshooting

| Problem | Fix |
|---|---|
| `OSError` from `settime()` | Some networks block NTP (UDP port 123). Try a different network or server. |
| Time is off by exact hours | `UTC_OFFSET_HOURS`. |
| Off by one hour part of the year | Your DST rule, or `USE_DST` set wrong for your region. |
| Year shows 2000 | The sync never succeeded — the RTC is still at its power-on default. |
| Inside mainland China it never syncs | Use `ntptime.host = "ntp.aliyun.com"`. |

## Next

[storage/saving-settings](../../storage/saving-settings/) — make the board remember things across a power cycle.

---

*Part of the **Lonely Binary** ESP32 tutorials.*
