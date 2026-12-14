---
layout: default
title: Technical notes
parent: Lab guide
nav_order: 7
---

# Technical notes

Background and details that most users do not need for a standard study, collected in one place. The other pages link here where a topic comes up.

- [How OpenViBE UG handles trigger timing](#how-openvibe-ug-handles-trigger-timing)
- [Photodiode onsets in your analysis](#photodiode-onsets-in-your-analysis)
- [The 480 Hz setup in H-184](#the-480-hz-setup-in-h-184)

---

## How OpenViBE UG handles trigger timing

- Every sample gets its own time stamp, and every trigger lands on the sample where the amplifier saw it.
- A code counts once it has been stable for **two samples**. This filters out the brief in-between values while the lines switch, and it is why a pulse has to last at least two samples (see [Designing event codes](event-codes/designing-event-codes.md)).
- A code is sent when the trigger value **changes to a non-zero value**. A return to 0 is not an event.
- Only hardware triggers (the codes from the EventExchanger) are written to the `.vmrk` file; OpenViBE's internal markers are left out.

More: [OpenViBE UG: differences from upstream](https://github.com/markspan/openvibe-ug/blob/main/UG.md).

---

## Photodiode onsets in your analysis

The photodiode on the subject monitor shows when the image really changed (see [Checking your event codes](event-codes/verifying.md)). You can use its onsets as event times, with the event code telling you *which* event it was. That removes the display delay from your data.

```python
# Screen onsets from the photodiode channel, matched to the event codes.
import mne
import numpy as np

raw = mne.io.read_raw_brainvision("sub-012.vhdr", preload=True)
diode = raw.get_data(picks="Photo")[0]                 # AUX channel named in the montage
level = (np.percentile(diode, 5) + np.percentile(diode, 95)) / 2
rising = np.flatnonzero((diode[1:] > level) & (diode[:-1] <= level)) + 1

events, _ = mne.events_from_annotations(raw)
for code_sample in events[:, 0]:
    after = rising[rising >= code_sample]
    if after.size:
        delay_ms = (after[0] - code_sample) / raw.info["sfreq"] * 1000
        print(f"code at sample {code_sample}: screen {delay_ms:.1f} ms later")
```

Check the polarity of the signal first: depending on the wiring, a white patch may give a rising or a falling edge. Flip the comparison if it falls.

---

## The 480 Hz setup in H-184

Tested for rapid invisible frequency tagging (RIFT) with EEG by Dimigen, Badea, Simon and Span (2026):

- ASUS PG27AQDP OLED at 480 Hz and 1920 x 1080, over DisplayPort 1.4; variable refresh rate, HDR and display stream compression (DSC) off.
- Ubuntu 24.04 in an X.Org session (Wayland off), AMD RX6600 graphics card, Psychtoolbox under MATLAB.
- After each login, click the Ubuntu notification area once; otherwise Psychtoolbox cannot page-flip ([Psychtoolbox forum](https://psychtoolbox.discourse.group/t/no-pageflipping-on-ubuntu-24-04-lts-with-ubuntu-gnome-desktop-gui/5459/2)).
- Result: about 1 in 28,000 frames dropped, single frames only.

For the general limitations of 240 Hz and 480 Hz monitors, see [PCs and displays](infrastructure/pcs-and-displays.md).

Dimigen, O., Badea, I., Simon, I., & Span, M. M. (2026). Rapid invisible frequency tagging (RIFT) with a consumer monitor: A proof-of-concept. *Journal of Neuroscience Methods, 428*, 110660. [https://doi.org/10.1016/j.jneumeth.2025.110660](https://doi.org/10.1016/j.jneumeth.2025.110660)
