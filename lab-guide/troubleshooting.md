---
layout: default
title: Troubleshooting
parent: Lab guide
nav_order: 6
---

# Troubleshooting

Start at the symptom. If the fix is not here, or the problem is in the hardware, contact lab support: their details are on screen in every lab. Please leave opening equipment and changing cables to lab support.

## Event codes

| Symptom | Check |
|---|---|
| No codes in the signal display | Look at the EVT-2's output LEDs: do they flash when a code is sent? If yes, check the cable to the amplifier and the trigger channel. If no: is the EventExchanger connected and found (OpenSesame plugin not in DUMMY mode)? Is the trigger channel in the acquisition server empty (automatic)? Is the scenario playing? |
| Some codes missing | Are codes sent too close together, or overlapping (a response during a stimulus pulse)? Newer EVT devices drop the second code. Do pulses last at least two full samples at your sampling rate? See [Designing event codes](event-codes/designing-event-codes.md) |
| All codes missing from some moment on | Overlapping pulses can put an older EVT device in an unknown state. Reset the EVT-2 (unplug and replug it, then restart the experiment), and fix the overlap in your code |
| Codes have the wrong value | Were Write and Pulse modes mixed? Are the lines cleared at the start? |
| Codes in the display, not in the file | Only codes 1 to 255 from the hardware are written by the BrainVision writer (UG). Was the writer recording (red REC)? |

## Signal

| Symptom | Check |
|---|---|
| One channel flat or `Inf` in Charmeleon | Electrode without contact, or not connected. On a Refa: is the montage right for this cabling? |
| Many channels noisy, 50 Hz everywhere | Reference or ground: check them first. Then look for large differences between impedances. See [Impedance](eeg/impedance.md) |
| Two channels look identical | Gel bridge between neighbouring electrodes. Clean and re-gel |
| Slow drifts | High impedance, or sweating: a warm room or a nervous participant. Ventilate, give it time |
| Bursts of high-frequency noise | Muscle tension: jaw, neck, forehead. Ask the participant to relax, check the chair and chin rest |
| Large slow waves at the front | Eye movements and blinks. Expected; that is what the EOG channels are for |

## Software

| Symptom | Check |
|---|---|
| Acquisition server: note is orange | Read it. Electrodes without a channel, a montage for another amplifier, or a montage file that has moved |
| Acquisition server: note is red, Play does not start | The montage cannot be used, or the driver cannot open the amplifier. The note says why |
| eego: channel list cannot be read | Charmeleon still holds the amplifier. Close Charmeleon, then open the driver settings again |
| "Port in use" when starting the acquisition server | Another acquisition server is already running. Close it |
| Lost samples climb during the recording | The acquisition PC is busy. Close other programs, and avoid copying files during a recording |
| OpenSesame: `NameError: name '...' is not defined` in an inline script's Run tab | The object is created nowhere before it is used. Build it in the Prepare tab of the same inline_script, or in an earlier item. See [OpenSesame](event-codes/opensesame.md) |
| Where are the error messages? | `%APPDATA%\OpenVIBE-4.0\log\` on the acquisition PC |

## Display and timing

| Symptom | Check |
|---|---|
| Participant sees OpenViBE or Charmeleon instead of the experiment | The subject-room monitor is on the acquisition PC's input. Switch its input selector back to the stimulus PC (usually the DVI input) |
| H-184: EyeLink PC says "no eyelink camera found" | The camera's power is not connected. The camera has no switch: plug in its power |
| Refresh rate reported far from 120 Hz | The display chain changed: splitter, cable, monitor setting. Report it, do not collect data |
| Photodiode channel missing from the file | It is only recorded when the montage names its AUX channel. See [Montages](eeg/montages.md) |
| Photodiode channel flat | No white patch drawn under the diode, or the patch is in the wrong place |
| Stimulus durations vary by a frame | Durations not planned in frames, or a busy stimulus PC. See [PCs and displays](infrastructure/pcs-and-displays.md) |
| Psychtoolbox sync failure | Skipping the sync tests hides the problem rather than solving it. Report it |

## Data

| Symptom | Check |
|---|---|
| USB stick does not work | By design. Transfer data over the network, preferably with Unishare. See [Lab network and data](infrastructure/network-and-data.md) |
| Cannot find the recording | Default folder: `Documents\data` on the acquisition PC; the full path is in the Designer log when recording starts |
