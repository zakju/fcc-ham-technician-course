# Antennas and feed lines

Read this before Anki subject 9 (Antennas and feed lines) and subject 7, section 3 (SWR, feed lines and dummy loads). Read [Radio waves and propagation](03-radio-waves-and-propagation.md) first.

**After this lesson you can:** work out how long an antenna should be, explain antenna gain, choose feed line, and say what an SWR reading means.

## 1. The chain

A station is a chain: **radio → feed line → antenna**. The feed line is usually **coax** (coaxial cable). Power moves along the chain best when every link has the same **impedance**, its opposition to AC current, measured in ohms. In ham radio that's almost always **50 ohms**.

## 2. Antenna length sets the frequency

An antenna works best on the frequency where its length is a set fraction of the wavelength. That frequency is its **resonant** frequency.

- **Half-wave dipole** (a wire split in the middle, fed at the center): length in feet ≈ **468 ÷ frequency in MHz**.
- **Quarter-wave vertical** (a single upright rod): half of that. On 2 m (146 MHz) it comes to about **19 inches**, the classic car antenna.

| Antenna | Working | Length |
|---|---|---|
| Half-wave dipole for 28.4 MHz (10 m) | 468 ÷ 28.4 | about 16.5 ft |
| Half-wave dipole for 146 MHz (2 m) | 468 ÷ 146 | about 3.2 ft |
| Quarter-wave vertical for 146 MHz | 3.2 ft ÷ 2 | about 1.6 ft, or 19 inches |

Making an antenna **shorter raises** its resonant frequency; making it longer lowers it. Trimming is how antennas are tuned.

A **loading coil** makes a short antenna act as if it were longer. A handheld radio's flexible rubber antenna is short and loaded, so it's **inefficient**. Inside a car it's worse, because the metal body blocks the signal. An outside antenna makes a big difference.

## 3. Gain means direction, not extra power

An antenna can't create power, but it can **aim** it. **Gain** is how much stronger the signal is in its best direction than a reference antenna's.

- A **dipole** sends most of its signal **broadside**, sideways from the wire, and little off its ends.
- A **Yagi** (a "beam", the rooftop TV-antenna shape) concentrates the signal in one direction. It has the most gain of the common types.
- A **5/8-wave** whip has a little more gain than a 1/4-wave whip.

![Top view: a dipole radiates broadside in two lobes; a Yagi focuses one lobe forward](images/antenna-patterns.svg)

How the antenna is mounted also sets its **polarization**; see [Radio waves and propagation, section 7](03-radio-waves-and-propagation.md#7-why-signals-fade).

## 4. Feed line

- Coax is popular because it's easy to run and install.
- All feed line wastes some power as heat, and **loss grows with frequency**. Water in the connectors, high SWR and extra connectors all add loss.
- Thicker coax loses less: **RG-213 loses less than RG-58**. Air-insulated hardline loses least.
- Water ruins coax. Tape outdoor connectors and use a jacket that resists sunlight (UV), which otherwise cracks it.
- Connectors: **Type N** for frequencies above 400 MHz; **PL-259** is common on HF and VHF.

## 5. SWR: how good is the match?

If the antenna's impedance doesn't match the feed line's, part of the power **bounces back** toward the radio instead of radiating. The **standing wave ratio (SWR)** measures how much.

| SWR reading | Meaning |
|---|---|
| 1:1 | Perfect match |
| About 2:1 or lower | Fine for most radios |
| 4:1 | Clear mismatch; fix the antenna or connections |

![Matched antenna: all power goes out. Mismatched antenna: part of the power reflects back to the radio](images/swr.svg)

What high SWR does: modern radios **reduce their power** to protect their output transistors, and the feed line wastes more power as heat. An SWR reading that **jumps around** usually means a loose connection.

Tools:

- **SWR meter or directional wattmeter:** goes in the feed line and shows the match.
- **Antenna analyzer:** shows which frequency the antenna is resonant on.
- **Antenna tuner:** matches the antenna system to the radio. It doesn't change the antenna itself.
- **Dummy load:** a 50-ohm resistor on a heat sink that absorbs power, so a transmitter can be tested without going on the air.

## Must-know summary

- Shorter antenna = higher frequency. 2 m quarter-wave ≈ 19 inches.
- Gain = focusing in one direction. Yagi = most gain. Dipole = strongest broadside.
- Coax is 50 ohms; loss rises with frequency; RG-213 beats RG-58.
- SWR 1:1 is perfect; high SWR makes the radio cut its power.

## Check yourself

Answer each one aloud before opening it.

<details><summary>A dipole resonates a little below the frequency you want. Lengthen it or shorten it?</summary>

**Shorten** it. Shorter raises the resonant frequency.

</details>

<details><summary>Does a high-gain antenna put out more power than the radio sends it?</summary>

No. It **focuses** the same power in one direction.

</details>

<details><summary>The SWR reading jumps around while the wind blows. Likely cause?</summary>

A **loose connection** in the antenna or feed line.

</details>

<details><summary>Which loses less at the same frequency, RG-58 or RG-213?</summary>

**RG-213**, the thicker cable.

</details>

<details><summary>Why does a modern radio cut its power when SWR is high?</summary>

To **protect its output transistors** from the reflected power.

</details>

**Related cards:** [anki/cards/09-t9-antennas.yaml](../anki/cards/09-t9-antennas.yaml) (all); `t7-swr`, `t7-dummy-load` and `t7-coax-care` in [anki/cards/07-t7-circuits.yaml](../anki/cards/07-t7-circuits.yaml); `t3-polarization` in [anki/cards/03-t3-propagation.yaml](../anki/cards/03-t3-propagation.yaml).
**Sources:** pool groups T9A, T9B, T7C, T3A ([pool](../anki/pool/technician-2026-2030.txt)). The 468 rule and the 2:1 SWR guideline are standard practice, not pool facts.
