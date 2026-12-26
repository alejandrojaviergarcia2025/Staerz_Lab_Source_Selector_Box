# Fit report — Source Selector Box v2 Rev 1.29 (taller driver space, print plates)

**Interference check:** 4 overlaps found, **0 unexpected**.

- M2 × 4 self-tapping screws (×4) ↔ UVB LED module: 2.99 mm³ — M2 screws self-tap into the module face (intended)
- M2 × 6 self-tapping screws (×4) ↔ 425 nm LED module: 5.65 mm³ — M2 screws self-tap into the module face (intended)
- SMA905 → FC hybrid adapter (silver) ↔ Laser pigtail FC/APC connector (inside): 228.23 mm³ — pigtail FC/APC nut threaded onto the adapter FC end (intended)
- Butterfly ZIF sockets (2 black strips, 7 pins each) ↔ BFLD-1392-10SM-FA butterfly laser (14-pin, 29.97 × 12.7 × 8.17): 3.78 mm³ — laser pins seated in the ZIF socket (intended)

## Designed fits

| Interface | Part | Printed | Clearance | Note |
|---|---|---|---|---|
| Gold flange on the module FACE | 12.61–12.81 sq | 13.3 sq × 1.0 pocket + 4× M2 | 0.25–0.35 / side (centring) | screwed from the front, like the coupon; pilots slotted for pitch 8.4–9.8 |
| RS-485 adapter cradle | ≈92 × 33 × 20 + USB | 34 wide rails | 0.5 / side | USB cable out the back notch |
| Laser driver height allowance | frame + ZIF (not measured) | 50 mm from pad top to the coil tray | ≥ 2 mm air | driver incl. tallest part ≤ 47 mm above the pads (VHB ≈ 1 mm) |
| Module nose in its wall window | 36 wide | 38.0 window | 1.0 / side, 2.0 on top | top +1 mm for bridge sag; nose chamfered 45° underneath |
| Module between guide rails | base 45 wide | bay 47.0 | 1.0 / side | loose; the 3 M3 floor screws centre it (±0.2) |
| Rear neck in module neck hole | Ø4.58 (measured) | Ø5.0 hole, then Ø6.4 chamber | 0.21 radial | centres the flange; ream with a 5 mm drill if tight |
| Barrel through front wall | Ø6.35 | Ø6.75 | 0.20 radial | clearance |
| SMA→FC adapter (port 3) | any body Ø8–14 (generic) | Ø14.6 wall hole + clamp bore | 0.3–3.3 radial | 2× M3 grub; alignment is inside the adapter |
| Pigtail FC/APC on adapter | FC M8 × 0.75 | free in Ø14.6 bore | ≥ 2.5 radial | screw on before inserting |
| UVB board in its cavity | Ø15.6 (measured) | free cavity 22 wide, no seat | ≥ 3 mm radial | solder room ≥ 3.0 mm in front of the board |
| 425 nm star in its cavity | Ø19.25 (measured) | free cavity 27 wide, no seat | ≥ 3.8 mm radial | solder room 5 mm in front of the star |
| Printed pusher 20 × 20 × 8 (UVB) | 20.0 | 22.0 cavity | 1.0 / side | later: aluminium 20 × 20 × 6 + 2 mm push plate in the same space |
| Printed pusher 25 × 25 × 12 (425) | 25.0 | 27.0 cavity | 1.0 / side | later: aluminium 25 × 25 × 10 + 2 mm push plate in the same space |
| M3 heat-set inserts | M3 × 5.7 insert | Ø4.0 × 6.7 | — | standard for M3 × 4.6 OD inserts |
| M3 floor screws | M3 | Ø3.4 clr / Ø2.8 pilot | — | M3 × 8 front pair of M1/M2; M3 × 6 rear-centre and all 3 on M3 |
| Laser driver pads | 118 × 86, holes ≈111 × 76 (tape) | 16 × 16 pads | ±3 mm | VHB tape, or drill on assembly |
| Lid lip in box | — | 0.30 / side | 0.30 | slip fit |
| Probe nut on gold barrel | 1/4-36 UNS | 7.2 mm free thread in front of the module nose | — | SMA905 nut needs about 4 mm |

## Optical alignment

- Gold SMA905 receptacle, UVB port vs UVB LED 3535 + quartz dome (290–300 nm): Δx = 0.0 mm, Δz = 0.0 mm (nominal). Tolerance budget ±0.30 seat + ±0.15 LED on board ≈ ±0.45 mm worst case.
- Gold SMA905 receptacle, 425 nm port vs JH-3V14G45-T2B-M425 emitter + dome: Δx = 0.0 mm, Δz = 0.0 mm (nominal). Tolerance budget ±0.30 seat + ±0.15 LED on board ≈ ±0.45 mm worst case.
- UVB dome tip → gold neck tip (neck 3.7): 0.09 mm
- 425 nm dome tip → gold neck tip (neck 3.7): 0.01 mm

## Fiber bend radii

- SM laser pigtail (coiled on the tray, goes direct to port 3): R = 42.0 mm (need ≥ 20 mm (test report)) — OK

## Print-bed fit

| Part | X × Y × Z (mm) | 256 × 256 bed | 250 × 210 bed |
|---|---|---|---|
| A1_box | 210.0 × 207.0 × 79.0 | ✔ | ✔ |
| A2_lid | 210.0 × 207.0 × 8.0 | ✔ | ✔ |
| M1_UVB_module | 45.0 × 68.1 × 45.0 | ✔ | ✔ |
| M2_LED425_module | 45.0 × 69.2 × 45.0 | ✔ | ✔ |
| M3_laser_cord_guide | 45.0 × 80.0 × 40.0 | ✔ | ✔ |
| A6_fiber_coil_tray | 197.0 × 106.0 × 12.0 | ✔ | ✔ |