---
layout: default
title: Our labs
parent: Lab guide
nav_order: 1
has_children: true
---

# Our labs

The department has four EEG labs in the basement of the Heymans building, and one room for preparing and cleaning caps.

Find each room on RUG Maps: [H-176](https://maps.rug.nl/maps/?to=2211.-176), [H-180](https://maps.rug.nl/maps/?to=2211.-180), [H-184](https://maps.rug.nl/maps/?to=2211.-184), [H-186](https://maps.rug.nl/maps/?to=2211.-186), [H-171](https://maps.rug.nl/maps/?to=2211.-171). There is also a [floor plan of the Heymans basement (PDF)](https://markspan.github.io/maps/2211_Heymansgebouw_kelder.pdf).

| Lab | Amplifier | EEG channels | Extra | Typical use |
|---|---|---|---|---|
| [H-176](h-176.md) | TMSi Refa | 32 | Equipped for BCI research | ERP studies with up to 32 electrodes; brain-computer interfaces |
| [H-180](h-180.md) | TMSi Refa | 64 | Preferred room for neurostimulation | Studies that need 64 electrodes on a Refa; neurostimulation |
| [H-184](h-184.md) | TMSi Refa | 32 | EyeLink eye tracker | EEG with eye tracking, eye tracking alone |
| [H-186](h-186.md) | ANT eego | 64 | | 64-channel studies with waveguard caps plugged straight in |
| [H-171](../eeg/cap-room.md) | | | Sink, two cap dryers | Preparing, washing and disinfecting caps |

---

## What every lab has in common

Every lab consists of two rooms:

<div style="display: flex; gap: 20px; justify-content: center; flex-wrap: wrap;">
  <figure style="margin: 0; text-align: center;">
    <img src="../../assets/images/lab-guide/researcher-room.jpg" alt="Researcher room: two PCs with monitors, cap stands, patch panel and a window into the subject room" width="360">
    <figcaption><em>A researcher room: stimulus and acquisition PC, window into the cabin</em></figcaption>
  </figure>
  <figure style="margin: 0; text-align: center;">
    <img src="../../assets/images/lab-guide/subject-room.jpg" alt="Subject room: table with monitor, speakers, keyboard, mouse and a button box" width="360">
    <figcaption><em>A subject room: monitor, speakers, keyboard, mouse, button box</em></figcaption>
  </figure>
</div>


- the **subject room**: a sound-muffled cabin with the participant's chair, the EEG amplifier, the stimulus monitor and the response devices;
- the **researcher room**: two PCs and their monitors, where you run the experiment and watch the recording.

| Part | What it is | Read more |
|---|---|---|
| Stimulus PC | Runs the experiment: OpenSesame, MATLAB with Psychtoolbox, Python | [PCs and displays](../infrastructure/pcs-and-displays.md) |
| Acquisition PC | Records the EEG with OpenViBE UG. Connected only to the amplifier, its monitors and the internet | [Recording with OpenViBE](../eeg/recording-with-openvibe.md) |
| EventExchanger (EVT-2) | USB box that turns event codes from the stimulus PC into trigger lines on the amplifier | [EventExchanger](../infrastructure/event-exchanger.md) |
| DVI splitter | ATEN VS172: sends the stimulus display (and audio) to the monitors in both rooms |
| Subject-room monitor | One monitor; its input selector switches between the stimulus PC and the acquisition PC | [PCs and displays](../infrastructure/pcs-and-displays.md) |
| Monitors | iiyama ProLite G2773HS, 27 inch, 1920 x 1080, 120 Hz |
| Photodiode | On the subject-room monitor, recorded on an AUX channel of the amplifier |  [PCs and displays](../infrastructure/pcs-and-displays.md) |
| Response devices | Keyboard, mouse, RSP-12x button boxes on the stimulus PC |
| Audio | Speakers in the subject room, Behringer UM2 USB audio interface (the stimulus PC's default sound device) |
| Camera | USB camera in the subject room, shown on a researcher-room PC of your choice; no sound. Point it at the participant to keep an eye on them |
| Patch panel | Feeds cables (video, USB, network, BNC, power) through the wall between the rooms | [Response devices](../infrastructure/response-devices.md) |
| Software | OpenViBE UG, Charmeleon, OpenSesame, MATLAB, Psychtoolbox | [How a lab is wired](../infrastructure/index.md) |

Because the labs are the same, an experiment that runs in one lab runs in the others. What differs is the amplifier, the number of channels, and the eye tracker in H-184.

---

## Choosing a lab

- **How many electrodes do you need?** 32 channels: H-176 or H-184. 64 channels: H-180 or H-186.
- **Do you need eye tracking?** Only H-184 has an eye tracker.
- **Brain-computer interface?** Use H-176.
- **Neurostimulation?** Use H-180, and tell `lab-spaces-bss@rug.nl` at least two weeks before your pilot: the room has to be equipped first.
- **Which cap do you want to use?** On the eego in H-186 a waveguard cap plugs straight in, and the cap fixes which electrode is on which channel. On a Refa the cap is cabled to a head box, so the [montage](../eeg/montages.md) must match the cabling. See [Choosing a cap](../eeg/choosing-a-cap.md).
- **Do you need extra channels (EOG, ECG, EMG, GSR)?** Every amplifier has bipolar (BIP) inputs; the Refa also has auxiliary (AUX) inputs. See [Montages](../eeg/montages.md).
- **Stay in one lab for the whole study.** Amplifiers differ in noise, sampling rate and reference. Do not mix labs within a study unless you have checked that this does not matter for your analysis.

## Booking a lab

1. **Book the lab** in the [lab booking calendars](https://rug-gmw.github.io/E-department-research-wiki/research-workflow/lab-booking/).
2. **Always e-mail the lab managers and the lab administration** when you book:
   - lab managers: `lab-manager-bss@rug.nl`
   - lab administration: `lab-spaces-bss@rug.nl`

   Tell them:
   - **which lab** you booked;
   - **which disposables** you will use (gel, syringes, needles, stickers, cotton pads, and how many);
   - **how long your experiment will run in total** (the whole data collection period, not one session).

The labs are only accessible during office hours.
