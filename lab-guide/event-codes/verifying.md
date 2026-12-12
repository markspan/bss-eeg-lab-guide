---
layout: default
title: Checking your event codes
parent: Sending event codes
grand_parent: Lab guide
nav_order: 6
---

# Checking your event codes

We recommend doing this **before your first participant**, and again whenever you change the experiment. It takes about half an hour, and it catches problems that would otherwise only show up during analysis.

## 1. Do all codes arrive?

1. Book the lab for a test session.
2. Start a recording as usual (with an amplifier connected; a participant is not needed, the codes arrive anyway).
3. Run the complete experiment, or a shortened version with all conditions.
4. Count the codes in the `.vmrk` file and compare them with your behavioural log.

```python
"""check_codes.py: compare event codes in a recording with the behavioural log."""
import collections
import sys

import mne
import pandas as pd


def codes_in_recording(vhdr_path: str) -> list[int]:
    """Return the event codes in a BrainVision recording, in order."""
    raw = mne.io.read_raw_brainvision(vhdr_path, preload=False, verbose='error')
    # Annotations are named 'Stimulus/S 12'; keep the number.
    return [int(d.split('S')[-1]) for d in raw.annotations.description
            if d.startswith('Stimulus/')]


def main(vhdr_path: str, log_path: str, code_column: str) -> None:
    eeg = codes_in_recording(vhdr_path)
    log = pd.read_csv(log_path)[code_column].astype(int).tolist()

    print(f'Recording: {len(eeg)} codes, log: {len(log)} codes')
    print('Per code (recording / log):')
    n_eeg, n_log = collections.Counter(eeg), collections.Counter(log)
    for code in sorted(set(n_eeg) | set(n_log)):
        flag = '' if n_eeg[code] == n_log[code] else '   <-- differs'
        print(f'  {code:3d}: {n_eeg[code]:5d} / {n_log[code]:5d}{flag}')
    if eeg != log:
        print('The sequences differ: check the order and missing codes.')


if __name__ == '__main__':
    main(*sys.argv[1:4])   # check_codes.py rec.vhdr log.csv code
```

If your log has several code columns (stimulus and response), combine them in order of time before comparing.

## 2. Are the intervals right?

The time between codes in the recording should match what your experiment intended. Compute the intervals between successive codes in the `.vmrk` (sample number divided by the sampling rate) and compare them with the durations you programmed. Look at the spread: intervals that vary by more than a frame (8.33 ms) point at dropped frames or a busy PC.

## 3. Does the code match the screen? (photodiode)

Software can only send the code after it asked for the display update. The **photodiode** tells you when the image really appeared.

**Every subject-room monitor has a photodiode attached**, and its signal is recorded on one of the amplifier's **auxiliary (AUX) channels**. It sits in the **top-left corner** of the screen and reacts to the brightness of that spot. To use it:

1. **Draw a white patch in the top-left corner, under the photodiode**, together with every stimulus whose timing matters, and a black patch otherwise. The patch must be under the diode, and big enough to cover it.
2. **Make sure the AUX channel is recorded.** OpenViBE UG only records channels that have a name: the photodiode's AUX channel must be named in your [montage](../eeg/montages.md) (for example `Photo`).
3. **Compare the photodiode's onset with the event code**, over many trials. The mean difference is your delay; its spread is your jitter.
4. **Or epoch on the photodiode itself.** Detect the onsets in the AUX channel (a threshold crossing) and use those as your event times, with the event code telling you *which* event it was. This removes the display delay from your data altogether.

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

**Which AUX channel?** Look at the amplifier: the photodiode's cable is plugged into one of its AUX inputs. **Where on the screen?** Look at the monitor: draw your patch under the diode, and check in a test recording that the channel responds.

## Common causes of missing or wrong codes

| Symptom | Likely cause |
|---|---|
| No codes at all | Plugin in DUMMY mode (EventExchanger not found), cable to the amplifier loose, wrong trigger channel in the acquisition server |
| Some codes missing | Codes sent too close together, or two at the same moment; pulses too short |
| Wrong values | Write and Pulse mixed, so a code was combined with an earlier one; lines not cleared at the start |
| Codes, but shifted in time | Code sent before the flip, or at the start of the trial instead of at stimulus onset |
