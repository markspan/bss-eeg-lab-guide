---
layout: default
title: Sending event codes
parent: Lab guide
nav_order: 4
has_children: true
---

# Sending event codes

An EEG recording without event codes is a long signal with no landmarks. **Event codes** (triggers, markers) tell you, in the recording itself, exactly when each stimulus appeared and each response was given. Every ERP you compute is an average of epochs cut around these codes, so their timing is your timing.

## The path of a code

```
your experiment  ->  EventExchanger (USB)  ->  8 trigger lines  ->  amplifier  ->  OpenViBE UG  ->  .vmrk file
 (stimulus PC)          EVT-2                    code 1..255        samples them    reads them      S  1 .. S255
```

The code is sampled by the amplifier along with the EEG, so once it reaches the amplifier its position in the data is exact. The only delay you control is the one between the **stimulus appearing on screen** and the **code being sent**. Keep that delay small and constant.

## Guidelines

1. **Send the code right after the display update**, not before it and not at the start of the trial. In OpenSesame: a sketchpad with duration 0, then the trigger item. In Psychtoolbox: right after `Screen('Flip')`.
2. **Use pulses** that last at least **two full samples**, and leave at least two full samples between two codes. How long that is depends on your sampling rate. See [Designing event codes](designing-event-codes.md).
3. **Use codes 1 to 255.** Code 0 means "no event".
4. **Test your codes.** Before your first participant, record a full run and count the codes in the file. See [Checking your event codes](verifying.md).
5. **The photodiode** is useful when timing matters. Every subject-room monitor has one, recorded on an AUX channel: it shows when the stimulus really appeared.

## Pages in this section

| Page | For |
|---|---|
| [Designing event codes](designing-event-codes.md) | Everyone: what to code, how long, how far apart |
| [OpenSesame](opensesame.md) | Experiments built in OpenSesame |
| [MATLAB and Psychtoolbox](matlab-psychtoolbox.md) | Experiments written in MATLAB |
| [Python (pyevt)](python-pyevt.md) | Experiments written in Python, or OpenSesame inline scripts |
| [EEG and EyeLink](eeg-and-eyelink.md) | Combined EEG and eye tracking in H-184 |
| [Checking your event codes](verifying.md) | Everyone, before the first participant |
