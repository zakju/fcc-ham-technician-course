# Antennas, feed lines and SWR

**Read before:** sections T9A, T9B and T7C. **Cards:** [cards/09-t9-antennas.yaml](../cards/09-t9-antennas.yaml) (all), [cards/07-t7-circuits.yaml](../cards/07-t7-circuits.yaml) (`t7-swr`, `t7-dummy-load`, `t7-coax-care`), [cards/03-t3-propagation.yaml](../cards/03-t3-propagation.yaml) (`t3-polarization`).

Prerequisite: [frequency and wavelength](03-t3-waves-and-propagation.md).

## The chain

**Radio → feed line (coax) → antenna.** Power flows best when every link has the same impedance, which in ham radio is almost always **50 ohms**.

## Antenna length sets frequency

An antenna works best (is **resonant**) when its length is a set fraction of the wavelength.

- **Half-wave dipole:** length in feet ≈ 468 ÷ frequency in MHz.
- **Quarter-wave vertical:** half of that. On 2 m (146 MHz) that's about **19 inches**, the classic mobile whip.
- **Shorter antenna → higher resonant frequency.** Too low in frequency? Trim it.
- **Loading coils** make a physically short antenna act electrically longer. A handheld's rubber antenna is short and loaded, so it's **inefficient**; an external antenna is a big upgrade, especially inside a car, whose metal body shields the signal.

## Gain and direction

Antenna gain isn't extra power. It's power **redirected**: more signal one way, less elsewhere, compared with a reference antenna.

- **Dipole:** strongest broadside (perpendicular to the wire), weakest off the ends.
- **Yagi (beam):** concentrates signal in one direction; the most gain of the common types.
- **5/8-wave whip:** a little more gain than a 1/4-wave.
- **Polarization** is the orientation of the electric field, set by how the antenna is mounted. FM and repeaters use vertical; long-distance SSB and CW on VHF/UHF use horizontal. Mismatched antennas lose a lot of signal.

## Feed line

- Coax is popular because it's easy to install.
- **Loss rises with frequency.** Thicker cable (RG-213) loses less than thin (RG-58); air-insulated hardline least.
- Coax dies from **water**. Tape outdoor connectors, use a UV-resistant jacket. Type N connectors suit frequencies above 400 MHz; PL-259 is common on HF/VHF.

## SWR: is the match good?

When the antenna's impedance doesn't match the feed line, some power reflects back toward the radio. **SWR** (standing wave ratio) measures this.

- **1:1** is a perfect match; around 2:1 or lower is fine for most radios. 4:1 is a clear mismatch.
- High SWR makes solid-state radios **cut their power** to protect the output transistors, and adds loss in the feed line, where lost power becomes heat.
- SWR that **jumps around** usually means a loose connection.
- Measure with an SWR meter or directional wattmeter in the feed line; an **antenna analyzer** shows where the antenna is resonant.
- An **antenna tuner** matches the antenna system to the radio; it doesn't fix the antenna itself.
- To test a transmitter without radiating, use a **dummy load**: a 50-ohm resistor on a heat sink.

## Sources

- Pool groups T9A, T9B, T7C, T3A ([pool](../pool/technician-2026-2030.txt)); the 468 rule is standard practice, not a pool fact
