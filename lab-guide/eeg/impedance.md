---
layout: default
title: Impedance
parent: EEG in our labs
grand_parent: Lab guide
nav_order: 4
---

# Impedance

## What impedance is

An EEG electrode needs good electrical contact with the skin. **Impedance** tells you how well the electrode-skin contact passes the tiny signals from the brain. It is expressed in kilo-ohm (kΩ). Hair, too little gel, dry skin or an electrode that sits above the scalp all raise it.

The amplifier measures it by sending a tiny, known alternating current through each electrode and measuring the resulting voltage: impedance is voltage divided by current. The current is far too small to feel.

## Why it matters

With modern amplifiers, a high impedance hardly weakens the EEG itself: the amplifier's input impedance is so much higher than the electrode's that almost all of the signal arrives. What high and **uneven** impedances do cause is:

| Problem | Caused by | What you see |
|---|---|---|
| **Mains noise (50 Hz)** | Electrodes with very different impedances. The amplifier can only cancel noise that is the same on all inputs; an imbalance turns that common noise into signal | A thick band of 50 Hz on some channels |
| **Drift** | High absolute impedance | Slow wandering of the signal, large offsets |
| **Movement and cable artefacts** | High absolute impedance | Spikes and slow waves when the participant or the cables move |
| **Thermal noise** | Very high impedance (hundreds of kΩ) | A slightly noisier signal |

So the rule of thumb is: **balance matters more than the lowest number.** A cap with every electrode at 20 to 30 kΩ records better than one with a mix of 2 kΩ and 60 kΩ.

## Measuring impedance in our labs

We measure impedance with **Charmeleon**, which shows every electrode's value live on a head map, coloured from green (good) to red (poor). `Inf` means the channel is open: no contact at all.

<figure style="text-align: center;">
  <img src="../../assets/images/lab-guide/charmeleon-impedances.png" alt="Charmeleon head map: each electrode a circle with its impedance in kΩ, coloured on a scale from green to dark red; inactive electrodes grey" width="560">
  <figcaption><em>Charmeleon's head map: each circle shows an electrode's impedance in kΩ, coloured on the scale at the right. Grey electrodes are switched off.</em></figcaption>
</figure>

1. In the OpenViBE acquisition server, choose the driver and the montage.
2. Press the **impedance button**. Charmeleon opens with your montage, on this lab's amplifier.
3. Prepare the electrodes while you watch the head map.
4. **Close Charmeleon** when you are done, or press **Play** in the acquisition server, which closes it for you.

The impedances are also measured automatically when a recording with the BrainVision writer starts (the signal pauses for about 4 seconds), and written into the header of your file, as BrainVision Recorder does.

### Watching impedances in the subject room

You prepare the cap in the subject room, but Charmeleon runs on the acquisition PC in the researcher room. The usual way to see it while you work: **switch the input of the subject-room monitor to the acquisition PC.** The monitor in the subject room is connected to both PCs, and its input selector chooses which one it shows.

**Switch it back to the stimulus PC before the experiment starts**, and check that the participant sees your experiment. See [PCs and displays](../infrastructure/pcs-and-displays.md).

Alternative: Charmeleon's **web view**. In Charmeleon, choose *Web > Web View...*, and open the address it shows (or scan the QR code) in a browser on a phone or tablet on the same network. The head map updates every second.

## Getting impedances down: what works

- **Reference and ground first.** Every channel is measured against the reference. If the reference is poor, every electrode looks poor.
- **Part the hair, do not scrub.** Move hair aside with the blunt needle so the electrode sits on the scalp, and gently work the gel in. You want contact, not abrasion.
- **Enough gel, not too much.** Add gel until the value drops. Too much gel runs to the next electrode and **bridges** them: two channels then record the same signal.
- **Give it a moment.** Impedance keeps falling for a few seconds as the gel spreads. Check again before adding more.
- **Even out the outliers.** Work on the electrodes far above the rest; do not over-prepare the ones that are already fine.

## Further reading

The [Charmeleon README](https://github.com/markspan/Charmeleon) explains the physics in more depth: the voltage divider, common-mode rejection and why the 5 kΩ habit is mostly history.
