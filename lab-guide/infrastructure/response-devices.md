---
layout: default
title: Response devices
parent: How a lab is wired
grand_parent: Lab guide
nav_order: 3
---

# Response devices

The participant responds with devices connected to the **stimulus PC**: a keyboard, a mouse, or an RSP-12x button box.

<figure style="text-align: center;">
  <img src="../../assets/images/lab-guide/rsp-12a-button-box.jpg" alt="RSP-12A button box with two yellow buttons" width="420">
  <figcaption><em>An RSP-12A, one of the RSP-12x family, with two buttons</em></figcaption>
</figure>

The **RSP-12x** family (the RSP-12A in the photo is one of them) comes in many configurations: different numbers of buttons, with **voice keys** (a microphone that responds to the onset of speech), or with **touch buttons**. Ask lab support which one suits your task.

## Which device to choose

| Device | Good for | Keep in mind |
|---|---|---|
| **RSP-12x button box** | Reaction times, fixed response keys, left/right hand designs | Many configurations: 1 to 8 buttons, voice keys, touch buttons. Read through the EVT hardware |
| **Keyboard** | Typed answers, many response options, instructions ("press space") | A USB keyboard adds a variable delay of several milliseconds to every response |
| **Mouse** | Pointing, sliders, rating scales | Arm movement can cause muscle and movement artefacts in the EEG |

For reaction-time studies, prefer a button box. For EEG in general, keep responses small: finger presses, no reaching, no typing during trials.

## Button boxes in OpenSesame

The [evtplugins](https://github.com/markspan/evtplugins) collection has two plugins for button boxes:

| Plugin | Description | Systems |
|---|---|---|
| `response_box` | Collects responses from an RSP-12x box with 1 to 8 buttons | Windows |
| `rsp_pygame` | Works with RSP-12x boxes and with joysticks, through the pygame joystick interface | Windows, Linux |

Use them like the keyboard response item: place the item after the sketchpad that shows the target, and choose which buttons are allowed and the timeout.

## Button boxes in Python and MATLAB

In Python, `pyevt` can wait for a button press:

```python
from pyevt import EventExchanger

box = EventExchanger()
box.attach_name("RSP")             # part of the box's product name (TODO: check exact name)
button, rt_ms = box.wait_for_event(allowed_event_lines=0b00000011, timeout_ms=2000)
# button: the input byte (bit 0 = button 1, bit 1 = button 2); -1 on timeout
```

In MATLAB, the .NET library offers `WaitForDigEvents(allowedLines, timeoutMs)`. See [MATLAB and Psychtoolbox](../event-codes/matlab-psychtoolbox.md).

## Responses in the EEG: you send them

Button presses do **not** reach the EEG by themselves. If you want responses in your recording (for response-locked ERPs, or to check reaction times against the EEG), **your experiment must send an event code at each response**, just like for a stimulus. Log the response in your behavioural output as well.

**Watch out for overlapping codes.** A response often comes while the stimulus code is still being pulsed, or two responses come close together. What the EVT-2 does with overlapping pulses is undefined: older devices can lose every later code, newer ones drop the second code. Make sure your code never sends a pulse before the previous one has ended; see [Designing event codes](../event-codes/designing-event-codes.md).
