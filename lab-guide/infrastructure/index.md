---
layout: default
title: How a lab is wired
parent: Lab guide
nav_order: 2
has_children: true
---

# How a lab is wired

All four labs share one design. Once you understand one lab, you understand them all.

![Signal flow in a lab](../../assets/images/lab-guide/lab-signal-flow.svg)

## Two PCs, two jobs

Each lab has two PCs in the researcher room, and they are kept apart on purpose.

| | Stimulus PC | Acquisition PC |
|---|---|---|
| Job | Runs the experiment, collects responses, sends event codes | Records the EEG, nothing else |
| Software | OpenSesame, MATLAB with Psychtoolbox, Python, pyevt | OpenViBE UG (acquisition server and Designer), Charmeleon |
| Connected to | EventExchanger, DVI splitter, keyboard, mouse, button boxes, UM2 audio interface, the lab network | EEG amplifier, its own monitor, a second input of the subject-room monitor, the internet |
| Monitors | One in the researcher room and the subject-room monitor, showing the same image | One in the researcher room; the subject-room monitor when its input selector is set to it |

Why two PCs? An experiment that draws stimuli at 120 Hz and a recording that must not lose a single sample both want the computer's full attention. On separate PCs, a heavy stimulus cannot make the recording drop samples, and a busy recording cannot make a stimulus late.

## How an event gets into your EEG file

1. Your experiment shows a stimulus on the stimulus PC.
2. Right after the display has updated, the experiment tells the EventExchanger to put a code (1 to 255) on its eight output lines for a few milliseconds.
3. The EventExchanger's output cable goes to the amplifier's trigger input. The amplifier samples those lines together with the EEG, so the code lands on the exact sample where it arrived.
4. OpenViBE UG reads the code from the amplifier's trigger channel and writes it into the BrainVision marker file as `S  1` to `S255`.

Because the code travels as a hardware signal into the amplifier, its timing in the recording does not depend on the acquisition PC or the network. What remains is the delay between the display update and the code, which you control in your experiment. See [Sending event codes](../event-codes/index.md).

## Pages in this section

- [PCs and displays](pcs-and-displays.md): the stimulus PC, the acquisition PC, the 120 Hz monitors and the DVI splitter.
- [EventExchanger (EVT-2)](event-exchanger.md): the box that carries event codes to the amplifier.
- [Response devices](response-devices.md): keyboard, mouse and RSP button boxes.
- [Lab network and data](network-and-data.md): why lab PCs are unprotected, and how your data gets off them.
- [Encrypted storage (VeraCrypt)](encrypted-storage.md): keeping data safe while the study runs.
