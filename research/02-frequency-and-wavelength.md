# Frequency and wavelength

**Read before:** sections T3B and T1B. **Cards:** [03-t3-propagation/cards.yaml](../03-t3-propagation/cards.yaml) (`t3-wavelength`, `t3-hf-vhf-uhf`, `t3-speed`), [01-t1-rules/cards.yaml](../01-t1-rules/cards.yaml) (`t1-bands`, `t1-tech-privileges`).

## What a radio wave is

A radio wave is an electric field and a magnetic field, at right angles to each other, traveling together. Every radio wave travels at the **speed of light**, about 300,000,000 meters per second, whatever its frequency.

- **Frequency** is how many cycles pass per second, in hertz (Hz). 146 MHz = 146 million cycles per second.
- **Wavelength** is the distance one cycle covers.

Because the speed is fixed, the two trade off: **higher frequency, shorter wavelength**.

## The one formula

**wavelength (m) = 300 ÷ frequency (MHz)**

- 146 MHz → 300 ÷ 146 ≈ 2 m. That's the **2-meter band**.
- 440 MHz → 300 ÷ 440 ≈ 0.7 m. That's the **70-centimeter band**.
- 50 MHz → 6 m. 28 MHz → about 10 m.

This is why hams name bands by wavelength. It also explains antenna sizes, since antennas are cut to a fraction of a wavelength (see [antennas and SWR](03-antennas-and-swr.md)).

## The spectrum names

| Name | Range | Ham examples | Behaves like |
|---|---|---|---|
| HF (high frequency) | 3–30 MHz | 80, 40, 15, 10 m | Can bounce off the ionosphere around the world |
| VHF (very high) | 30–300 MHz | 6 m, 2 m, 1.25 m | Mostly line of sight |
| UHF (ultra high) | 300–3000 MHz | 70 cm, 33 cm, 23 cm | Line of sight, absorbed by trees and rain at the top end |

## Where Technicians can operate

All amateur bands above 50 MHz, the most used being 6 m (50–54 MHz), 2 m (144–148 MHz) and 70 cm (420–450 MHz). On HF, voice is allowed only on 10 m, 28.300–28.500 MHz, plus Morse code on parts of 80, 40, 15 and 10 m. To check whether a frequency is in a band, convert it and compare: 52.525 MHz sits in 6 m; 146.52 MHz sits in 2 m.

## Sources

- 47 CFR [97.301](https://www.ecfr.gov/current/title-47/section-97.301), [97.305](https://www.ecfr.gov/current/title-47/section-97.305)
- Pool groups T3B, T1B ([pool](../pool/technician-2026-2030.txt))
