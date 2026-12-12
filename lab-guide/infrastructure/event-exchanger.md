---
layout: default
title: EventExchanger (EVT-2)
parent: How a lab is wired
grand_parent: Lab guide
nav_order: 2
---

# EventExchanger (EVT-2)

The **EventExchanger** (EVT-2) is a small USB device made by Research Support of the Faculty of Behavioural and Social Sciences. In our labs it carries **event codes** from the stimulus PC to the EEG amplifier.

<div style="display: flex; gap: 20px; justify-content: center; flex-wrap: wrap;">
  <figure style="margin: 0; text-align: center;">
    <img src="../../assets/images/lab-guide/evt2-label.jpg" alt="EventExchanger, label EVT-2 22, serial number 26002" width="300">
    <figcaption><em>The label: device name (EVT-2 22) and serial number (26002)</em></figcaption>
  </figure>
  <figure style="margin: 0; text-align: center;">
    <img src="../../assets/images/lab-guide/evt2-leds.jpg" alt="EventExchanger LEDs: PW, ER, ST, three event code inputs, eight outputs 0 to 7" width="300">
    <figcaption><em>The LEDs: status, three inputs, eight outputs</em></figcaption>
  </figure>
</div>

## What it does

- On the **PC side** it is a USB HID (human interface) device, like a keyboard. It needs no driver.
- On the **output side** it has **eight digital lines**. Together they form one byte: a number from 0 to 255. Line 0 is worth 1, line 1 is worth 2, up to line 7, which is worth 128. Code 12, for example, sets lines 2 and 3 (4 + 8).
- Its output cable goes to the **trigger input of the amplifier**. The amplifier samples the lines together with the EEG.

The same hardware family is used for other devices: the RSP-12x button boxes, the electrotactile stimulator and RGB-LED button boxes are EVT devices as well. See [Response devices](response-devices.md).

## Reading the LEDs

The EVT-2 shows what it is doing. When codes do not arrive, the LEDs can help you find out on which side of the box the problem is.

| LED | Meaning |
|---|---|
| **PW** | Power: the device is connected over USB and powered |
| **ER** | Error |
| **ST** | TODO |
| **Eventcode inputs 2⁰, 2¹, 2²** | Three input lines, for example from a button box. A LED lights while its line is active |
| **Outputs 0 to 7** | The eight output lines. Output *n* lights when bit *n* of the code is set: code 12 lights outputs 2 and 3 |

A 10 ms pulse is a short flash; a code written with Write mode keeps its LEDs lit. **If the output LEDs flash but no code reaches the recording,** the problem is between the EVT-2 and the amplifier (cable, trigger channel setting). **If they do not flash,** the problem is in your experiment or on the USB side.

Every EVT-2 carries a label with its name and **serial number**. Use the serial number to open a specific device when a PC has more than one (see [MATLAB and Psychtoolbox](../event-codes/matlab-psychtoolbox.md)).

## Four ways to drive the lines

| Mode | What happens | When to use it |
|---|---|---|
| **Pulse** | The lines take your code for a set time (in ms), then drop back, timed by the EVT itself | The default for event codes. One call, and the code ends by itself |
| **Write** (set) | The lines take your code and keep it until the next write | Only when you need a level that lasts, for example a code that marks a whole block |
| **Clear** | All lines go to 0 | At the start of the experiment, and after a Write |
| **Invert** | The lines named in your code flip | Rarely needed |

**Pulse is the recommended mode.** With Write, two identical codes in a row produce one event only, because the lines never return to 0 in between. And a code that is never cleared makes every later code wrong.

## Software for the EVT-2

| You program in | Use | Page |
|---|---|---|
| OpenSesame | The `evt_trigger` plugin, or pyevt in an inline script | [OpenSesame](../event-codes/opensesame.md) |
| Python | `pyevt` | [Python (pyevt)](../event-codes/python-pyevt.md) |
| MATLAB | The EventExchanger .NET library | [MATLAB and Psychtoolbox](../event-codes/matlab-psychtoolbox.md) |

## More than one EVT device on a PC

A stimulus PC can have several EVT devices: the EventExchanger for codes, a button box, a tactile stimulator. Each has a product name and a serial number. In OpenSesame, choose the device by name in the plugin. In Python and MATLAB, open the device by (part of) its product name or its serial number. See the pages for each language.

## Source code

- OpenSesame plugins: [github.com/markspan/evtplugins](https://github.com/markspan/evtplugins)
- .NET library for MATLAB and others: [github.com/markspan/EventExchanger](https://github.com/markspan/EventExchanger)
- Python library: `pyevt` on PyPI
