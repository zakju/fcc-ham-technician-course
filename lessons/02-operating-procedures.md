# Operating procedures

Read this before Anki subject 2 (Operating procedures).

**After this lesson you can:** set a radio up for a repeater, figure out why it won't respond, make a first contact the right way, and take part in a net or an emergency.

## 1. What a repeater does

A handheld radio talking directly to another reaches only a few miles. A **repeater** is a radio station placed up high, on a hill or a tower. It **listens on one frequency and retransmits what it hears on another, at the same time**. Two handhelds that can't reach each other can both reach the repeater, so they can talk through it. Most new Technicians make their first contacts this way. In a **linked repeater network**, whatever one repeater receives is transmitted by all the repeaters in the network, so a contact can span a region.

## 2. Offset: two frequencies

The repeater listens on its **input** frequency and transmits on its **output** frequency. The difference between them is the **offset**:

| Band | Standard offset |
|---|---|
| 2 m | 600 kHz (plus or minus) |
| 70 cm | 5 MHz (plus or minus) |

Example: a 2 m repeater transmits on 146.940 MHz with a minus offset, so it listens on 146.340 MHz. Your radio is tuned to the output (146.940). Once the offset is set, the radio switches to the input automatically while you transmit.

![A handheld transmits to a hilltop repeater on 146.340 MHz; the repeater retransmits on 146.940 MHz](images/repeater-offset.svg)

The **reverse** button swaps the two, letting you hear the repeater's input directly. If you can hear the other station there, you're close enough to talk without the repeater.

## 3. Access tones

Many repeaters ignore any signal that doesn't carry the right access code. The common one is **CTCSS**: a low tone, too low to hear, sent along with your voice. Some repeaters use a digital code instead (DCS).

**If you can hear a repeater but it won't respond**, check in this order:

1. The **offset** (direction and amount)
2. The **tone** or code
3. Whether you're simply too far away

**DTMF** is the tones a phone keypad makes. Hams use it to send commands to repeaters and to connect to internet links such as IRLP.

## 4. Simplex

**Simplex** means talking radio to radio on a single frequency, without a repeater. When the other station is nearby, use simplex so the repeater stays free for others. The national 2 m FM simplex calling frequency is **146.520 MHz**.

## 5. Making a contact

1. **Listen first** to make sure the frequency isn't in use.
2. **To reach a specific station:** say their call sign, then yours ("[their call], this is [your call]").
3. **To find anyone:** say your call sign followed by "listening".
4. **Identify** with your call sign on schedule ([FCC rules, section 4](01-fcc-rules.md#4-identifying-your-station)).
5. **If someone says your audio is distorted,** hold the mic a little farther away. Talking too loudly on FM makes the audio break up.

The **squelch** control mutes the speaker when no one is talking. To hear a very weak station, turn the squelch down until you hear constant background noise.

## 6. Digital repeaters (DMR)

**DMR** is a digital voice system that fits two conversations on one channel. To use a DMR repeater, your radio needs a **code plug**, a settings file that holds:

- the repeater's frequency,
- its **color code** (an access code, like a CTCSS tone), and
- the **talkgroups** you want. A talkgroup is an ID that keeps one group's conversation separate from everyone else on the network.

A **hotspot** is a small personal box that connects your digital radio to these networks over the internet.

## 7. Courtesy and Q signals

- A **band plan** is a **voluntary** guideline for which modes and activities go where within a band, on top of the FCC rules.
- If two stations on the same frequency interfere with each other, they **negotiate** who keeps it. Being there first gives no automatic right.
- **Q signals** are three-letter shorthand, used on voice as well as Morse:

| Q signal | Meaning |
|---|---|
| QRM | Interference from other stations |
| QRN | Static (natural noise) |
| QSB | The signal is fading |
| QSL | Received and acknowledged |
| QSY | Changing frequency |
| QTH | Location |

## 8. Nets and emergencies

A **net** is an on-air meeting run by a **Net Control Station**, which calls the net to order and directs who talks when. Unless you are reporting an emergency, **transmit only when net control directs you**.

**Traffic** means formal written messages passed between net stations. A formal message (radiogram) starts with a **preamble**, the information needed to track the message. In its header, the **check** is the number of words in the text. Spell unusual words with the **phonetic alphabet** so they arrive correctly. **Winlink** relays email-style messages over radio, using addresses based on call signs.

| Organization | What it is |
|---|---|
| **ARES** (Amateur Radio Emergency Service) | Licensed amateurs who have **voluntarily registered** their qualifications and equipment for public-service communication |
| **RACES** (Radio Amateur Civil Emergency Service) | A Part 97 service for **civil defense** communication during national emergencies. Operators need **certification from a civil defense organization** besides their license |

**FCC rules always apply**, including under RACES or ARES. The one exception: in an emergency involving the **immediate safety of human life or protection of property**, an operator may transmit outside their privileges.

## Must-know summary

- 2 m offset 600 kHz; 70 cm offset 5 MHz.
- Can hear it but can't get in: check offset, then tone.
- 146.520 MHz = 2 m simplex calling frequency.
- Their call first, then yours.
- DMR: code plug, color code, talkgroup.
- QRM = interference, QSY = changing frequency. Band plans are voluntary.
- In a net, transmit only when net control directs you. RACES needs civil defense certification; ARES is volunteer registration.

## Check yourself

Answer each one aloud before opening it.

<details><summary>A 2 m repeater outputs on 147.000 MHz with a plus offset. Where does it listen?</summary>

147.000 + 0.600 = **147.600 MHz**.

</details>

<details><summary>You hear a repeater clearly, but it never comes back when you key up. What two settings do you check first?</summary>

The **offset** (direction and amount), then the **CTCSS tone**.

</details>

<details><summary>You want to call your friend directly on 2 m FM without a repeater. Where do you start?</summary>

On the **simplex calling frequency, 146.520 MHz**, then move to another simplex channel.

</details>

<details><summary>In what order do you say the call signs when calling a specific station?</summary>

**Their call first, then yours.**

</details>

<details><summary>What three things does a DMR code plug set?</summary>

Frequency, **color code** and **talkgroups**.

</details>

**Related cards:** `t2-repeater-offsets`, `t2-simplex-calling`, `t2-cant-access-repeater`, `t2-calling`, `t2-dmr` and `t2-q-signals` in [anki/cards/02-t2-operating.yaml](../anki/cards/02-t2-operating.yaml); `t1-repeater` and `t1-station-id` in [anki/cards/01-t1-rules.yaml](../anki/cards/01-t1-rules.yaml); `t4-squelch` in [anki/cards/04-t4-station.yaml](../anki/cards/04-t4-station.yaml).
**Sources:** 47 CFR [97.119](https://www.ecfr.gov/current/title-47/section-97.119), [97.205](https://www.ecfr.gov/current/title-47/section-97.205), [97.403](https://www.ecfr.gov/current/title-47/section-97.403), [97.407](https://www.ecfr.gov/current/title-47/section-97.407); pool groups T2A–T2C, T4A10, T4B ([pool](../anki/pool/technician-2026-2030.txt)).
