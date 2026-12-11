---
layout: default
title: EEG and EyeLink
parent: Sending event codes
grand_parent: Lab guide
nav_order: 5
---

# EEG and EyeLink (H-184)

In H-184 you record two data streams at once: the EEG on the acquisition PC, and the eye data in an **EDF** file on the EyeLink PC (OpenSesame copies the EDF to the stimulus PC at the end of the experiment). They have separate clocks. To combine them, every important event must appear in **both** files, so they can be aligned afterwards.

## The principle

At every event, do two things right after each other:

1. send the event code to the amplifier, through the EventExchanger;
2. send a message with the same code to the EyeLink, which writes it into the EDF with its own time stamp.

Afterwards, a toolbox matches the shared events and maps the eye data onto the EEG time line. The **EYE-EEG toolbox** for EEGLAB (Dimigen et al., 2011) does exactly this, and adds the gaze channels to your EEG data set.

## In OpenSesame with PyGaze

OpenSesame talks to the EyeLink through **PyGaze**. Start the experiment with a `pygaze_init` item (tracker type: EyeLink), calibrate, and use `pygaze_start_recording` / `pygaze_stop_recording` around each trial.

For the events, use one inline script that sends both:

```python
# run phase, right after the stimulus is shown
code = var.code                        # `code`: variable in the surrounding loop
evt.pulse_lines(code, 10)              # to the EEG (see the OpenSesame page)
eyetracker.log(f'TRIGGER {code}')      # to the EDF, as a message
```

With an EyeLink, `eyetracker.log()` writes the message into the EDF file. Use one fixed format, such as `TRIGGER 12`, for every message that should be used for alignment: the toolbox will look for that keyword.

> **TODO:** the evt_trigger plugin and pygaze_log items can do the same without code; is a template experiment for H-184 available?

## Good practice

- **Send a synchronisation code at the start and at the end** of every block (for example 100 and 101). The alignment is most precise when the shared events cover the whole recording.
- **Start both recordings before the first event**, and stop them after the last.
- **Calibrate after cap preparation**, and recalibrate or drift-correct after each break.
- **One EDF per session.** EyeLink file names are limited to 8 characters (letters, digits, underscore). Plan a short naming scheme, for example `S012B1`.
- **Check the alignment** in the first pilot: the toolbox reports how well the events match.

The EyeLink PC does **not** receive event codes by itself: only what your experiment sends to it ends up in the EDF. So program every alignment event twice, to the EEG and to the EyeLink. The EyeLink 1000 records at **1000 Hz**, so the eye data has 1 ms resolution.

## Further reading

- [Eye-tracking manual on this wiki](https://rug-gmw.github.io/E-department-research-wiki/tools-and-methods/methods/eyetracking.html)
- [OpenSesame manual: PyGaze](https://osdoc.cogsci.nl/4.1/manual/eyetracking/pygaze)
- [OpenSesame manual: EyeLink](https://osdoc.cogsci.nl/4.1/manual/eyetracking/eyelink)
- Dimigen, O., Sommer, W., Hohlfeld, A., Jacobs, A. M., & Kliegl, R. (2011). Coregistration of eye movements and EEG in natural reading: Analyses and review. *Journal of Experimental Psychology: General, 140*(4), 552-572. [https://doi.org/10.1037/a0023885](https://doi.org/10.1037/a0023885)
