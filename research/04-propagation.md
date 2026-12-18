# Propagation: how far signals go

**Read before:** sections T3A and T3C. **Cards:** [03-t3-propagation/cards.yaml](../03-t3-propagation/cards.yaml) (`t3-line-of-sight`, `t3-multipath`, `t3-modes`, `t3-weather`, `t3-polarization`).

Prerequisite: [frequency and wavelength](02-frequency-and-wavelength.md).

## Two regimes

**VHF and UHF travel mostly in straight lines.** Range depends on antenna height and what's in the way. The **radio horizon** is a little beyond the visible horizon, because the atmosphere bends radio waves slightly. Signals usually pass straight through the ionosphere, so they rarely go much farther.

**HF bounces.** The **ionosphere**, layers of charged gas 50 to 400 km up, bends HF signals back to Earth, so they can hop across continents. How well depends on the sun: around the **sunspot peak**, 10 m (and sometimes 6 m) opens for long distances via the F region, mainly from dawn to just after sunset. Ionospheric signals come back with a twisted (elliptical) polarization, so antenna orientation matters less on HF.

## Things that make VHF/UHF go farther

| Mode | Cause | Signature |
|---|---|---|
| Sporadic E | Patches of dense ionization in the E layer | Sudden strong signals on 10, 6 and 2 m from far away |
| Tropospheric ducting | Temperature inversions trap signals | VHF/UHF reaching ~300 miles regularly |
| Meteor scatter | Ionized trails of meteors | Brief bursts; best on 6 m |
| Aurora | Reflection off the aurora | Raspy, distorted signals |
| Knife-edge diffraction | Signals bending over a sharp edge like a ridge | Reception behind obstructions |

If buildings block a repeater, try finding a path that **reflects** off something to reach it.

## Things that make signals worse

- **Multipath:** the same signal arrives by several routes (direct plus reflections) and they add or cancel. Moving the antenna a few feet can change the signal a lot. While driving, this causes rapid flutter called **picket fencing**. For data, it raises error rates.
- **Trees** absorb UHF and microwave signals. **Rain** cuts range at microwave frequencies but barely affects 10 m and 6 m.
- **Fading** on HF comes from signals arriving by different paths and combining randomly.

## Practical takeaways

- For local VHF/UHF, height beats power: raise the antenna.
- For long distance as a Technician: watch for sporadic E on 6 m and 10 m in summer, and 10 m during the sunspot peak.

## Sources

- Pool groups T3A, T3C ([pool](../pool/technician-2026-2030.txt))
