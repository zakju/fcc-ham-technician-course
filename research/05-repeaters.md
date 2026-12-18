# Repeaters and getting on the air

**Read before:** sections T2A and T2B. **Cards:** [02-t2-operating/cards.yaml](../02-t2-operating/cards.yaml) (`t2-repeater-offsets`, `t2-simplex-calling`, `t2-cant-access-repeater`, `t2-calling`, `t2-dmr`, `t2-q-signals`), [01-t1-rules/cards.yaml](../01-t1-rules/cards.yaml) (`t1-repeater`, `t1-station-id`), [04-t4-station/cards.yaml](../04-t4-station/cards.yaml) (`t4-squelch`).

## Why repeaters exist

A handheld radio reaches a few miles. A **repeater** sits high up (a mountain or tower), listens on one frequency and **simultaneously retransmits** on another, so two handhelds miles apart can talk. Most first contacts as a Technician happen through one.

## Offset: two frequencies

The repeater listens on its **input** and transmits on its **output**. The gap is the **offset**:

- 2 m: **±600 kHz**. Example: output 146.940, input 146.340 (minus offset).
- 70 cm: **±5 MHz**.

Your radio receives on the output and automatically transmits on the input once the offset is set. The **reverse** button swaps them, so you can hear the input and check whether the other station is close enough to work simplex.

## Tones: the door key

Many repeaters only respond to signals carrying a **CTCSS** tone, a sub-audible tone sent with your voice (or a digital **DCS** code). If you can hear a repeater but it won't respond, check, in order: the **offset**, the **tone**, then whether you're simply out of range.

**DTMF** is the keypad's two-tone dialing, used to send control commands and to connect to internet links such as IRLP.

## Simplex

**Simplex** means transmitting and receiving on the same frequency, radio to radio. Use it when you're close, so you don't tie up the repeater. The national 2 m FM simplex calling frequency is **146.520 MHz**.

## Making a contact

1. Listen first.
2. To call a specific station: their call sign, then yours ("[their call], this is [your call]").
3. To look for anyone: your call sign and "listening".
4. Identify with your call sign at least every 10 minutes and at the end.
5. If your audio is reported distorted, back away from the mic; talking too loudly over-deviates FM.

Squelch mutes the speaker when nothing is heard; open it to hear a very weak station.

## Digital repeaters (DMR)

DMR fits two conversations on one channel. To use a DMR repeater, your radio needs a **code plug** (a configuration file) with the repeater's frequency, its **color code** (an access code) and the **talkgroup** IDs you want. A talkgroup keeps one group's conversation separate from others on the same network. A **hotspot** is a small personal gateway from your radio to these networks.

## Sources

- 47 CFR [97.119](https://www.ecfr.gov/current/title-47/section-97.119), [97.205](https://www.ecfr.gov/current/title-47/section-97.205)
- Pool groups T2A, T2B, T4A10, T4B ([pool](../pool/technician-2026-2030.txt))
