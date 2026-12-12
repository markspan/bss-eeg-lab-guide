---
layout: default
title: OpenSesame
parent: Sending event codes
grand_parent: Lab guide
nav_order: 2
---

# Event codes from OpenSesame

Run your experiment from a **personal OpenSesame** (see below). Then there are two ways to send codes: the **`evt_trigger` plugin** (no code) or **pyevt in an inline script** (more control). Both use the same EventExchanger.

## A personal OpenSesame per experiment

We advise running every experiment from its **own copy of OpenSesame**, not from a shared installation:

1. **Download** the Windows version of OpenSesame that needs **no installation** (the zip file) from [osdoc.cogsci.nl](https://osdoc.cogsci.nl/), on your own computer.
2. **Unpack it** into a folder named after your study, for example `wm-study-opensesame`.
3. **Add the plugins** your experiment needs (see below), and build and test your experiment with this copy.
4. **Bring the folder to the stimulus PC** over the network (Unishare), together with your experiment, and run it from there.
5. **Archive the folder with your data** at the end of the study. The experiment can then be rerun exactly as your participants saw it, with the same OpenSesame, the same plugins and the same Python packages.

Updating this copy during data collection is not recommended: a new version can change timing or behaviour halfway through your study.

## The plugins

The BSS plugin collection ([evtplugins](https://github.com/markspan/evtplugins)) contains:

| Plugin | Purpose |
|---|---|
| `evt_trigger` | Send event codes through an EventExchanger |
| `response_box` | Collect responses from an RSP-12x button box |
| `rsp_pygame` | Button boxes and joysticks through pygame |
| `tactile_stimulator` | Electrotactile stimulator (SHK-1B) |
| `vas_gui` | Visual analogue scale, controlled with the mouse |
| `rgb_led_control` | Button boxes with RGB-LED buttons |

Install them into your personal OpenSesame from its Python console:

```
!pip install pyevt evt-plugins
```

This also installs `hidapi`, which pyevt needs.

**Leave out `--user`.** Without it, pip installs into the OpenSesame folder itself, so the packages travel with your copy to the stimulus PC and are archived with it. With `--user`, they would go into your Windows profile instead.

Without an EventExchanger connected, the plugin runs in **DUMMY** mode: it only writes what it would have sent to the debug window. That lets you build and test the experiment anywhere.

## Method 1: the `evt_trigger` plugin

### Set up the item

| Setting | Value |
|---|---|
| Device | The EventExchanger in this lab (the list shows the connected EVT devices) |
| Output mode | **Pulse output lines** |
| Value | The code, for example `[code]` to take it from the variable `code` in the loop table |
| Duration | At least two full samples at your sampling rate, for example **10** ms (see [Designing event codes](designing-event-codes.md)) |
| Close device | Only in the very last trigger item of the experiment |

### Start with all lines at 0

Put one `evt_trigger` item at the **very start** of your experiment, with output mode **Write output lines** and value **0**. That puts the EventExchanger in a known state, whatever the previous run left behind (see [Designing event codes](designing-event-codes.md)).

### Place it right after the stimulus

Put the trigger item directly **after** the sketchpad that shows the stimulus, and give that sketchpad a **duration of 0**:

```
trial_sequence
  fixation      sketchpad  duration 500
  target        sketchpad  duration 0       <- shows the target
  trig_target   evt_trigger  value [code], pulse 10 ms
  response      keyboard_response / response_box
  trig_response evt_trigger  value [response_code], pulse 10 ms
  logger
```

A sketchpad with duration 0 returns as soon as the display has been updated, so the code follows the stimulus within about a millisecond. The response item that follows keeps the target on screen and starts timing from the target.

### Make sure the device is really there

If the plugin cannot find the EventExchanger, it falls back to DUMMY mode **without stopping the experiment**: your participant does the whole task, and the recording has no codes. Prevent that with an inline script right after the first trigger item, in its **run** phase:

```python
# Stop if the trigger item fell back to DUMMY mode.
# The variable is named after the item: connected_device_<item name>.
if connected_device_trig_target == 'DUMMY':
    raise RuntimeError('No EventExchanger found: check the USB cable, then restart.')
```

## Method 2: pyevt in an inline script

Gives you full control over the moment of sending: you show the stimulus and send the code in the same script.

An `inline_script` item has two tabs, **Prepare** and **Run**. OpenSesame runs every Prepare tab of a sequence first, then every Run tab. Anything the Run tab uses must already exist: build it in the Prepare tab of the **same** item (or in an earlier item). Otherwise the Run tab stops with `NameError: name '...' is not defined`.

You need three inline scripts.

### 1. `evt_start`: at the very start of the experiment

**Prepare** tab:

```python
from pyevt import EventExchanger

PULSE_MS = 10            # at least two full samples at your sampling rate

evt = EventExchanger()
if not evt.attach_name('EventExchanger'):   # part of the product name
    raise RuntimeError('No EventExchanger found: check the USB cable, then restart.')
evt.write_lines(0)       # known state: all lines low
```

**Run** tab: empty.

### 2. `show_target`: in the trial sequence, where the target appears

**Prepare** tab (builds the stimulus before the trial starts, so that showing it is fast):

```python
my_canvas = Canvas()
my_canvas.text(str(code))          # draw your own stimulus here
```

**Run** tab (shows it, and sends the code straight after the display update):

```python
t_onset = my_canvas.show()     # returns when the display has updated; logged as t_onset
evt.pulse_lines(code, PULSE_MS)
```

`code` is a variable in the **loop** surrounding this trial sequence: a column of the loop table, with the event code (1 to 255) for each trial. In OpenSesame 4, experimental variables are ordinary Python variables in an inline script: you read it simply as `code`, without the old `var.` prefix. The same goes the other way: `t_onset`, set in the script, is logged by the `logger` like any other variable. Put a `logger` item at the end of the trial sequence, as usual.

### 3. `evt_end`: at the very end of the experiment

**Run** tab:

```python
evt.write_lines(0)       # leave the lines low for the next user
evt.close()
```

More on pyevt: [Python (pyevt)](python-pyevt.md).

## Eye tracking in the same experiment

In H-184, send each code to the EyeLink as well. See [EEG and EyeLink](eeg-and-eyelink.md).

## Further reading

- [OpenSesame on this wiki](https://rug-gmw.github.io/E-department-research-wiki/tools-and-methods/building-experiments/opensesame.html)
- [OpenSesame manual: timing](https://osdoc.cogsci.nl/4.1/manual/timing)
- [OpenSesame manual: Python inline scripts](https://osdoc.cogsci.nl/4.1/manual/python/about)
- [evtplugins documentation](https://markspan.github.io/evtplugins/)
