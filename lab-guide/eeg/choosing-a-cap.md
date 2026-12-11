---
layout: default
title: Choosing a cap
parent: EEG in our labs
grand_parent: Lab guide
nav_order: 1
---

# Choosing a cap

We use **ANT Neuro waveguard original** caps: fabric caps with built-in Ag/AgCl electrodes, filled with gel. Choosing the right cap comes down to five questions.

## 1. Which layout?

| Layout | Electrode positions | Choose it when |
|---|---|---|
| **10/20 (extended)** | The international 10/20 and 10/10 positions: Fz, Cz, Pz, F3, C4, and so on | You want to compare with the literature, or your analysis names electrodes (P300 at Pz, N2 at Fz) |
| **Equidistant (Duke)** | Electrodes spread evenly over the head, numbered rather than named | You do source localisation, or want even coverage of the whole head, including low positions |

Most ERP studies use 10/20. Whatever you choose, use the matching montage: Charmeleon has both layouts built in. See [Montages](montages.md).

## 2. How many electrodes?

Match the cap to the amplifier and to your question:

- **32 channels** (H-176, H-184) is enough for most ERP components and for frequency analyses over regions.
- **64 channels** (H-180, H-186) gives better spatial resolution, better independent component analysis, and is needed for source analysis. It takes longer to prepare.

More electrodes means longer preparation and more chance of a bad channel. Use what your question needs.

## 3. Which amplifier, which connector?

| | eego (H-186) | TMSi Refa (H-176, H-180, H-184) |
|---|---|---|
| How the cap connects | Straight into the amplifier, through the cap's connector | Electrodes cabled to numbered sockets on a head box |
| Who decides which electrode is on which channel | The cap | Whoever cabled the amplifier |
| What you need | A cap with an eego connector, and the montage for that cap model | A cap with a TMSi connector, and the montage for that cap **and** that cabling |

**The connector decides.** Our caps are mostly identical; what differs is the connector, which fits **either** an ANT eego **or** a TMSi Refa, never both. Take a cap with the connector for the amplifier in the lab you booked.

The other difference is the **number of EOG leads** (loose electrodes for around the eyes). Check that the cap you take has as many as your study needs; see [Preparing the participant](preparing-the-participant.md).

All our caps have **shielded cables**, and the shielding is used **on both amplifiers**: it reduces mains (50 Hz) noise and movement artefacts on the eego and on the Refa alike.

## 4. Which size?

A cap that is too large slides and leaves electrodes floating above the scalp; a cap that is too small hurts and shifts electrodes from their positions.

1. **Measure the head circumference** with a tape measure, around the head just above the eyebrows (over the nasion) and over the bump at the back of the head (the inion).
2. **Pick the size:** below 58 cm the **red** cap (medium), above 58 cm the **blue** cap (large). A snug cap keeps electrodes in place.
3. **Check the position after fitting:** Cz halfway between nasion and inion, and halfway between the two ear canals (preauricular points). The midline electrodes should run over the middle of the nose.

The full procedure is on [Preparing the participant](preparing-the-participant.md).

> **TODO (work in progress):** table of available caps: connector (eego or TMSi), size and colour, number of EOG leads, layout, number of electrodes, how many of each.

## 5. Extra channels: EOG, ECG and others

Most EEG studies record eye movements (EOG): above and below one eye (vertical), and at the outer corners of both eyes (horizontal). These can go on the amplifier's **bipolar (BIP)** inputs, or on EEG inputs of a Refa. Name them in the montage, so they arrive in your file as `VEOG` and `HEOG`. See [Montages](montages.md).

## Electrode positions for analysis

The BrainVision files written by OpenViBE UG carry the electrode positions from the montage, so EEGLAB, MNE and BrainVision Analyzer load the layout with the data. For the 64-channel waveguard caps, EEGLAB position files (`.elc`) are available on the [Waveguard ELC files page](https://markspan.github.io/Waveguard/).

> **Note:** the electrode positions in the montage files have **not been verified yet**. Check them against a standard layout (for example a 10/20 or equidistant template in EEGLAB or MNE) before you rely on them, especially for topographies and source analysis.
