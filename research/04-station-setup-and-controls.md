# Station setup and controls

Read this before Anki subject 4 (Station setup and controls). It is the hands-on subject: how to hook a station up and what the knobs do.

**After this lesson you can:** power a mobile radio correctly, place meters in the right spot, connect a radio to a computer for digital modes, and use the front-panel controls to fix the common problems.

## 1. Power

- A typical **50 W** mobile radio needs a supply of about **13.8 V at 12 A**.
- Use **short, heavy-gauge** power wires. Thin or long wires lose voltage when the radio draws its full current on transmit.
- In a car, connect the radio's negative lead at the **battery's chassis ground**.
- How long a battery lasts is in [Electrical principles, section 8](05-electrical-principles.md#8-two-practical-uses).

## 2. Meters and grounding

- An **RF power meter** or **SWR meter** goes **in the feed line, between the transmitter and the antenna**. Pick one rated for the **frequency and power** you'll measure. What the readings mean is in [Antennas and feed lines](09-antennas-and-feed-lines.md#5-swr-how-good-is-the-match).
- To bond equipment together for RF, use **flat copper strap**, not round wire.

## 3. Connecting a computer for digital modes

Modes such as FT8 run in software. The radio and computer exchange three signals:

![Radio speaker audio goes to the computer's line in; computer audio goes to the radio's audio input; the computer keys the radio's PTT](images/computer-interface.svg)

1. **Receive audio:** radio speaker or audio out → computer **line in**.
2. **Transmit audio:** computer audio out → radio audio input.
3. **Keying (PTT):** the computer switches the radio to transmit.

A **hotspot** is a small box that links nearby digital radios to a digital voice or data network over the internet. For DMR the radio also needs a code plug and talkgroups (see [Operating procedures, section 6](02-operating-procedures.md#6-digital-repeaters-dmr)); a **D-STAR** radio needs **your call sign** programmed in before it can transmit.

## 4. Front-panel controls

| Control | What it does | When to reach for it |
|---|---|---|
| **VFO knob or keypad** | Sets the operating frequency | Tuning to a station |
| **Memory channels** | Store frequencies and settings | Saving the local repeaters |
| **Scan** | Steps through frequencies looking for activity | Finding who's on the air |
| **Squelch** | Mutes the speaker when no signal is present | Open it fully to hear a very weak signal |
| **RIT (clarifier)** | Shifts only the receive frequency slightly | An SSB voice sounds too high or too low |
| **Filter width** | Narrows what the receiver lets through | Match the mode: about **2400 Hz for SSB**, narrower for CW, to cut noise and interference |
| **Mic gain** | Sets how loud your audio drives the transmitter | Too high **distorts SSB** |

An FM signal received slightly **off frequency** sounds distorted: retune to the exact channel.

An **electronic keyer** helps send Morse code by hand: it times the dots and dashes for you.

## 5. When your audio is reported distorted

Work down this list:

1. **On FM, you're too close or too loud:** over-deviation. Talk a little farther from the microphone.
2. **On SSB, mic gain is too high:** turn it down.
3. **RF is getting back into the microphone cable** (RF feedback): add a clip-on **ferrite choke** to the cable.
4. **Other causes** reported through a repeater: a bad location (weak signal into it), or being slightly off frequency.

## Must-know summary

- 50 W radio: 13.8 V, 12 A, short heavy wires, negative to the battery chassis ground.
- Meters go in the feed line, rated for the frequency and power.
- Computer link: receive audio, transmit audio, PTT keying.
- Squelch open for weak FM; RIT for SSB pitch; 2400 Hz filter for SSB.
- Distorted audio: back off the mic on FM, lower mic gain on SSB, ferrite choke for RF feedback.

## Check yourself

Answer each one aloud before opening it.

<details><summary>What power supply suits a 50-watt mobile radio?</summary>

About **13.8 V at 12 A**.

</details>

<details><summary>Why use short, thick wires to power the radio?</summary>

To keep the **voltage drop** low when it draws full current on transmit.

</details>

<details><summary>Which three signals pass between radio and computer for FT8?</summary>

**Receive audio, transmit audio and transmitter keying (PTT).**

</details>

<details><summary>An SSB station sounds like a chipmunk. Which control fixes it?</summary>

The **RIT** (clarifier).

</details>

<details><summary>You're told your FM audio breaks up on loud words. What do you do?</summary>

**Talk a little farther from the microphone.** You're over-deviating.

</details>

**Related cards:** [cards/04-t4-station.yaml](../cards/04-t4-station.yaml) (all); `t7-interference` in [cards/07-t7-circuits.yaml](../cards/07-t7-circuits.yaml).
**Sources:** pool groups T4A, T4B, T7B01, T7B10, T7B11 ([pool](../pool/technician-2026-2030.txt)).
