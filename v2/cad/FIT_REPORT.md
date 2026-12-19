# Fit report — Source Selector Box v2 Rev 1.14 (3 cable slots in the back instead of panel parts)

**Interference check:** 4 overlaps found, **0 unexpected**.

- M2 × 4 self-tapping screws (×4), port 1 (short: the UVB LED sits close) ↔ M1 · UVB LED module: 2.99 mm³ — M2 screws self-tap into the module face (intended)
- M2 × 6 self-tapping screws (×4), port 2 ↔ M2 · 425 nm LED module: 5.65 mm³ — M2 screws self-tap into the module face (intended)
- SMA905 → FC hybrid adapter (silver), port 3 ↔ Laser pigtail FC/APC connector (inside): 228.23 mm³ — pigtail FC/APC nut threaded onto the adapter FC end (intended)
- Butterfly ZIF socket (2 rows) ↔ BFLD-1392-10SM-FA butterfly laser: 11.72 mm³ — laser pins seated in the ZIF socket (intended)

## Designed fits

| Interface | Part | Printed | Clearance | Note |
|---|---|---|---|---|
| Gold flange on the module FACE | 12.61–12.81 sq | 13.3 sq × 1.0 pocket + 4× M2 | 0.25–0.35 / side (centring) | screwed from the front, like the coupon; pilots slotted for pitch 8.4–9.8 |
| RS-485 adapter cradle | ≈92 × 33 × 20 + USB | 34 wide rails | 0.5 / side | USB cable out the back notch |
| Laser driver height allowance | frame + ZIF (not measured) | 38 mm under the coil tray | — | raised from 24 because the tray sat tilted |
| Module nose in its wall window | 36 wide | 38.0 window | 1.0 / side | flush with the outside face |
| Module between guide rails | base 45 wide | bay 47.0 | 1.0 / side | loose; the 3 M3 floor screws centre it (±0.2) |
| Rear neck in module socket | Ø4.58 (measured) | Ø5.2 × 6.0 | 0.31 radial | neck up to 6.0 mm long |
| Barrel through front wall | Ø6.35 | Ø6.75 | 0.20 radial | clearance |
| SMA→FC adapter (port 3) | any body Ø8–14 (generic) | Ø14.6 wall hole + clamp bore | 0.3–3.3 radial | 2× M3 grub; alignment is inside the adapter |
| Pigtail FC/APC on adapter | FC M8 × 0.75 | free in Ø14.6 bore | ≥ 2.5 radial | screw on before inserting |
| UVB board seat | Ø15.6 (measured) | Ø16.1 | 0.25 radial (centring) | drops in from top |
| 425 nm star seat | Ø19.25 (measured) | Ø19.75 | 0.25 radial (centring) | drops in from top |
| Heatsink 20 × 20 pocket | 20.0 | 20.6 | 0.30 / side | slides in from top |
| Heatsink 25 × 25 pocket | 25.0 | 25.6 | 0.30 / side | slides in from top |
| LDD-700H bay | 20.3 wide | 21.6 | 0.95 / side | rails, hot-glue or tape |
| M3 heat-set inserts | M3 × 5.7 insert | Ø4.0 × 6.7 | — | standard for M3 × 4.6 OD inserts |
| M3 floor screws | M3 | Ø3.4 clr / Ø2.8 pilot | — | self-tap into module bases |
| Laser driver pads | 118 × 86, holes ≈111 × 76 (tape) | 16 × 16 pads | ±3 mm | VHB tape, or drill on assembly |
| Lid lip in box | — | 0.30 / side | 0.30 | slip fit |
| Probe nut on gold barrel | 1/4-36 UNS | 7.2 mm free thread in front of the module nose | — | SMA905 nut needs about 4 mm |

## Optical alignment

- Gold SMA905 receptacle #1 (port 1), screwed on the module face vs UVB LED 3535 + quartz dome (290–300 nm): Δx = 0.0 mm, Δz = 0.0 mm (nominal). Tolerance budget ±0.30 seat + ±0.15 LED on board ≈ ±0.45 mm worst case.
- Gold SMA905 receptacle #2 (port 2), screwed on the module face vs JH-3V14G45-T2B-M425 emitter + dome: Δx = 0.0 mm, Δz = 0.0 mm (nominal). Tolerance budget ±0.30 seat + ±0.15 LED on board ≈ ±0.45 mm worst case.
- UVB dome tip → gold neck tip (neck 3.7): 0.09 mm
- 425 nm dome tip → gold neck tip (neck 3.7): 0.01 mm

## Fiber bend radii

- SM laser pigtail (coiled on the tray, goes direct to port 3): R = 42.0 mm (need ≥ 20 mm (test report)) — OK

## Print-bed fit

| Part | X × Y × Z (mm) | 256 × 256 bed | 250 × 210 bed |
|---|---|---|---|
| A1_box | 210.0 × 207.0 × 69.0 | ✔ | ✔ |
| A2_lid | 210.0 × 207.0 × 11.0 | ✔ | ✔ |
| M1_UVB_module | 45.0 × 70.1 × 41.0 | ✔ | ✔ |
| M2_LED425_module | 45.0 × 77.2 × 41.0 | ✔ | ✔ |
| M3_laser_cord_guide | 45.0 × 80.0 × 40.0 | ✔ | ✔ |
| A6_fiber_coil_tray | 197.0 × 105.8 × 12.0 | ✔ | ✔ |