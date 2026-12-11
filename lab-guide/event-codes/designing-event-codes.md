---
layout: default
title: Designing event codes
parent: Sending event codes
grand_parent: Lab guide
nav_order: 1
---

# Designing event codes

Decide on your codes before you program the experiment, and write them down in a **code book**: a table that every analysis script, and every colleague, can read.

## What to code

Send a code for every moment you may want to epoch on, or check afterwards:

- stimulus onsets (one code per condition you want to separate);
- responses (one code per response type, or per correct/incorrect);
- the start and end of blocks and of the experiment;
- feedback, cues, masks: anything that appears on screen and could evoke a response in the EEG.

Do not try to put everything into the code. The trial number, the exact stimulus file and the reaction time belong in your **behavioural log**. You link the two afterwards by the order of the events, so keep that order identical in both.

## An example code book

| Code | Event |
|---|---|
| 1 | Fixation cross |
| 11, 12, 13, 14 | Target, conditions A, B, C, D |
| 21, 22 | Response, correct / incorrect |
| 31 | Feedback |
| 100 | Start of block |
| 101 | End of block |
| 254 | Start of experiment |
| 255 | End of experiment |

Grouping codes by tens (stimuli 10s, responses 20s) makes the `.vmrk` file readable by eye and lets you select a family of events with one rule.

## How long a pulse should be

OpenViBE UG accepts a code once its value has been stable for **two samples**. At 512 Hz a sample lasts 1.95 ms, so a code must last at least 4 ms; at 2048 Hz, at least 1 ms.

**Use 10 ms.** That is safe at every sampling rate in our labs, and short enough not to get in the way.

## How far apart codes must be

A new code is only seen when the lines change to a new non-zero value. With pulses, the lines return to 0 after each code, so:

- **Leave at least the pulse duration plus two samples between two codes**: with 10 ms pulses at 512 Hz, at least 15 ms between onsets. Give it 20 ms to be safe.
- **Never let two codes overlap.** What the EVT-2 does with a second code while the first pulse is still on is **undefined**:
  - **older EVT devices can go into an unknown state, and every code after that is lost**, for the rest of the session;
  - newer EVT devices ignore the second code.

  Either way you lose events. The typical case is a response that comes while the stimulus code is still on the lines. Make sure, in your code, that a new pulse only starts after the previous one has ended plus a safety gap: delay it a little and log the delay, or combine the two events into one code. The `Triggers` class on the [Python (pyevt)](python-pyevt.md) page does this for you.
- **Two identical codes in a row** are only seen as two events if the lines go back to 0 in between, which pulses do for you.

## Pulse or Write?

Use **Pulse**. If you use **Write**, the code stays on the lines until you change it: you must clear the lines (write 0) before sending the same code again, and every code you forget to clear hides the next one.

Do not mix the two. The OpenSesame `evt_trigger` plugin pulses relative to the last written value (it combines them bit by bit), so a code that was written and never cleared changes every later pulse.

## Check the codes against the log

At the end of a session, the number of codes in the `.vmrk` file should equal the number of events in your behavioural log. Script that check, and run it after every session. See [Checking your event codes](verifying.md).
