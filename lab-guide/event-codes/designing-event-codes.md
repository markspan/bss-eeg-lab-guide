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

The code does not need to carry everything. The trial number, the exact stimulus file and the reaction time belong in your **behavioural log**. You link the two afterwards by the order of the events, so keep that order identical in both.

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

OpenViBE UG accepts a code once its value has been stable for **two samples**. So:

**A pulse must last at least two full samples**: at least 2000 / *sampling rate* ms.

| Sampling rate | One sample | Minimum pulse (two samples) |
|---|---|---|
| 256 Hz | 3.9 ms | 7.8 ms |
| 500 Hz | 2.0 ms | 4.0 ms |
| 512 Hz | 1.95 ms | 3.9 ms |
| 1000 Hz | 1.0 ms | 2.0 ms |
| 2048 Hz | 0.49 ms | 1.0 ms |

The EVT-2 sets pulse durations in whole milliseconds, so round up, and add a margin: the amplifier's sample clock and the EVT-2's millisecond clock are not in step, so a pulse of exactly two samples can be caught on only one. A common choice is **10 ms**, which is more than two samples at every rate in this table.

## How far apart codes must be

A new code is only seen when the lines change to a new non-zero value. With pulses, the lines return to 0 after each code, so:

- **Leave at least two full samples between the end of one pulse and the start of the next**, so the lines are seen at 0 in between. Between two onsets that is the pulse duration plus two samples: with 10 ms pulses at 512 Hz, at least 14 ms. Leave a margin here too.
- **Avoid overlapping codes.** What the EVT-2 does with a second code while the first pulse is still on is **undefined**:
  - **older EVT devices can go into an unknown state, and every code after that is lost**, for the rest of the session;
  - newer EVT devices ignore the second code.

  Either way you lose events. The typical case is a response that comes while the stimulus code is still on the lines. Make sure, in your code, that a new pulse only starts after the previous one has ended plus a safety gap: delay it a little and log the delay, or combine the two events into one code. The `Triggers` class on the [Python (pyevt)](python-pyevt.md) page does this for you.
- **Two identical codes in a row** are only seen as two events if the lines go back to 0 in between, which pulses do for you.

## Pulse or Write?

**Pulse** is the recommended mode. If you use **Write**, the code stays on the lines until you change it: you must clear the lines (write 0) before sending the same code again, and every code you forget to clear hides the next one.

Mixing the two can cause problems. The OpenSesame `evt_trigger` plugin pulses relative to the last written value (it combines them bit by bit), so a code that was written and never cleared changes every later pulse.

**Write 0 at the start of the experiment.** You cannot know in what state the previous user, or a crashed run, left the EventExchanger. Writing 0 before the first code puts every line low, so your first pulse starts from a known state:

| Software | Write 0 at the start |
|---|---|
| OpenSesame plugin | An `evt_trigger` item at the very start of the experiment, output mode **Write output lines**, value **0** |
| OpenSesame inline / Python | `evt.write_lines(0)` (or `evt.clear_lines()`) right after opening the device |
| MATLAB | `EE.SetLines(uint8(0));` right after `EE.Start()` |

Doing the same at the end of the experiment leaves a clean state for the next user.

## Check the codes against the log

At the end of a session, the number of codes in the `.vmrk` file should equal the number of events in your behavioural log. Script that check, and run it after every session. See [Checking your event codes](verifying.md).
