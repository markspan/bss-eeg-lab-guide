---
layout: default
title: PCs and displays
parent: How a lab is wired
grand_parent: Lab guide
nav_order: 1
---

# PCs and displays

## The stimulus PC

The stimulus PC runs your experiment. It has **MATLAB** with **Psychtoolbox**, and **Python** with **pyevt**, the Python library for the EventExchanger.

### Bring your own OpenSesame

For OpenSesame we advise a **personal copy per experiment**: download the Windows version that needs **no installation** (a zip file), unpack it, add the plugins your experiment needs, and run your experiment from that folder. See [OpenSesame](../event-codes/opensesame.md#a-personal-opensesame-per-experiment).

Why: the exact version that ran your experiment, with its plugins, can then be **archived with your data**. Years later, anyone can rerun the experiment exactly as your participants saw it, whatever has happened to the lab PCs since.

### Other software: check it on the PC

We do not keep a list of versions: **software on the lab PCs can be upgraded by anyone**, so any list would be out of date. Look on the PC itself, and do not assume the version you tested with last month is still there.

- **Check the versions before your first session, and again when something behaves differently.**
- **Write the versions in your lab log** or methods notes: you need them for your paper.

| Software | How to see the version |
|---|---|
| MATLAB | `version` in the Command Window |
| Psychtoolbox | `PsychtoolboxVersion` in MATLAB |
| Python packages | `pip show pyevt` |
| OpenSesame | *Help > About*; it is also logged in your data file (`opensesame_version`) |
| OpenViBE UG | In the window title of the acquisition server and Designer, and in every BrainVision header |

If you upgrade something yourself, check afterwards that your experiment and the EventExchanger still work, and tell lab support: the next user may be counting on the old version.

## The acquisition PC

The acquisition PC records the EEG with [OpenViBE UG](../eeg/recording-with-openvibe.md) and checks impedances with [Charmeleon](../eeg/impedance.md). It is connected to the amplifier, to its own monitor in the researcher room, to a second input of the subject-room monitor (see The subject-room monitor, below), and to the internet. Do not use it for anything else during a recording: no browsing, no analysis, no copying large files while you record.

## The monitors

All labs use the **iiyama ProLite G2773HS**: 27 inch, 1920 x 1080 pixels, a fast TN panel, running at **120 Hz**.

What 120 Hz means for your experiment:

- **One frame lasts 8.33 ms.** A stimulus can only be on screen for a whole number of frames: 8.33, 16.67, 25, 33.33 ms, and so on. A requested duration of 50 ms is 6 frames; 45 ms is not possible and becomes 41.67 or 50 ms.
- **Specify durations in frames, or in multiples of 8.33 ms.** In OpenSesame, set a sketchpad's duration a few milliseconds below the target (for example 95 ms for 12 frames, 100 ms), so that it does not wait one frame too long.
- **The image is drawn from top to bottom.** A stimulus at the top of the screen appears up to 8 ms earlier than one at the bottom.
- **Every subject-room monitor has a photodiode**, recorded on an auxiliary channel of the amplifier. Draw a white patch under it with each stimulus, and you know to the sample when the image appeared. See [Checking your event codes](../event-codes/verifying.md).

The resolution and refresh rate are set for all users. If your experiment needs another setting, please ask lab support.

### Faster monitors: 240 Hz and 480 Hz

There are also monitors that run at **240 Hz** (4.17 ms per frame) and even **480 Hz** (2.08 ms per frame). They are not part of the standard setup, and they come with limitations:

- **They only reach these rates over DisplayPort**, not over DVI.
- **They need a suitable graphics card**, and possibly a different stimulus PC, to actually deliver these rates.
- **480 Hz has so far only been shown to work without dropped frames on a Linux computer** (see the tested setup below).
- **They cannot be mirrored to the researcher room** at the moment, so you cannot watch the participant's screen at these rates.

If your study needs one of these monitors, please discuss it with lab support well in advance.

#### The tested 480 Hz setup

A 480 Hz setup in **H-184** has been tested and described by Dimigen, Badea, Simon and Span (2026), who used it for rapid invisible frequency tagging (RIFT) with EEG. Their configuration is a good starting point:

| Part | Configuration |
|---|---|
| Monitor | ASUS PG27AQDP OLED (firmware MCM103), 480 Hz, at **1920 x 1080** (not its native 2560 x 1440, see DSC below) |
| Connection | DisplayPort 1.4 |
| Stimulus PC | Intel Core i7-12700, 32 GB RAM, **AMD RX6600** graphics card |
| Operating system | **Ubuntu Linux 24.04.2 LTS** (kernel 6.11.0-26-generic), MESA drivers 24.0.7, GNOME in an **X.Org session with Wayland switched off** |
| Software | Psychtoolbox 3.0.19.16 under MATLAB R2024b |
| Monitor settings | Brightness 80 %, contrast 80 %, colour depth 18 bit, "Racing Mode" preset; variable refresh rate (VRR) and HDR off; "Uniform Brightness" on, to avoid automatic brightness limiting |

Settings that made the difference:

- **Display stream compression (DSC) off.** With DSC on, frame timing at 480 Hz was unreliable. Switching it off fixes this, but limits the resolution to full HD.
- **An Ubuntu 24.04 page-flipping bug.** After each login, Psychtoolbox cannot page-flip until the Ubuntu notification area has been clicked once; the fix lasts until the next login ([Psychtoolbox forum](https://psychtoolbox.discourse.group/t/no-pageflipping-on-ubuntu-24-04-lts-with-ubuntu-gnome-desktop-gui/5459/2)). Without it, occasional drops of 4 to 5 frames caused visible flashes.
- **Warm-up.** The monitor was given 30 minutes to warm up before recordings.

With this configuration, 47 of more than 1.3 million frames were mistimed, about 1 in 28,000, and these were single-frame drops. The OLED refreshes from top to bottom; a photodiode in the top-left corner saw each frame about 0.75 ms before the middle of the screen.

**References**

- Dimigen, O., Badea, I., Simon, I., & Span, M. M. (2026). Rapid invisible frequency tagging (RIFT) with a consumer monitor: A proof-of-concept. *Journal of Neuroscience Methods, 428*, 110660. [https://doi.org/10.1016/j.jneumeth.2025.110660](https://doi.org/10.1016/j.jneumeth.2025.110660)
- Dimigen, O., & Stein, A. (2024). A high-speed OLED monitor for precise stimulation in vision, eye-tracking, and EEG research. *bioRxiv*. [https://doi.org/10.1101/2024.09.13.612866](https://doi.org/10.1101/2024.09.13.612866)

## The DVI splitter

<figure style="text-align: center;">
  <img src="../../assets/images/lab-guide/dvi-splitter-and-patch-panel.jpg" alt="ATEN VS172 DVI dual-link splitter and Behringer UM2 audio interface in front of the patch panel" width="520">
  <figcaption><em>ATEN VS172 splitter (left) and Behringer UM2 audio interface (right), in front of the patch panel</em></figcaption>
</figure>

The splitter is an **ATEN VanCryst VS172**: a 2-port DVI dual-link splitter with audio. It adds **no measurable delay**: the subject-room monitor shows the image at the same moment as the researcher-room monitor.

The stimulus PC's display goes through a DVI splitter to two identical monitors: one in the researcher room, one in the subject room. They show the same image, so you see exactly what the participant sees.

Things to know:

- **120 Hz needs dual-link DVI.** The splitter and all cables are dual-link. A single-link cable or a different splitter limits the monitors to 60 Hz, so please leave the cables as they are.
- **Both monitors need to be the same model, with the same settings.** The PC sees one display. A different monitor on one side of the splitter can make the PC fall back to a lower refresh rate.
- **Check the refresh rate when something seems off.** OpenSesame and Psychtoolbox both report the refresh rate they measure. Anything far from 120 Hz means something in the chain changed. Report it.

## Audio

The subject room has speakers. Sound comes from the stimulus PC through a **Behringer U-Phoria UM2** USB audio interface in the researcher room. The UM2 is the stimulus PC's **default sound device**, so sound from OpenSesame, MATLAB or Python goes there without any setting.

- **Audio timing is less predictable than video timing.** Every sound card and driver adds its own delay. If the onset of a sound matters for your ERPs, measure it: record the audio output on an auxiliary channel and compare its onset with your event code.
- **Set the volume before the participant arrives**, and keep it the same for every participant.
- **Optional: headphones for the researcher.** Plug headphones into the UM2's headphone output to hear what the participant hears.
- **ASIO needs ASIO drivers.** If you want to use the UM2 in **ASIO mode** (for low and stable audio latency, for example with PsychoPy or Psychtoolbox), the PC needs an ASIO driver for it. For the UM2 that will most likely be **ASIO4ALL**, a free, generic ASIO driver. Download it here: **[ASIO4ALL 2.22 installer](../../assets/ASIO4ALL_2_22.exe)** (virus-checked copy; use this one, not a download from elsewhere). Check whether it is installed on the stimulus PC, install it if not, and select the UM2 in it. Without ASIO, sound goes through the normal Windows audio path, with more and more variable delay.

There is no intercom, but the participant can be heard in the researcher room, and the cabin door can always be opened from the inside.

## The camera

Each subject room has a **USB camera**, pointed at the screen, connected to one of the PCs in the researcher room. It has **no sound**. Use it to keep an eye on the participant: are they awake, looking at the screen, moving, taking the cap off?

- **Point it at the participant** when you use it to keep an eye on them. Usually it points at the screen; turn it towards the participant's face and upper body before the session.

- The camera is for watching, not for recording. Recording video of participants is only allowed when your ethics approval and the participant's consent cover it.
- Which researcher-room PC shows the image, and in which camera program, is up to you.

## The patch panel

Every lab has a patch panel in the wall between the researcher room and the subject room. It carries video (HDMI, DVI), USB, network (CAT1, CAT2), BNC and other signal cables through the wall, and has a remote switch for the power in the cabin. **Do not re-patch cables.** If something does not reach the subject room, ask lab support.

## The subject-room monitor

The subject room has **one monitor**. It is connected to both PCs: the stimulus PC (through the splitter) and the acquisition PC, each on its own input. **The monitor's input selector chooses which PC is on screen.**

| Moment | Input |
|---|---|
| Cap preparation | Acquisition PC: you see Charmeleon's impedances while you work on the cap |
| Signal check with the participant | Acquisition PC, if you want to show blinks or jaw clenching on the live EEG |
| **Experiment** | **Stimulus PC** (usually DVI). Switch back before you start |

- **Switch back to the stimulus PC before the experiment starts**, and check that the participant sees the first screen of your experiment. It is easy to forget, and the participant would then see the EEG traces instead of your stimuli.
- **The photodiode sits on this monitor**, so it only sees your stimuli when the stimulus PC is selected.
- Instead of switching, you can also follow the impedances on a phone or tablet through Charmeleon's web view (see [Impedance](../eeg/impedance.md)).

Usually the **DVI input** is the stimulus PC; the acquisition PC is on one of the other inputs. Check the label on the screen, or look at what each input shows.
