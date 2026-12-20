# Practical circuits

Read this before Anki subject 7 (Practical circuits). Read [Electrical principles](05-electrical-principles.md) first; section 3 of the Anki subject (SWR, feed lines and dummy loads) is taught in [Antennas and feed lines](09-antennas-and-feed-lines.md).

**After this lesson you can:** follow a signal through a transceiver, name its building blocks, troubleshoot interference with the neighbors, and use a multimeter and soldering iron correctly.

## 1. Inside a transceiver

A **transceiver** is a receiver and a transmitter in one box.

![Transmit path: microphone, modulator, mixer fed by the VFO oscillator, RF power amplifier, antenna. Receive path: antenna, mixer, filter, speaker](images/transceiver-blocks.svg)

| Block | Job |
|---|---|
| **Oscillator** | Generates a signal at one frequency |
| **VFO** (variable frequency oscillator) | The tunable oscillator that sets the receive and transmit frequency |
| **Mixer** | Converts a signal from one frequency to another |
| **Modulator** | Combines speech with the RF carrier (**modulation**) |
| **RF power amplifier** | Added after the transceiver to raise output power; its SSB/CW-FM switch sets it for the mode |
| **Transverter** | Moves a transceiver's input and output to another band |
| **PTT** (push to talk) | Switches the radio to transmit when the line is grounded |

Two words describe a receiver:

- **Sensitivity:** how weak a signal it can detect.
- **Selectivity:** how well it separates signals close together.

## 2. Interference with the neighbors

**Why it happens:** a TV or broadcast radio near a strong transmitter often **can't reject a strong signal outside its own band** (fundamental overload). Harmonics and spurious emissions from a transmitter can also cause it.

**What to do, in order, when a neighbor complains:**

1. Make sure your station works properly and **doesn't interfere with your own TV or radio** on the same channel.
2. For cable TV, check that all the TV's **coax connectors** are installed properly.
3. Block your signal with a **filter at the antenna input of the affected receiver**.

**When their device interferes with you:** work with the neighbor to find the device, politely explain that FCC rules prohibit devices that cause interference, and make sure your own station meets good amateur practice.

**Strong nearby station overloading your 2 m radio:** a **band-reject filter** keeps out, for example, a commercial FM broadcast station.

**Low output power** from a solid-state radio often means **high SWR** (see [Antennas and feed lines](09-antennas-and-feed-lines.md#5-swr-how-good-is-the-match)). Distorted audio is covered in [Station setup and controls, section 5](04-station-setup-and-controls.md#5-when-your-audio-is-reported-distorted).

## 3. Test instruments

How to connect a voltmeter and an ammeter is in [Electrical principles, section 8](05-electrical-principles.md#8-two-practical-uses). The rest:

- A **voltmeter** measures voltage (electric potential); an **ammeter** measures current. A **multimeter** does both, plus resistance.
- An **ohmmeter** works by sending a small current through the part and measuring the voltage.
- Across a large, discharged capacitor, an ohmmeter reading **rises over time** as the capacitor charges.
- Measure resistance only with the circuit **unpowered**. Trying to measure voltage while set to **resistance** can damage the meter.
- For high voltage, use a meter and leads **rated** for it.

## 4. Soldering

- Use **rosin-core** solder. Never use **acid-core** solder on radio or electronic work.
- A **cold joint** looks **rough or lumpy** instead of smooth and shiny.

## Must-know summary

- Sensitivity = hears weak signals. Selectivity = separates close signals.
- Oscillator makes a frequency; VFO tunes it; mixer converts it; modulation adds the voice.
- Neighbor's TV: check your own TV first, then cable connectors, then a filter at their receiver.
- Ohmmeter: small current, measured voltage; power off. Wrong setting can damage the meter.
- Rosin-core solder; a cold joint looks rough or lumpy.

## Check yourself

Answer each one aloud before opening it.

<details><summary>Which receiver quality lets you copy a weak station next to a strong one?</summary>

**Selectivity.**

</details>

<details><summary>What circuit converts a signal from one frequency to another?</summary>

A **mixer**.

</details>

<details><summary>Your neighbor's FM radio picks up your voice. What's the usual cause?</summary>

The radio **can't reject strong signals outside its band**. A filter at its antenna input helps.

</details>

<details><summary>What is the first thing to check before blaming the neighbor's equipment?</summary>

That your station **doesn't interfere with your own TV or radio** on the same channel.

</details>

<details><summary>Which solder should never be used on electronics?</summary>

**Acid-core.**

</details>

**Related cards:** [anki/cards/07-t7-circuits.yaml](../anki/cards/07-t7-circuits.yaml) (all).
**Sources:** pool groups T7A–T7D ([pool](../anki/pool/technician-2026-2030.txt)).
