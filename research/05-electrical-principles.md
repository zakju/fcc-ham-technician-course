# Electrical principles

Read this before Anki subject 5 (Electrical principles). It also makes subjects 6, 7 and 9 easier.

**After this lesson you can:** explain voltage, current and resistance; solve any Ohm's law or power question in the pool; convert units like mA and MHz; and work out decibels and battery run time.

## 1. Three quantities, one picture

Picture water flowing through a hose:

- **Voltage** is the pressure pushing the water. Unit: volt (V). Symbol in formulas: **E**.
- **Current** is how much water flows. Unit: ampere, or amp (A). Symbol: **I**.
- **Resistance** is how narrow the hose is. Unit: ohm (Ω). Symbol: **R**.

More pressure pushes more flow. A narrower hose lets less through. Current only flows when there is a voltage *difference* between two points. The letters E (electromotive force) and I (intensity) are traditional; R is resistance.

## 2. Ohm's law

The three are tied together by one formula:

> **E = I × R**  (voltage = current × resistance)

Rearrange it to find whichever one is missing:

> **I = E ÷ R**  and  **R = E ÷ I**

**Memory aid:** draw a triangle with E on top and I and R side by side underneath. Cover the letter you want. If the other two sit side by side, multiply them; if one is above the other, divide.

**Worked examples** (the same shape as the exam questions):

| Question | Working | Answer |
|---|---|---|
| 90 V makes 3 A flow. What is the resistance? | R = 90 ÷ 3 | 30 Ω |
| 120 V across 80 Ω. What is the current? | I = 120 ÷ 80 | 1.5 A |
| 2 A through 10 Ω. What is the voltage? | E = 2 × 10 | 20 V |

## 3. Power

Power is how fast electrical energy is used, measured in **watts (W)**:

> **P = E × I**  (watts = volts × amps)

| Question | Working | Answer |
|---|---|---|
| 13.8 V at 10 A. How much power? | P = 13.8 × 10 | 138 W |
| 120 W from a 12 V supply. How much current? | I = 120 ÷ 12 | 10 A |

The same math works around the house: a 1500 W heater on a 120 V outlet draws 1500 ÷ 120 = 12.5 A.

## 4. Series and parallel

- **Series** means one single path, like beads on a string. The **current is the same** through every part.
- **Parallel** means side-by-side paths, like the outlets in a house. The **voltage is the same** across every part.

## 5. Unit prefixes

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

## 6. Decibels

Decibels (dB) describe a *change* in power. One rule covers every pool question:

- **Doubling power = +3 dB.** Halving it = −3 dB.
- **×10 power = +10 dB.**

So ×4 is two doublings, +6 dB. Going from 12 W down to 3 W is a quarter, −6 dB.

## 7. Two practical uses

- **Battery run time ≈ amp-hours ÷ average current.** A 20 Ah battery powering a radio that averages 2 A lasts about 10 hours.
- **Using a multimeter:** to measure voltage, touch the probes across the part (in parallel). To measure current, the meter must be in the path of the current (in series). Measure resistance only with the power off.

## Must-know summary

- E = I × R, I = E ÷ R, R = E ÷ I. P = E × I.
- Series: same current. Parallel: same voltage.
- ×2 power = 3 dB, ×10 = 10 dB.
- Prefixes step by 1000.

**Related cards:** [cards/05-t5-electrical.yaml](../cards/05-t5-electrical.yaml) (all), `t4-battery-runtime` in [cards/04-t4-station.yaml](../cards/04-t4-station.yaml), `t7-multimeter` in [cards/07-t7-circuits.yaml](../cards/07-t7-circuits.yaml).
**Sources:** pool groups T5A–T5D, T4A09, T7D ([pool](../pool/technician-2026-2030.txt)).
