# Signals and emissions

Read this before Anki subject 8 (Signals and emissions). It covers the ways a signal can carry information, how to work satellites, and the activities and digital modes hams use.

**After this lesson you can:** choose between FM, SSB and CW and know how wide each is; work a satellite pass; and say what FT8, APRS, DMR, EchoLink and the other common names mean.

## 1. Voice and Morse: FM, SSB and CW

- **FM** (or PM) is the mode of **repeaters** and **VHF packet radio**. It is clear but wide, and a receiver hears **only one signal at a time**, the strongest.
- **SSB** (single sideband) is a form of **AM**. It is **narrower** than FM, so it is the choice for **long-distance, weak-signal** voice. On **10 m, VHF and UHF**, use the **upper sideband**.
- **CW** is another name for **Morse code**, and it is the **narrowest** signal of all.

![Approximate bandwidths: CW 150 Hz, SSB voice 3 kHz, FM voice 10 to 15 kHz, fast-scan TV 6 MHz, on a log scale](images/bandwidths.svg)

| Signal | Approximate bandwidth |
|---|---|
| CW | 150 Hz |
| SSB voice | 3 kHz |
| FM voice (VHF repeater) | 10–15 kHz |
| Fast-scan TV (AM) | about 6 MHz |

**NTSC** is the analog fast-scan color TV standard.

## 2. Working satellites

![A low Earth orbit satellite receives the uplink on 70 cm and retransmits on the 2 m downlink; its beacon sends telemetry](images/satellite.svg)

- **LEO** means low Earth orbit: about **100 minutes** per orbit, so a pass lasts only minutes.
- The **uplink** is what you transmit to the satellite; the **downlink** is what you hear. **U/V mode** = uplink on **70 cm (UHF)**, downlink on **2 m (VHF)**.
- Any amateur allowed to transmit on the **uplink frequency** may operate through it.
- **Power:** use just enough that your downlink signal is **about as strong as the beacon**. Too much power **blocks other users**.
- **Doppler shift:** the frequency appears to change as the satellite moves toward and then away from you, so you retune during a pass.
- **Spin fading:** the signal rises and falls as the satellite and its antennas rotate.
- The **beacon** sends **telemetry** (the satellite's health and status), which **anyone** may receive.
- **Tracking programs** take the satellite's **Keplerian elements** and show when it passes, where it is and the Doppler shift.
- Satellites use SSB, FM and CW/data.

## 3. Activities

- **Contesting:** contacting as many stations as possible in a set time. Send only the call signs and the **minimum exchange**.
- **Fox hunting:** finding a hidden transmitter with a **directional antenna**. The same skill, **radio direction finding**, tracks down noise and jammers.
- **Grid locator:** a letter-number code for a geographic location, swapped in contacts and contests.
- **Internet linking:**
  - **VoIP** is voice carried over the internet in digital form.
  - **EchoLink** reaches repeaters from a computer or phone, without a radio. You must **register your call sign and prove your license** first.
  - **IRLP** links repeaters over the internet; you reach a node on the air with **DTMF** tones.
  - A **gateway** is an amateur station that connects other amateur stations to the internet.

## 4. Digital modes

| Name | What it is |
|---|---|
| **FT8** | A digital mode that works at very low signal-to-noise ratios. Part of the **WSJT-X** software, which also handles moonbounce (EME) and meteor scatter |
| **APRS** | Sends position, weather and text data, shown on a map; used for real-time tactical communication |
| **DMR** | Two digital voice signals time-shared on one 12.5 kHz repeater channel |
| **Packet radio** | Data in packets, each with a header holding the destination call sign and a checksum to detect errors |
| **ARQ** | Error correction: the receiver detects an error and asks for the packet again |
| **PSK** | Phase shift keying |
| **Mesh network** | A ham data network built from commercial Wi-Fi gear with modified firmware |

## Must-know summary

- Narrowest to widest: CW 150 Hz, SSB 3 kHz, FM 10–15 kHz, TV 6 MHz.
- FM for repeaters and packet; SSB (a form of AM) for weak-signal; USB on 10 m and up.
- Satellites: LEO ≈ 100 minutes; U/V = 70 cm up, 2 m down; downlink as strong as the beacon; Doppler; spin fading.
- EchoLink: register first. IRLP: DTMF. Gateway: links stations to the internet.
- FT8: weak signals. APRS: map data. DMR: two voice slots on 12.5 kHz. ARQ: asks for a resend.

## Check yourself

Answer each one aloud before opening it.

<details><summary>Which signal is narrowest: CW, SSB or FM?</summary>

**CW**, about 150 Hz.

</details>

<details><summary>Why use SSB rather than FM for a weak, distant station on 2 m?</summary>

SSB is **narrower**, so it does better on weak signals.

</details>

<details><summary>A satellite works in U/V mode. Where do you transmit and where do you listen?</summary>

Transmit on **70 cm**, listen on **2 m**.

</details>

<details><summary>How do you know your satellite uplink power is about right?</summary>

Your downlink is **about as strong as the beacon**.

</details>

<details><summary>What must you do before using EchoLink?</summary>

**Register your call sign and provide proof of license.**

</details>

**Related cards:** [anki/cards/08-t8-signals.yaml](../anki/cards/08-t8-signals.yaml) (all); `t2-dmr` in [anki/cards/02-t2-operating.yaml](../anki/cards/02-t2-operating.yaml).
**Sources:** pool groups T8A–T8D, T1E02 ([pool](../anki/pool/technician-2026-2030.txt)).
