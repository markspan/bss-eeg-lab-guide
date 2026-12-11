---
layout: default
title: Glossary
parent: Lab guide
nav_order: 7
---

# Glossary

| Term | Meaning |
|---|---|
| **Acquisition PC** | The PC that records the EEG. Runs OpenViBE UG and Charmeleon |
| **Acquisition server** | The OpenViBE program that reads the amplifier |
| **Ag/AgCl** | Silver/silver-chloride: the electrode material of our caps; stable and low-noise |
| **AUX channel** | Auxiliary input of a Refa, for sensors such as a respiration belt or a photodiode |
| **BIP channel** | Bipolar input: measures between its own two contacts. Used for EOG, ECG and EMG |
| **BrainVision format** | The file format we record in: `.vhdr` (header), `.vmrk` (markers), `.eeg` (data) |
| **BCI** | Brain-computer interface: EEG processed online and turned into a command or feedback, as in the P300 speller |
| **Bridge** | Gel connecting two neighbouring electrodes, so that they record the same signal |
| **Charmeleon** | Our program for impedance checks and making montages |
| **CMRR** | Common-mode rejection ratio: how well the amplifier removes noise that is the same on all inputs |
| **Designer** | The OpenViBE program that runs scenarios: display and file writing |
| **EDF** | The EyeLink's data file |
| **eego** | ANT Neuro EEG amplifier, in H-186 |
| **EOG** | Electro-oculogram: electrodes around the eyes, to record eye movements and blinks |
| **Epoch** | A piece of EEG cut out around an event code |
| **ERP** | Event-related potential: the average EEG response to an event |
| **Event code** | A number from 1 to 255 that marks a moment in the recording. Also: trigger, marker |
| **EventExchanger, EVT-2** | The USB device that carries event codes from the stimulus PC to the amplifier |
| **EXG channel** | An EEG input of a TMSi Refa |
| **Frame** | One refresh of the monitor: 8.33 ms at 120 Hz |
| **Ground** | The electrode that ties the participant to the amplifier's reference potential, to reduce noise |
| **Head box** | The box with numbered sockets into which a Refa's electrodes are plugged |
| **Impedance** | How well an electrode makes contact with the skin, in kΩ. See [Impedance](eeg/impedance.md) |
| **Montage** | File that says which electrode is on which channel, and where it sits. See [Montages](eeg/montages.md) |
| **OpenViBE UG** | Our version of the OpenViBE recording software |
| **Photodiode** | Light sensor on each subject-room monitor, recorded on an AUX channel: shows when the image really changed |
| **pyevt** | The Python library for EVT devices |
| **Reference** | The point against which the EEG channels are measured |
| **Refa** | TMSi EEG amplifier, in H-176, H-180 and H-184 |
| **RSP-12x** | Our button boxes: many configurations, with 1 to 8 buttons, voice keys or touch buttons |
| **Sampling rate** | How many times per second the amplifier measures each channel, in Hz |
| **Scenario** | A set of connected boxes in OpenViBE Designer |
| **Stimulus PC** | The PC that runs the experiment |
| **VeraCrypt** | Encryption software on the university workplace: keeps study data in a password-protected container |
| **Unishare** | The university's file-sharing service; the advised route for data off the lab PCs |
| **Waveguard** | ANT Neuro's EEG cap |
