---
layout: default
title: Lab guide
nav_order: 3
has_children: true
---

# Lab guide

This guide describes how the EEG and eye-tracking labs of the department are built, and how we want them to be used. Read the overview on this page first. Every topic below has its own page that goes into depth.

![How a lab is wired](../assets/images/lab-guide/lab-signal-flow.svg)

---

## The labs at a glance

| Lab | EEG amplifier | EEG channels | Eye tracker | Booking |
|---|---|---|---|---|
| [H-176](our-labs/h-176.md) | TMSi Refa, BCI | 32 | none | [Book a lab](https://rug-gmw.github.io/E-department-research-wiki/research-workflow/lab-booking/) |
| [H-180](our-labs/h-180.md) | TMSi Refa, neurostimulation | 64 | none | [Book a lab](https://rug-gmw.github.io/E-department-research-wiki/research-workflow/lab-booking/) |
| [H-184](our-labs/h-184.md) | TMSi Refa | 32 | EyeLink | [Book a lab](https://rug-gmw.github.io/E-department-research-wiki/research-workflow/lab-booking/) |
| [H-186](our-labs/h-186.md) | ANT eego | 64 | none | [Book a lab](https://rug-gmw.github.io/E-department-research-wiki/research-workflow/lab-booking/) |
| [H-171](eeg/cap-room.md) | Cap preparation and cleaning room | | | |

All four labs are built the same way: a sound-muffled **subject room** and a **researcher room** with two computers. They all record with our modified version of OpenViBE ([OpenViBE UG](eeg/recording-with-openvibe.md)), and they all send event codes through an [EventExchanger (EVT-2)](infrastructure/event-exchanger.md).

---

## How every lab works, in one paragraph

The **stimulus PC** runs your experiment (OpenSesame, MATLAB with Psychtoolbox, or Python). Its display goes through a DVI splitter to two identical 120 Hz monitors: one in the researcher room and one in the subject room, so you always see exactly what the participant sees. At every moment that matters, the experiment sends an **event code** (a number from 1 to 255) through the EventExchanger to the EEG amplifier, where it is written into the recording next to the EEG. The **acquisition PC** does nothing but record: it is connected to the amplifier and to its own monitor in the researcher room. The subject-room monitor has one more input, from the acquisition PC: its input selector chooses which PC the participant sees. The participant responds with a keyboard, mouse or button box, all connected to the stimulus PC.

Read more in [How a lab is wired](infrastructure/index.md).

---

## How we use the labs

These agreements hold in every lab. They protect participants, data and equipment, and they make the labs work for everyone who uses them.

1. **Data should not stay on a lab PC.** Anyone can delete files there, at any time, lab PCs are never backed up, and they have no login, no virus scanner and sit on a separate lab network. We ask you to transfer your data over the network (Unishare is advised) at the end of every session, or at least every day you record, to delete it from the lab PC, and to keep it on an encrypted drive while the study runs. See [Lab network and data](infrastructure/network-and-data.md).
2. **USB sticks and drives do not work** on lab PCs. This is intentional, to keep the lab network safe.
3. **Booking.** Book in the calendar, and send an e-mail to the lab managers and the lab administration. See [Booking a lab](our-labs/index.md).
4. **Test before you collect data.** Run your experiment in the lab, with the amplifier connected, and check that every event code arrives in the recording, before you invite participants. See [Checking your event codes](event-codes/verifying.md).
5. **Keep the lab setup as it is.** Cables, the amplifier's position and the display settings (resolution, refresh rate) are set up for all users; if your study needs something different, please ask lab support. Software can be upgraded by anyone, so it helps to check the versions on the PC and write them down. We recommend running OpenSesame from your own copy ([PCs and displays](infrastructure/pcs-and-displays.md)).
6. **Clean the cap on the same day.** Caps are washed and disinfected in [H-171](eeg/cap-room.md) directly after the session.
7. **Leave the lab the way you would want to find it.** PCs tidy, cables tidy, gel and syringes back, waste in the bin. You are allowed to clean up other people's mess. **Bins are only emptied in the hallway:** if a bin in the lab is full, empty it into a bin in the hallway.
8. **Report problems** to lab support, also small ones, so they can be fixed for the next user. The same goes for supplies: please ask for restocking before something runs out.

**Lab support:** the contact details are shown on screen in every lab.

**Opening hours:** the labs are only accessible during office hours. Plan your sessions, including cap preparation and cleaning, within them.

---

## Where to start

| If you are... | Read |
|---|---|
| new to EEG | [EEG in our labs](eeg/index.md), then [Impedance](eeg/impedance.md) |
| programming an experiment | [Sending event codes](event-codes/index.md) and the page for your software |
| preparing your first session | [Session checklists](session-checklists.md) |
| combining EEG and eye tracking | [H-184](our-labs/h-184.md) and [EEG and EyeLink](event-codes/eeg-and-eyelink.md) |
| stuck | [Troubleshooting](troubleshooting.md) |
| unsure what a word means | [Glossary](glossary.md) |

---

## Sections in this guide

- [Our labs](our-labs/index.md): what is in each lab, and what each one is good for.
- [How a lab is wired](infrastructure/index.md): PCs, displays, EventExchanger, response devices, network and data.
- [EEG in our labs](eeg/index.md): choosing a cap, montages, impedance, recording, cleaning.
- [Sending event codes](event-codes/index.md): designing codes, OpenSesame, MATLAB, Python, EEG with EyeLink, checking timing.
- [Session checklists](session-checklists.md): before, during and after a session.
- [Troubleshooting](troubleshooting.md): common problems and their causes.
- [Technical notes](technical-notes.md): background and details for specialised setups.
- [Glossary](glossary.md).
