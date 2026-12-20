# Safety

Read this before Anki subject 10 (Safety). Read [Electrical principles](05-electrical-principles.md) first. This is the lesson most worth remembering after the exam.

**After this lesson you can:** avoid the common ways to get shocked, burned or start a fire; ground a station against lightning; put up an antenna safely; and judge RF exposure.

## 1. Electric shock

Current flowing through the body can do three kinds of harm: it **heats tissue**, it **disrupts the body's own electrical signals** (the heart is the main danger), and it makes **muscles contract involuntarily**, so you may not be able to let go.

Basic protection:

- Use **three-wire** cords and plugs, and connect all equipment to a common safety ground.
- **Capacitors can stay charged after the power is off.** A switched-off power supply can still shock you, so discharge its capacitors before working inside.
- Measure high voltages only with a meter and leads **rated** for that voltage.

## 2. Fuses

A fuse is a deliberate weak link: it **cuts the power when too much current flows**.

- It goes **in series with the hot wire only**. In U.S. 120 V wiring the hot wire is **black**.
- **Never replace a fuse with a bigger one.** The fuse protects the wiring. A 20 A fuse in a 5 A circuit lets the wires overheat, which can start a fire.

## 3. Batteries

A battery without built-in protection can deliver a huge current. **Shorting its terminals**, even with a wrench or a coin, can cause burns, fire or an explosion. Charging or draining it too fast can make it **overheat or release gas**.

## 4. Lightning and grounding

- Install **lightning arresters** on a grounded panel where the feed lines enter the building.
- **Bond (connect) all ground rods together** with heavy wire or strap, so no dangerous voltage can build up between them.
- Keep ground wires **short and direct, with no sharp bends**. Lightning current doesn't follow sharp turns well.
- **Local electrical codes**, not FCC rules, set grounding requirements.

![Coax passes a lightning arrester on a grounded panel where it enters the house; all ground rods bonded together](images/grounding.svg)

## 5. Towers and antennas

- **Never climb alone.** Climbers need training, an approved harness and a tie-off to the tower at all times.
- Climb a **crank-up tower** only when it's fully lowered or mechanically locked.
- **Stay away from power lines.** Place an antenna so that if it falls, no part can come within **10 feet** of a power line. Never mount anything on a utility pole.
- On guy wires, a **safety wire through each turnbuckle** keeps vibration from loosening it.

![An antenna must be far enough from a power line that if it falls, no part comes within 10 feet](images/power-line-distance.svg)

## 6. RF exposure

Radio waves are **non-ionizing** radiation. Unlike X-rays or radioactivity, they don't carry enough energy to damage DNA. Their hazard is **heating** body tissue, the same way a microwave oven heats food.

What decides how much RF energy a person absorbs:

- **Power:** more power, more exposure.
- **Distance:** the most effective control. Moving the antenna away from people reduces exposure quickly.
- **The antenna's pattern:** where it points its signal.
- **Frequency:** the body absorbs some frequencies more than others. Limits are strictest from **30 to 300 MHz**, where the human body absorbs RF most efficiently.
- **Duty cycle:** the share of time spent transmitting. Exposure is averaged over time, so transmitting half as often allows twice the power density.

Touching an antenna while it transmits can cause a painful **RF burn**.

**Who is responsible:** the **station licensee** must keep everyone below the FCC limits, check by calculation (FCC OET Bulletin 65 or computer modeling) or by measurement with calibrated equipment, and **check again after any change** to the transmitter or antenna.

## Must-know summary

- Never upsize a fuse. Fuse goes in the hot (black) wire.
- Capacitors hold charge after power-off. Shorted batteries can explode.
- Bond all grounds; keep lightning ground wires short and straight.
- Never climb alone; stay 10 feet from power lines even if the antenna falls.
- RF is non-ionizing and heats tissue. Distance, power, frequency and duty cycle decide exposure; the licensee is responsible.

## Check yourself

Answer each one aloud before opening it.

<details><summary>A 5 A fuse keeps blowing. Why not put in a 20 A fuse?</summary>

The wiring could carry **too much current and start a fire**. Find the fault instead.

</details>

<details><summary>The power supply is unplugged. Is it safe to reach inside?</summary>

Not yet. Its **filter capacitors can still hold a charge**; discharge them first.

</details>

<details><summary>How far from a power line should an antenna go?</summary>

Far enough that **if it falls, no part comes within 10 feet** of the line.

</details>

<details><summary>You cut your transmit time in half. What happens to the allowed power density?</summary>

It **doubles**, because exposure is averaged over time.

</details>

<details><summary>Who is responsible for keeping people below RF exposure limits?</summary>

The **station licensee**.

</details>

**Related cards:** [anki/cards/10-t0-safety.yaml](../anki/cards/10-t0-safety.yaml) (all).
**Sources:** 47 CFR [1.1310](https://www.ecfr.gov/current/title-47/section-1.1310), [97.13(c)](https://www.ecfr.gov/current/title-47/section-97.13); pool groups T0A–T0C ([pool](../anki/pool/technician-2026-2030.txt)).
