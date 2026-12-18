# Radio waves and propagation

**Read before:** sections T3A–T3C and T1B. **Cards:** [cards/03-t3-propagation.yaml](../cards/03-t3-propagation.yaml) (all), [cards/01-t1-rules.yaml](../cards/01-t1-rules.yaml) (`t1-bands`, `t1-tech-privileges`).

## Part 1: Frequency and wavelength

### What a radio wave is

A radio wave is an electric field and a magnetic field, at right angles to each other, traveling together. Every radio wave travels at the **speed of light**, about 300,000,000 meters per second, whatever its frequency.

- **Frequency** is how many cycles pass per second, in hertz (Hz). 146 MHz = 146 million cycles per second.
- **Wavelength** is the distance one cycle covers.

Because the speed is fixed, the two trade off: **higher frequency, shorter wavelength**.

### The one formula

**wavelength (m) = 300 ÷ frequency (MHz)**

- 146 MHz → 300 ÷ 146 ≈ 2 m. That's the **2-meter band**.
- 440 MHz → 300 ÷ 440 ≈ 0.7 m. That's the **70-centimeter band**.
- 50 MHz → 6 m. 28 MHz → about 10 m.

This is why hams name bands by wavelength. It also explains antenna sizes, since antennas are cut to a fraction of a wavelength (see [antennas and SWR](09-t9-antennas-and-swr.md)).

### The spectrum names

| Name | Range | Ham examples | Behaves like |
|---|---|---|---|
| HF (high frequency) | 3–30 MHz | 80, 40, 15, 10 m | Can bounce off the ionosphere around the world |
| VHF (very high) | 30–300 MHz | 6 m, 2 m, 1.25 m | Mostly line of sight |
| UHF (ultra high) | 300–3000 MHz | 70 cm, 33 cm, 23 cm | Line of sight, absorbed by trees and rain at the top end |

### Where Technicians can operate

All amateur bands above 50 MHz, the most used being 6 m (50–54 MHz), 2 m (144–148 MHz) and 70 cm (420–450 MHz). On HF, voice is allowed only on 10 m, 28.300–28.500 MHz, plus Morse code on parts of 80, 40, 15 and 10 m. To check whether a frequency is in a band, convert it and compare: 52.525 MHz sits in 6 m; 146.52 MHz sits in 2 m.

## Part 2: How far signals go

### Two regimes

**VHF and UHF travel mostly in straight lines.** Range depends on antenna height and what's in the way. The **radio horizon** is a little beyond the visible horizon, because the atmosphere bends radio waves slightly. Signals usually pass straight through the ionosphere, so they rarely go much farther.

**HF bounces.** The **ionosphere**, layers of charged gas 50 to 400 km up, bends HF signals back to Earth, so they can hop across continents. How well depends on the sun: around the **sunspot peak**, 10 m (and sometimes 6 m) opens for long distances via the F region, mainly from dawn to just after sunset. Ionospheric signals come back with a twisted (elliptical) polarization, so antenna orientation matters less on HF.

### Things that make VHF/UHF go farther

| Mode | Cause | Signature |
|---|---|---|
| Sporadic E | Patches of dense ionization in the E layer | Sudden strong signals on 10, 6 and 2 m from far away |
| Tropospheric ducting | Temperature inversions trap signals | VHF/UHF reaching ~300 miles regularly |
| Meteor scatter | Ionized trails of meteors | Brief bursts; best on 6 m |
| Aurora | Reflection off the aurora | Raspy, distorted signals |
| Knife-edge diffraction | Signals bending over a sharp edge like a ridge | Reception behind obstructions |

If buildings block a repeater, try finding a path that **reflects** off something to reach it.

### Things that make signals worse

- **Multipath:** the same signal arrives by several routes (direct plus reflections) and they add or cancel. Moving the antenna a few feet can change the signal a lot. While driving, this causes rapid flutter called **picket fencing**. For data, it raises error rates.
- **Trees** absorb UHF and microwave signals. **Rain** cuts range at microwave frequencies but barely affects 10 m and 6 m.
- **Fading** on HF comes from signals arriving by different paths and combining randomly.

### Practical takeaways

- For local VHF/UHF, height beats power: raise the antenna.
- For long distance as a Technician: watch for sporadic E on 6 m and 10 m in summer, and 10 m during the sunspot peak.

## Sources

- 47 CFR [97.301](https://www.ecfr.gov/current/title-47/section-97.301), [97.305](https://www.ecfr.gov/current/title-47/section-97.305)
- Pool groups T3A, T3B, T3C, T1B ([pool](../pool/technician-2026-2030.txt))
