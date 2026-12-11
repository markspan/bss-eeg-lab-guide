---
layout: default
title: Montages
parent: EEG in our labs
grand_parent: Lab guide
nav_order: 2
---

# Montages

## What a montage is

A **montage** is a small file (`.json`) that says, for every electrode, **which amplifier channel it is wired to**, what it is called, and where it sits on the head. You make it in **Charmeleon**, and the same file is used everywhere:

| Where | What the montage does there |
|---|---|
| Charmeleon | Shows each electrode's impedance at its place on the head map |
| OpenViBE acquisition server | Names the channels, and decides which EEG channels are recorded |
| BrainVision file | Carries the electrode names and positions into your data, for EEGLAB, MNE and Analyzer |
| LSL stream | Carries names and positions to other recording tools |

So there is one source of truth: name the electrodes once, and the impedance check, the recording and the analysis agree on what "Cz" is.

> **Note:** the electrode positions in the montage files have **not been verified yet**. Check them against a standard layout (for example a 10/20 or equidistant template in EEGLAB or MNE) before you rely on them, especially for topographies and source analysis.

## Why the amplifiers need different kinds of montage

**On a TMSi Refa** (H-176, H-180, H-184) electrodes plug into numbered sockets on a head box. Nothing ties a socket to a position: whoever cables the cap decides that Fp1 goes into socket 7. So the montage is **tailor-made**: one per way of cabling. Make it once, and reuse it for as long as the cap is cabled the same way.

<div style="display: flex; gap: 20px; justify-content: center; flex-wrap: wrap;">
  <figure style="margin: 0; text-align: center;">
    <img src="../../assets/images/lab-guide/refa-headbox-cabled.jpg" alt="Refa head box with 32 numbered sockets, each holding an electrode plug, and round sockets 33 to 40 below" width="300">
    <figcaption><em>A cabled Refa head box: electrodes in numbered sockets 1 to 32; sockets 33 to 40 below</em></figcaption>
  </figure>
  <figure style="margin: 0; text-align: center;">
    <img src="../../assets/images/lab-guide/refa-headbox-1020.jpg" alt="TMSi head box labelled EEG24U-4 with sockets laid out and named by 10/20 position" width="300">
    <figcaption><em>A head box with sockets named by 10/20 position</em></figcaption>
  </figure>
</div>

**On an eego** (H-186) the cap plugs into the amplifier through a fixed connector, so the cap decides which electrode is on which channel. The montage is **semi-fixed**: take the montage for the cap model, and only switch off electrodes you do not want. Do not renumber EEG channels on an eego: that does not move the electrode, it gives the channel the wrong name.

| | TMSi Refa | eego |
|---|---|---|
| Who decides which electrode is on which channel | Whoever cables the cap | The cap |
| What you change in the montage | Channel numbers, names, which electrodes are in use | Which electrodes are in use |
| Bipolar (BIP) and auxiliary (AUX) inputs | Free: you name them | Free: you name them |

## How channels are numbered

| Kind | Written as | Means |
|---|---|---|
| EEG | a number, `n` | The n-th EEG channel (Refa: n-th EXG socket; eego: n-th referential channel) |
| Bipolar | `BIP1`, `BIP2`, ... | The first, second, ... bipolar input |
| Auxiliary | `AUX1`, `AUX2`, ... | The first, second, ... auxiliary input |

`BIP1` is the first bipolar input on a Refa and on an eego alike.

## Use a ready-made montage

Charmeleon installs ready-made montages in its `montages` folder (for example `C:\Program Files\Charmeleon\montages`):

| File | For |
|---|---|
| `1020Layout.json` | 10/20 positions |
| `EquidistantLayout.json` | Equidistant (Duke) positions |
| `ca-208.json`, `ca-212.json`, `cy-401.json` | Waveguard caps as cabled to a TMSi Refa in our labs |

These files are read-only. Open one in Charmeleon, check it, and **Save Montage As** under a name of your own.

> **TODO:** which library montage belongs to which lab and cap. Which head boxes are in use: numbered ("System B") or labelled by 10/20 position ("EEG24U-4"), and do sockets 33 to 40 on the numbered box carry BIP1 to BIP4 and AUX1 to AUX4?

## Do not forget the photodiode

Every subject-room monitor has a photodiode, recorded on an **AUX** channel. Like every channel, it is only recorded when the montage names it. If you make your own montage, keep the photodiode channel in it (for example `Photo` on an AUX input).

To find its input, look at the amplifier: the photodiode cable is plugged into one of the AUX inputs. Name that input in your montage.

## Make or edit a montage in Charmeleon

1. **Start from a layout:** *Setup > Open Montage* (a library file or one you made), or *Setup > Create Montage > 10/20 Layout* or *Equidistant Layout*.
2. **Wire the EEG electrodes (Refa only):** *View > View Channels*. Click the channel label under an electrode, type the head-box socket number, press Enter.
3. **Switch off unused electrodes:** click an electrode. Grey means off, and an electrode that is off is not recorded.
4. **Add EOG, ECG and other channels:** right-click, *Add Other Channel Here...*, give it a name (`HEOG`) and a channel (`BIP1`, `AUX2`, or a number for an EEG socket).
5. **Check it:** problems are ringed in red and summed up in the status bar. Click the status bar to see them all: two electrodes on one channel, one name used twice, a channel the amplifier does not have, a montage made for another amplifier.
6. **Save it:** *Setup > Save Montage* (Ctrl+S) or *Save Montage As...* (Ctrl+Shift+S).

Without an amplifier connected, Charmeleon starts in demo mode: you can edit montages, but not measure impedances.

## Use the montage in a recording

In the OpenViBE acquisition server, set the driver's **Montage** setting to the file, or just to the name of a library file such as `ca-208.json`. A note under the settings says what the montage did:

| Note colour | Means |
|---|---|
| Blue | All is well |
| Orange | Look at it: electrodes the amplifier has no channel for, a montage made for another amplifier, or a montage file that has moved (the server then uses its own copy) |
| Red | The montage cannot be used, and Play will not start. Choose another one, or clear the setting |

The impedance button opens Charmeleon with this montage on this amplifier. When you close Charmeleon, or press Play, your edits are saved and the recording uses them. See [Recording with OpenViBE](recording-with-openvibe.md).

## Further reading

- [Montages in the UG-lab EEG workflow](https://github.com/markspan/openvibe-ug/blob/main/montages.md): the full how-to, including what the server does without an amplifier connected.
- [Charmeleon](https://github.com/markspan/Charmeleon): download, manual and the TMSi Refa tutorial.
