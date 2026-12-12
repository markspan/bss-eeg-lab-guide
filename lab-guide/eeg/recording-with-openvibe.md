---
layout: default
title: Recording with OpenViBE
parent: EEG in our labs
grand_parent: Lab guide
nav_order: 5
---

# Recording with OpenViBE

All labs record with **OpenViBE UG**: our modified version of OpenViBE 4.0 ([github.com/markspan/openvibe-ug](https://github.com/markspan/openvibe-ug)). It adds drivers for the TMSi Refa and the eego, montages and impedance checks through Charmeleon, exact trigger timing, and a BrainVision file writer whose files open directly in EEGLAB, MNE, FieldTrip and BrainVision Analyzer.

## Two programs

| Program | What it does |
|---|---|
| **Acquisition server** | Talks to the amplifier: reads the EEG and the trigger lines, and serves them to Designer |
| **Designer** | Runs a *scenario*: a set of connected boxes that show the signal and write it to a file |

## Recording, step by step

1. **Start the acquisition server.**
2. **Choose the driver:** *TMSi* (Refa labs) or *eego* (H-186). Open its settings.
   - **Montage:** the montage for your cap (see [Montages](montages.md)). Check the note under the settings: blue is fine.
   - **Sampling rate:** chosen by you; the TMSi driver starts at 512 Hz. Keeping it the same for every participant is recommended. Some considerations:
     - at least four to five times the highest frequency you want to analyse (512 Hz is generally sufficient for ERPs and for frequencies up to about 100 Hz);
     - higher if you need fine timing or high frequencies (EMG, high gamma);
     - remember that event-code pulses must last at least two samples (see [Designing event codes](../event-codes/designing-event-codes.md)).
   - **Trigger channel** (TMSi): leave empty, so the first digital channel is used.
3. **Check impedances** with the impedance button, which opens [Charmeleon](impedance.md).
4. Press **Connect**, then **Play**. The server now shows the amplifier's buffer level and lost samples. Lost samples should stay at 0.
5. **Start Designer** and open **your own recording scenario** (see Your recording scenario, below).
6. **Check the file settings** of the *BrainVision Format file writer (UG)* box: the output directory (default `Documents\data`) and the file name. Give the file your participant code.
7. **Play the scenario.** A small window at the top left shows the run time; a red **REC** means the writer is writing. The impedances are measured once at the start (the signal pauses for about 4 seconds).
8. **Start your experiment** on the stimulus PC. Watch the signal display: event codes appear as coloured flags with their value.
9. **At the end**, stop your experiment first, then stop the scenario in Designer, then the acquisition server.
10. **Check and move your data** (see [Lab network and data](../infrastructure/network-and-data.md)).

## Your recording scenario

There is no standard scenario on the lab PCs: researchers make their own, once, before the pilot. That way you know what it does, and you can archive it with your data, like your [personal OpenSesame](../event-codes/opensesame.md).

A minimal recording scenario has three boxes:

| Box | Where in Designer | What it does |
|---|---|---|
| **Acquisition client** | *Acquisition and network IO* | Receives the EEG, the event codes and the electrode positions from the acquisition server (port 8088) |
| **Signal display** | *Visualization* | Shows the EEG with the event codes as coloured flags |
| **BrainVision Format file writer (UG)** | *File reading and writing / BrainVision Format* | Writes the `.vhdr`, `.vmrk` and `.eeg` files |

Connect them like this:

```
Acquisition client                     BrainVision Format file writer (UG)
  Signal stream          ───────────>    Signal
  Stimulations           ───────────>    Stimulations
  Channel localisation   ───────────>    Channel localisation
        │
        └── Signal stream and Stimulations ──> Signal display
```

- Use the **(UG)** writer, not the *(Gipsa)* one: only the UG writer writes event codes as `S  1` to `S255`, measures the impedances at the start and stores the electrode positions.
- Set the writer's **output directory** and **file name** (see the next steps), and save the scenario in your project folder.
- Add more boxes if your study needs them, for example **LSL display (UG)** and **LSL XDF writer (UG)** to record other LSL streams alongside the EEG.

## What you get

| File | Contains |
|---|---|
| `.vhdr` | Header: channel names, sampling rate, impedances, electrode positions (from the montage; not yet verified, see [Montages](montages.md)), the OpenViBE version |
| `.vmrk` | Markers: every event code, as `S  1` to `S255`, on its own sample |
| `.eeg` | The signal, 32-bit float, in microvolt |

Only **hardware triggers** (the codes from the EventExchanger) are written to the `.vmrk`. OpenViBE's own internal markers are left out.

Load the files with:

```python
# MNE (Python)
import mne
raw = mne.io.read_raw_brainvision("sub-012.vhdr", preload=True)
events, event_id = mne.events_from_annotations(raw)
```

```matlab
% EEGLAB (MATLAB), with the bva-io plugin
EEG = pop_loadbv(pwd, 'sub-012.vhdr');
```

## How the timing is handled

- Every sample gets its own time stamp, and every trigger lands on the sample where the amplifier saw it.
- A code counts once it has been stable for **two samples**. This filters out the brief in-between values while the lines switch. It also means your pulse must last at least two samples. See [Designing event codes](../event-codes/designing-event-codes.md).
- A code is sent when the trigger value **changes to a non-zero value**. A return to 0 is not an event.

## When something goes wrong

- **Logs:** OpenViBE writes its output to `%APPDATA%\OpenVIBE-4.0\log\`, and shows driver errors under the driver settings.
- **"Port in use":** a second acquisition server is already running. Close it.
- See also [Troubleshooting](../troubleshooting.md).

## Further reading

- [OpenViBE UG: differences from upstream](https://github.com/markspan/openvibe-ug/blob/main/UG.md): every change, with its consequences.
- [OpenViBE documentation](http://openvibe.inria.fr/)
