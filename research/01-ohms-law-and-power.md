# Ohm's law and power

**Read before:** sections T5A–T5D, then T6 and T7D. **Cards:** [05-t5-electrical/cards.yaml](../05-t5-electrical/cards.yaml) (`t5-ohms-law`, `t5-power`, `t5-current-voltage`, `t5-series-parallel`, `t5-units`, `t5-prefixes`, `t5-decibels`), [04-t4-station/cards.yaml](../04-t4-station/cards.yaml) (`t4-battery-runtime`), [07-t7-circuits/cards.yaml](../07-t7-circuits/cards.yaml) (`t7-multimeter`).

## The water picture

Think of a circuit as water in pipes:

| Electricity | Symbol | Unit | Water picture |
|---|---|---|---|
| Voltage (potential difference) | E | volt (V) | Pressure |
| Current (flow of electrons) | I | ampere (A) | Flow rate |
| Resistance | R | ohm (Ω) | Narrowness of the pipe |
| Power (rate of using energy) | P | watt (W) | Work the flow does per second |

A **difference** in voltage is what pushes current. No difference, no flow, which is why a bird on one power line is fine.

## The two formulas

**Ohm's law:** E = I × R. Rearranged: I = E ÷ R and R = E ÷ I. Memory aid: write E on top, I and R below; cover the one you want.

**Power:** P = E × I. Watts are volts times amps.

Worked examples, the same shape as the pool questions:

- 90 V pushes 3 A. Resistance? R = 90 ÷ 3 = **30 Ω**.
- 120 V across 80 Ω. Current? I = 120 ÷ 80 = **1.5 A**.
- 13.8 V at 10 A. Power? P = 13.8 × 10 = **138 W**.
- 120 W at 12 V. Current? I = 120 ÷ 12 = **10 A**.

In everyday life the same math sizes a fuse, a power supply or an extension cord: a 1500 W heater on 120 V draws 12.5 A.

## Series and parallel

- **Series** (one path, like beads on a string): the **current** is the same through every part; the voltages add up.
- **Parallel** (side by side, like outlets in a house): the **voltage** is the same across every part; the currents add up.

## Prefixes and conversions

Move the decimal three places per step: pico (10⁻¹²) · nano (10⁻⁹) · micro (10⁻⁶) · milli (10⁻³) · base unit · kilo (10³) · mega (10⁶) · giga (10⁹).
1.5 A = 1500 mA. 3.525 MHz = 3525 kHz. 2425 MHz = 2.425 GHz.

## Decibels in one rule

Every doubling of power is about **+3 dB**; every ×10 is **+10 dB**. So ×4 = +6 dB, and going from 12 W to 3 W (a quarter) is −6 dB.

## Batteries and meters

- Run time ≈ amp-hours ÷ average current. A 20 Ah battery at 2 A lasts about 10 hours.
- A **voltmeter** goes **across** (in parallel with) a part; an **ammeter** goes **in line** (in series). Measure resistance only with power **off**.

## Sources

- Pool groups T5A–T5D, T4A09, T7D ([pool](../pool/technician-2026-2030.txt))
