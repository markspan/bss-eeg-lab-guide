---
layout: default
title: Lab network and data
parent: How a lab is wired
grand_parent: Lab guide
nav_order: 4
---

# Lab network and data

## The short version

**Data should not stay on a lab PC.** At the end of every session, transfer it over the network to your own computer (**Unishare** is the advised route), check that the copy is complete, and only then remove it from the lab PC. While the study runs, keep it on an **encrypted drive**.

## Why

Lab PCs are built for timing, not for security:

- there is **no login**: anyone in the room can open any file;
- they run **no virus scanner**, because a scanner that wakes up during a session ruins its timing;
- they are on a **separate lab network**, designed for the labs and kept apart from the university network.

That makes them suitable for running experiments, but not for storing data. EEG and behavioural data are personal data under the GDPR, and a file with personal data left on a lab PC can be read by anyone who uses it.

## USB storage does not work

USB sticks and external drives are blocked on all lab PCs. This keeps malware out of an unprotected network, and stops data from leaving on a stick that gets lost. This is intentional, not a fault.

Other USB devices (button boxes, the EventExchanger, keyboards) work as usual.

## Getting your experiment onto the stimulus PC

The same way your data leaves: over the network, preferably with **Unishare**. Put your experiment (and your [personal OpenSesame](../event-codes/opensesame.md)) in your Unishare folder, and download it on the stimulus PC.

## Getting your data off

You produce data on both PCs:

| PC | Files |
|---|---|
| Acquisition PC | BrainVision recording: `.vhdr`, `.vmrk` and `.eeg`, by default in `Documents\data` |
| Stimulus PC | Behavioural log from OpenSesame (`.csv`) or MATLAB (`.mat`, `.csv`); EyeLink `.edf` files in H-184 |

**Transfer your data over the network to your own computer, at the end of every session.**

| Route | Use it? |
|---|---|
| **Unishare** | **Yes: the advised method.** The university's own file-sharing service |
| OneDrive | Works, with your **university** account |
| Google Drive | Works, with your **university** account |
| Private cloud accounts (personal OneDrive, Google, Dropbox, iCloud) | **No.** Research data with personal data does not go to a private account |
| USB stick or drive | Does not work on lab PCs |
| E-mail | **No.** Research data is not sent by e-mail, also not to yourself |

Unishare is advised because the data stays on university-managed storage, under the university's agreements for personal data.

### Step by step

1. **Stop the recording** and close the experiment, so all files are written and closed.
2. **Upload the files from both PCs** to your Unishare folder, in a browser on the lab PC.
3. **Check the upload**: the same number of files, the same sizes, and the recording opens on your own computer.
4. **Delete the files from the lab PC**, and empty the recycle bin.
5. **Log out** of Unishare (or OneDrive, or Google Drive) in the browser, and close it. That way the next person in the lab does not find your account open.

## Files on lab PCs are not safe

**Anyone can delete files on a lab PC, at any time.** Lab PCs are cleaned up without notice, and other users have full access. You cannot count on a recording still being there the next day.

- **Transfer your data at the end of every session**, and at the very least **every day** you record. Copying "later" tends to be forgotten.
- **A lab PC folder is not a place to keep your study's data**; yesterday's files may no longer be there.
- **Lab PCs are never backed up.** A file that is deleted from a lab PC cannot be recovered.

## While the study is running: encrypted storage

Between the session and the end of the study, keep the data in an **encrypted VeraCrypt container**, preferably on your Y drive so that it is backed up. How to make and use one: [Encrypted storage (VeraCrypt)](encrypted-storage.md).

- Store raw data, behavioural logs and the key between participant codes and names in the container, rather than in an ordinary folder.
- **Keep the key file (participant code to name) apart from the data**, and only as long as you need it.
- Avoid portable drives for personal data. If you do use one, encrypt it.
- At the end of the study, archive the data according to the university's research data policy and your data management plan.

## Good practice

- **Use participant codes instead of names**, in file names and inside files.
- **Name files consistently**, for example `studyname_sub-012_ses-1.vhdr`. Decide on the pattern before your first participant.
- **Check the copy** before you delete the original: same number of files, same sizes, and the recording opens.
- **Keep a lab log** for each session: date, lab, participant code, cap and size, notes on impedance and problems. A paper form in the lab or a file in your project folder both work.
