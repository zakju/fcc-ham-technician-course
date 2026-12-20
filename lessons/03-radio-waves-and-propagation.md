# Radio waves and propagation

Read this before Anki subject 3 (Radio waves and propagation). Band edges and privileges are in the [FCC rules](01-fcc-rules.md) lesson.

**After this lesson you can:** convert between frequency and wavelength, name the HF, VHF and UHF ranges, and explain why some signals stop at the horizon while others cross oceans.

## Part 1: What a radio wave is

### 1. Frequency and wavelength

A radio wave is energy traveling through space as an electric field and a magnetic field, at right angles to each other. Every radio wave travels at the **speed of light**: about 300,000,000 meters per second, at every frequency.

Two numbers describe a wave:

- **Frequency:** how many waves pass each second, in hertz (Hz). 146 MHz means 146 million waves per second.
- **Wavelength:** the length of one wave, in meters.

Since the speed never changes, packing in more waves per second means each one has to be shorter. **Higher frequency = shorter wavelength.**

![A 28 MHz wave about 10 m long next to a 146 MHz wave about 2 m long](images/wavelength.svg)

### 2. The one formula

> **wavelength in meters = 300 ÷ frequency in MHz**

| Frequency | Working | Wavelength | Band name |
|---|---|---|---|
| 146 MHz | 300 ÷ 146 | about 2 m | 2-meter band |
| 440 MHz | 300 ÷ 440 | about 0.7 m | 70-centimeter band |
| 50 MHz | 300 ÷ 50 | 6 m | 6-meter band |
| 28 MHz | 300 ÷ 28 | about 10 m | 10-meter band |

That's why ham bands are named in meters. Antennas are cut to fractions of a wavelength too (see [Antennas and feed lines](09-antennas-and-feed-lines.md)).

### 3. HF, VHF and UHF

| Name | Frequencies | Ham bands | How the signals behave |
|---|---|---|---|
| HF (high frequency) | 3–30 MHz | 80, 40, 15, 10 m | Can bounce off the sky and travel worldwide |
| VHF (very high frequency) | 30–300 MHz | 6, 2, 1.25 m | Mostly travel in straight lines |
| UHF (ultra high frequency) | 300–3000 MHz | 70, 33, 23 cm | Straight lines; trees and rain absorb them at the top end |

### 4. Where Technicians can transmit

Everything above 50 MHz, plus small parts of HF. The band edges, power limits and HF segments are in [FCC rules, section 3](01-fcc-rules.md#3-where-and-how-loud).

## Part 2: How far signals go

### 5. Straight lines vs bouncing

**VHF and UHF go in straight lines**, so their range is set by what each antenna can "see". The **radio horizon** is a little farther than the visible horizon, because the air bends radio waves slightly. These signals normally pass right through the upper atmosphere and don't come back. Raising the antenna helps more than adding power.

**HF bounces.** The **ionosphere** is a layer of electrically charged air, 50 to 400 km up. It bends HF signals back down to Earth, so they can hop across a continent or an ocean. It works best when the sun is active: near the peak of the 11-year **sunspot cycle**, 10 m (and sometimes 6 m) opens for long distances, mostly in daytime.

![VHF travels in a straight line to the horizon; HF bends back from the ionosphere and hops far](images/propagation.svg)

### 6. When VHF goes much farther than normal

| Name | What causes it | What you notice |
|---|---|---|
| Sporadic E | Patches of extra-charged air in a low layer of the ionosphere | Sudden strong signals from far away on 10, 6 and 2 m |
| Tropospheric ducting | A temperature inversion (warm air over cool air) traps the signal | VHF/UHF reaching about 300 miles |
| Meteor scatter | Meteors leave short-lived charged trails | Brief bursts; works best on 6 m |
| Aurora | Signals reflect off the northern lights | A raspy, distorted sound |
| Knife-edge diffraction | Signals bend over a sharp edge such as a ridge | Reception behind a hill |

If buildings block your path to a repeater, try aiming at something that **reflects** the signal toward it.

### 7. Why signals fade

- **Multipath:** the signal reaches you by more than one route (directly, plus bouncing off buildings). The copies add up in some spots and cancel in others. Moving the antenna a few feet can change the signal a lot. While driving, it causes a rapid flutter called **picket fencing**. For data, it causes errors.
- **Polarization** is the direction the electric field points, set by how the antenna is mounted. FM and repeaters use **vertical**; long-distance SSB and Morse on VHF/UHF use **horizontal**. If the two antennas don't match, the signal is much weaker. Signals that bounced off the ionosphere come back twisted, so on HF either orientation works.
- **Weather and trees:** trees absorb UHF and microwave signals. Rain cuts range at microwave frequencies but barely affects 10 m and 6 m.

## Must-know summary

- Wavelength (m) = 300 ÷ MHz. Higher frequency, shorter wavelength.
- HF 3–30 MHz, VHF 30–300 MHz, UHF 300–3000 MHz. All travel at the speed of light.
- VHF/UHF: line of sight. HF: bounces off the ionosphere.
- Sporadic E (10/6/2 m), ducting (temperature inversion), meteor scatter (6 m), aurora (raspy).

## Check yourself

Answer each one aloud before opening it.

<details><summary>What is the wavelength of a 50 MHz signal?</summary>

300 ÷ 50 = **6 m**, which is why it's called the 6-meter band.

</details>

<details><summary>Is 146 MHz HF, VHF or UHF?</summary>

**VHF** (30–300 MHz).

</details>

<details><summary>Why can a 10 m signal cross an ocean when a 2 m signal stops near the horizon?</summary>

10 m (HF) can **bend back off the ionosphere**; 2 m (VHF) normally passes through it.

</details>

<details><summary>A VHF signal fades in and out as you move the antenna a few feet. What's happening?</summary>

**Multipath**: copies of the signal add or cancel in different spots.

</details>

<details><summary>Your friend's antenna is vertical and yours is horizontal on a direct VHF path. What happens?</summary>

The signal is **much weaker**. Match polarization.

</details>

**Related cards:** [anki/cards/03-t3-propagation.yaml](../anki/cards/03-t3-propagation.yaml) (all), `t1-bands` and `t1-tech-privileges` in [anki/cards/01-t1-rules.yaml](../anki/cards/01-t1-rules.yaml).
**Sources:** 47 CFR [97.301](https://www.ecfr.gov/current/title-47/section-97.301), [97.305](https://www.ecfr.gov/current/title-47/section-97.305); pool groups T3A–T3C, T1B ([pool](../anki/pool/technician-2026-2030.txt)).
