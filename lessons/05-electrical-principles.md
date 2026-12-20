# Electrical principles

Read this before Anki subject 5 (Electrical principles). It also makes subjects 6, 7 and 9 easier.

**After this lesson you can:** explain voltage, current and resistance; tell AC from DC; solve any Ohm's law or power question in the pool; convert units like mA and MHz; and work out decibels and battery run time.

## 1. Three quantities, one picture

Picture water flowing through a hose:

- **Voltage** is the pressure pushing the water. Unit: volt (V). Symbol in formulas: **E**.
- **Current** is how much water flows. Unit: ampere, or amp (A). Symbol: **I**.
- **Resistance** is how narrow the hose is. Unit: ohm (Ω). Symbol: **R**.

More pressure pushes more flow. A narrower hose lets less through. Current only flows when there is a voltage *difference* between two points. The letters E (electromotive force) and I (intensity) are traditional; R is resistance.

## 2. AC, DC and what conducts

- **DC** (direct current) flows one way, like from a battery. **AC** (alternating current) keeps reversing direction, like from a wall outlet. The number of complete back-and-forth cycles per second is its **frequency**, measured in **hertz (Hz)**. Radio signals are AC at very high frequencies.
- **Conductors** such as copper and other metals carry current easily because they have many free electrons. **Insulators** such as glass and plastic block it.
- Two parts store energy instead of using it up. A **capacitor** stores it in an electric field (capacitance, unit **farad**). An **inductor**, a coil of wire, stores it in a magnetic field (inductance, unit **henry**).
- **Impedance** is the opposition to AC, measured in ohms like resistance. Matching impedance is what SWR is about (see [Antennas and feed lines](09-antennas-and-feed-lines.md)).

## 3. Ohm's law

The three are tied together by one formula:

> **E = I × R**  (voltage = current × resistance)

Rearrange it to find whichever one is missing:

> **I = E ÷ R**  and  **R = E ÷ I**

**Memory aid:** the triangle below. Cover the letter you want. If the other two sit side by side, multiply them; if one is above the other, divide.

![Ohm's law triangle E over I and R, and power triangle P over E and I](images/ohms-law.svg)

**Worked examples** (the same shape as the exam questions):

| Question | Working | Answer |
|---|---|---|
| 90 V makes 3 A flow. What is the resistance? | R = 90 ÷ 3 | 30 Ω |
| 120 V across 80 Ω. What is the current? | I = 120 ÷ 80 | 1.5 A |
| 2 A through 10 Ω. What is the voltage? | E = 2 × 10 | 20 V |

## 4. Power

Power is how fast electrical energy is used, measured in **watts (W)**:

> **P = E × I**  (watts = volts × amps)

| Question | Working | Answer |
|---|---|---|
| 13.8 V at 10 A. How much power? | P = 13.8 × 10 | 138 W |
| 120 W from a 12 V supply. How much current? | I = 120 ÷ 12 | 10 A |

The same math works around the house: a 1500 W heater on a 120 V outlet draws 1500 ÷ 120 = 12.5 A.

## 5. Series and parallel

- **Series** means one single path, like beads on a string. The **current is the same** through every part.
- **Parallel** means side-by-side paths, like the outlets in a house. The **voltage is the same** across every part.

## 6. Unit prefixes

Each step is ×1000. Moving one step means moving the decimal point three places.

| Prefix | Means | Example |
|---|---|---|
| pico (p) | one trillionth (10⁻¹²) | 1,000,000 pF = 1 µF |
| nano (n) | one billionth (10⁻⁹) | 1 nF = 1000 pF |
| micro (µ) | one millionth (10⁻⁶) | 1 µV = 0.000001 V |
| milli (m) | one thousandth (10⁻³) | 1.5 A = 1500 mA |
| kilo (k) | thousand (10³) | 3.525 MHz = 3525 kHz |
| mega (M) | million (10⁶) | 1,500,000 Hz = 1500 kHz = 1.5 MHz |
| giga (G) | billion (10⁹) | 2425 MHz = 2.425 GHz |

## 7. Decibels

Decibels (dB) describe a *change* in power. One rule covers every pool question:

- **Doubling power = +3 dB.** Halving it = −3 dB.
- **×10 power = +10 dB.**

| Change | Working | Answer |
|---|---|---|
| 5 W to 10 W | one doubling | +3 dB |
| 5 W to 20 W | two doublings | +6 dB |
| 12 W to 3 W | two halvings | −6 dB |
| 10 W to 100 W | ×10 | +10 dB |

## 8. Two practical uses

- **Battery run time ≈ amp-hours ÷ average current.** A 20 Ah battery powering a radio that averages 2 A lasts about 10 hours.
- **Using a multimeter:** to measure voltage, touch the probes across the part (in parallel). To measure current, the meter must be in the path of the current (in series). Measure resistance only with the power off.

![A voltmeter connected across a resistor in parallel; an ammeter inserted in series](images/meter-connections.svg)

## Must-know summary

- DC flows one way, AC reverses (frequency in Hz). Capacitor: electric field. Inductor: magnetic field.
- E = I × R, I = E ÷ R, R = E ÷ I. P = E × I.
- Series: same current. Parallel: same voltage.
- ×2 power = 3 dB, ×10 = 10 dB.
- Prefixes step by 1000.

## Check yourself

Answer each one aloud before opening it.

<details><summary>A 12 V radio draws 2.5 A. How much power does it use?</summary>

P = E × I = 12 × 2.5 = **30 W**.

</details>

<details><summary>What current flows when 120 V is applied across 80 Ω?</summary>

I = E ÷ R = 120 ÷ 80 = **1.5 A**.

</details>

<details><summary>How many kHz is 3.525 MHz?</summary>

One step down multiplies by 1000: **3525 kHz**.

</details>

<details><summary>An amplifier raises 25 W to 100 W. How many dB is that?</summary>

Two doublings, so **+6 dB**.

</details>

<details><summary>Which stores energy in a magnetic field, a capacitor or an inductor?</summary>

An **inductor** (a coil). A capacitor uses an electric field.

</details>

**Related cards:** [anki/cards/05-t5-electrical.yaml](../anki/cards/05-t5-electrical.yaml) (all), `t4-battery-runtime` in [anki/cards/04-t4-station.yaml](../anki/cards/04-t4-station.yaml), `t7-multimeter` in [anki/cards/07-t7-circuits.yaml](../anki/cards/07-t7-circuits.yaml).
**Sources:** pool groups T5A–T5D, T4A09, T7D ([pool](../anki/pool/technician-2026-2030.txt)).
