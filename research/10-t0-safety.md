# Safety: electricity, towers and RF

**Read before:** sections T0A, T0B and T0C. **Cards:** [cards/10-t0-safety.yaml](../cards/10-t0-safety.yaml) (all).

Prerequisite: [Ohm's law and power](05-t5-ohms-law-and-power.md). This lesson is the one most worth remembering after the exam.

## Electricity

- Current through the body heats tissue, disrupts cells' electrical signals and causes involuntary muscle contractions (you may not be able to let go). The heart is the main danger.
- **Fuses** cut power on overload. They go **in series with the hot wire** (black in U.S. 120 V wiring). **Never** replace a fuse with a bigger one: the wiring then carries more current than it's rated for, and that starts fires.
- Use **three-wire** cords and a common safety ground.
- **Capacitors hold charge after power is off.** Power supplies can still shock you; discharge them before working inside.
- Measure high voltage only with a meter and leads **rated** for it.

## Batteries

A battery without protection circuitry can deliver huge current. **Shorting its terminals** can cause burns, fire or an explosion. Charging or discharging it too fast can **overheat it or make it vent gas**. Lithium packs need their protection circuits.

## Lightning and grounding

- Put **lightning arresters** on a grounded panel where feed lines enter the building.
- **Bond all ground rods** together with heavy wire or strap, so no voltage difference builds up between them.
- Keep ground connections **short and direct, without sharp bends**: lightning's fast current doesn't follow sharp turns well.
- **Local electrical codes** set the grounding requirements.

## Towers and antennas

- **Never climb alone.** Training, an approved harness and tie-off at all times.
- Climb a **crank-up tower** only when it's fully retracted or mechanically locked.
- **Power lines kill.** Place antennas so that if one falls, no part can come within **10 feet** of a power line. Never attach an antenna to a utility pole.

## RF exposure

Radio waves are **non-ionizing**: unlike X-rays or radioactivity, they don't have the energy to break chemical bonds or damage DNA. Their hazard is **heating**, the way a microwave oven works.

- **What sets exposure:** frequency, power, distance from the antenna, and the antenna's pattern. Moving the antenna away from people is the easiest fix.
- **Frequency matters** because the body absorbs some frequencies more. Limits are strictest around **30–300 MHz**, where the human body resonates.
- **Duty cycle**, the share of time transmitting, sets the **average** exposure. Transmitting half the time allows twice the power density.
- Touching an antenna while it transmits can cause an **RF burn**.
- The **station licensee** is responsible for keeping people below FCC limits, checked by calculation or measurement, and must **re-check after any change** to the transmitter or antenna.

## Sources

- 47 CFR [1.1310](https://www.ecfr.gov/current/title-47/section-1.1310), [97.13(c)](https://www.ecfr.gov/current/title-47/section-97.13)
- Pool groups T0A, T0B, T0C ([pool](../pool/technician-2026-2030.txt))
