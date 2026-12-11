---
layout: default
title: Python (pyevt)
parent: Sending event codes
grand_parent: Lab guide
nav_order: 4
---

# Event codes from Python (pyevt)

**pyevt** is the Python library for EVT devices. The OpenSesame plugins use it, and you can use it directly in your own Python experiments (PsychoPy, pygame, or OpenSesame inline scripts).

## Install

```
pip install pyevt
```

It installs `hidapi` as well. No driver is needed.

## The essentials

```python
from pyevt import EventExchanger

evt = EventExchanger()

# Which EVT devices are connected?
for d in evt.scan():                      # matches "EventExchanger" in the product name
    print(d['product_string'], d['serial_number'], d['path'])

# Open one, by (part of) its product name ...
evt.attach_name('EventExchanger')
# ... or by its unique path, when there are several:
# evt.attach_id(path)

evt.clear_lines()                         # all lines low
evt.pulse_lines(12, 10)                   # code 12 for 10 ms
evt.write_lines(100)                      # code 100 until changed
evt.clear_lines()
evt.close()
```

| Method | What it does |
|---|---|
| `scan(matching_key)` | Lists connected devices whose product name contains `matching_key` |
| `attach_name(matching_key)` | Opens the first device whose product name contains `matching_key`; returns `True` on success |
| `attach_id(path)` | Opens the device with this path |
| `pulse_lines(value, duration_ms)` | Puts `value` (0 to 255) on the lines for `duration_ms`, timed by the device |
| `write_lines(value)` | Puts `value` on the lines until the next write |
| `clear_lines()` | Sets all lines to 0 |
| `wait_for_event(allowed_event_lines, timeout_ms)` | Waits for an input line (a button); returns `(value, elapsed_ms)`, or `(-1, elapsed_ms)` on timeout |
| `close()` | Closes the device |

## A reusable trigger class

Wrap the device in a small class that fails loudly, so that a missing EventExchanger stops the experiment before the participant starts, and that **never lets two pulses overlap** (see [Designing event codes](designing-event-codes.md)):

```python
"""triggers.py: event codes through an EventExchanger (EVT-2)."""
import time

from pyevt import EventExchanger


class TriggerError(RuntimeError):
    """Raised when the EventExchanger cannot be used."""


class Triggers:
    """Send event codes as pulses through an EventExchanger, never overlapping.

    Two pulses that overlap are undefined on the EVT-2: older devices can end
    up in an unknown state and lose every later code, newer ones ignore the
    second code. This class therefore waits until the previous pulse, plus a
    safety gap, has ended before it sends the next one, and logs how long it
    had to wait, so that the delay can be corrected in the analysis.

    Args:
        device_name: Part of the device's product name.
        pulse_ms: Pulse duration in ms; at least two full samples at the
            sampling rate (10 ms covers 256 Hz and higher).
        gap_ms: Minimum time between the end of one pulse and the next one;
            at least two full samples at the sampling rate.
        dummy: If True, print codes instead of sending them (for testing
            without hardware). Never use dummy mode in the lab.
    """

    def __init__(self, device_name: str = 'EventExchanger', pulse_ms: int = 10,
                 gap_ms: int = 10, dummy: bool = False):
        self.pulse_ms = pulse_ms
        self.gap_ms = gap_ms
        self.dummy = dummy
        self.log = []                 # (code, send time in s, wait in ms): check against the EEG
        self._free_at = 0.0           # perf_counter time at which the lines are free again
        if not dummy:
            self._evt = EventExchanger()
            if not self._evt.attach_name(device_name):
                raise TriggerError(f'No EVT device matching {device_name!r}.')
            self._evt.clear_lines()

    def send(self, code: int) -> float:
        """Pulse one event code (1 to 255). Returns the wait in ms (0 if none)."""
        if not 1 <= code <= 255:
            raise ValueError(f'Event code {code} is outside 1..255.')
        wait = max(0.0, self._free_at - time.perf_counter())
        if wait:
            time.sleep(wait)          # never let two pulses overlap
        if self.dummy:
            print(f'[trigger] {code}')
        else:
            self._evt.pulse_lines(code, self.pulse_ms)
        now = time.perf_counter()
        self._free_at = now + (self.pulse_ms + self.gap_ms) / 1000
        self.log.append((code, now, wait * 1000))
        return wait * 1000

    def close(self) -> None:
        """Clear the lines and release the device."""
        if not self.dummy:
            self._evt.clear_lines()
            self._evt.close()
```

Usage with PsychoPy:

```python
from triggers import Triggers

trig = Triggers()
win.callOnFlip(trig.send, 11)   # send code 11 at the moment of the next flip
win.flip()
```

PsychoPy's `win.callOnFlip` runs the function right after the flip, which is exactly where the code belongs.

## Source

[pyevt on PyPI](https://pypi.org/project/pyevt/)
