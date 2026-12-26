# Source Selector Box v2 (SCOPE CO₂) — Print & Assembly Guide, Rev 1.28

Rev 1.28 fixes everything found by an independent pre-print review (`INDEPENDENT_REVIEW.md`, prompt in `REVIEW_PROMPT.md`). After the fixes:

- **Clashes:** every part against every other part, 0 unexpected (`FIT_REPORT.md`).
- **Assembly:** every step simulated along its real path, 27/27 OK (`ASSEMBLY_CHECK.md`).
- **Screws, probe, walls:** screw holes, probe access and wall thickness all OK, 27/27 (`REVIEW_CHECK.md`).
- **Reviewer's own scripts:** re-run on this model, all pass:
  - M2 bite behind the gold piece: UVB 2.3 mm, 425 4.4 mm.
  - Tray screw heads and the hex key clear the coil rim.
  - No tray wall prints in mid-air.
  - Longest bridge in the box: 40 mm (partition windows).

## 0. Before printing (do these first)

| Check | How | Why |
|---|---|---|
| **Gold pieces + probe** | Screw the Avantes probe fully onto each bare gold piece by hand. It must seat with no force. | The SMA905 ferrule (Ø3.17 × 9.9 mm) has to slide almost 10 mm into the gold piece. If it doesn't, ports 1 and 2 can't work. |
| **Flange thickness and hole pitch** | Measure both with calipers. | The model assumes 1.75 mm thick and a pitch of 8.4–9.8 mm. M2 screw length = flange + 2.3 mm (UVB) or flange + 4.4 mm (425), rounded down. With 1.75 mm that gives M2 × 4 and M2 × 6. |
| **Face test coupon** | Print `P_face_test_coupon.stl` (a few minutes). Screw a gold piece on with the real M2 screws and check that the probe still seats. | It is the real front 6 mm of both LED modules, printed the same way up. |
| **SMA → FC adapter** | Buy it, then measure it before printing the laser module. | A round body Ø8–14 mm fits the Ø14.6 bore; a square-flange adapter does not. At least 6 mm of SMA thread must stick out in front so you can grip the probe nut. |
| **Laser driver height** | Measure from the bottom of the red plate to its tallest part (ZIFs, capacitors). | It must be **≤ 37 mm** (40 mm to the tray, minus about 1 mm of VHB, leaving ≥ 2 mm of air). Also check that the 4 corner holes have no screw heads or standoffs underneath, where the VHB pads go. |
| **Aluminium heatsinks** | Buy two: 20 × 20 × ≤ 6 mm (UVB) and 25 × 25 × 10 mm (425, e.g. CUI HSB24-252510). | Both are **required**. The 425 LED gives off about 1.5 W of heat at 0.665 A, and a printed pusher would run 100 K or more too hot. The 425 sink plus tape must be ≤ 10.55 mm long. |

## 1. What to print

| File | Qty | Material | Orientation | Size (mm) | Notes |
|---|---|---|---|---|---|
| `A1_box.stl` | 1 | PETG | Upright, open top up | 210 × 207 × 69 | About 9–10 h. Use a bed ≥ 256 mm: on a 250 × 210 bed there is only 1.5 mm to spare, so no room for a brim or skirt. |
| `A2_lid.stl` | 1 | PETG | Flat, **outside face down** | 210 × 207 × 8 | The light baffle is inside, so there are no supports. |
| `M1_M2_both_modules_plus_pushers_ONE_PLATE.stl` | 1 | **ASA** | As placed | 161 × 69 × 45 | Both LED modules, 2 push plates and 2 printed test pushers. Or use the two single files in `plates/`. |
| `M3_laser_cord_guide.stl` | 1 | PETG | Base down | 80 × 45 × 40 | Laser port: adapter clamp and fiber cradles. |
| `A6_fiber_coil_tray.stl` | 1 | PETG | Flat | 197 × 106 × 12 | A plate ring now runs under the hub and the rim, so the coil has a floor. |
| `P_face_test_coupon.stl` | 1 | ASA | As placed | 81 × 6 × 26 | Print first (see §0). |

**Settings:**
- Black filament, 0.2 mm layers, 4 walls, 30 % gyroid infill, **no supports**.
- Bridge cooling on. The longest bridge is 40 mm (partition windows). The side vents are now 2 × 24 mm each, split by a centre rib.
- Why ASA for the modules: PETG starts to soften at about 74 °C, and the 425 board can reach 75–80 °C. ASA holds its shape to about 93 °C.
- Print the big parts (A1, A2) in PETG, because ASA warps on large parts without an enclosure.

**The printed pushers in the plate file are for testing only.** Use them for a fit check, or a first light test at ≤ 20 mA. For normal running use the aluminium heatsink with the printed push plate behind it.

## 2. Hardware

| Item | Qty | Where |
|---|---|---|
| M3 heat-set inserts (Ø4.0 hole, 5.7 mm long) | 10 | 6 lid bosses in the box · 2 on top of the laser module · 1 in the back tab of each LED module |
| M3 × 8 socket-head screws | 13 | Front pair under M1 and M2 (4) · lid (6) · fiber tray (3) |
| **M3 × 6** socket-head screws | 5 | Rear-centre hole under M1 and M2 (2) · all 3 under the laser module. These holes have only a 3 mm base plate, so an M3 × 8 would poke 2.2 mm into the module. |
| M3 × 10 grub screws | 2 | Back tab of each LED module, pushing on the push plate |
| M3 × 12 grub screws | 2 | Laser module: clamp the SMA → FC adapter |
| M2 self-tapping screws | 4 + 4 | Gold pieces. UVB M2 × 4, 425 M2 × 6, if the flange is 1.75 mm (see §0). |
| Aluminium heatsinks | 2 | 20 × 20 × ≤ 6 (UVB), 25 × 25 × 10 (425) |
| Thermal tape | 2 pieces | LED board → flat face of the heatsink |
| SMA905-F → FC-F hybrid adapter | 1 | Laser port |
| VHB tape | 4 pads | Laser driver plate |
| Silicone wire 22–24 AWG, red + black | ~1 m each | LED wires; outside diameter ≤ 1.6 mm so 2 fit the side slot |
| Two different keyed connectors | 1 pair each | One type for UVB and another for 425, so the UVB LED can never be plugged into the 0.665 A lead |
| Zip ties | 4 | Strain relief inside each back exit |
| Black foam or felt tape | ~0.5 m | Light seal round each module nose (inside the box) |
| SMA dust caps | 3 | Every port that has no probe on it |
| Laser warning label | 1 | Lid, next to port 3 |

**Tools:**
- 2.5 mm hex key (M3 socket heads) and 1.5 mm hex key (M3 grubs).
- Small screwdriver for the M2 screws.
- Soldering iron with an insert tip.
- 5 mm drill bit, turned by hand to ream a tight neck hole.
- Thermocouple or a multimeter with a K-type probe.

## 3. Assembly order

The tray covers the driver and the RS-485 adapter, so **all the wiring under it is done before the tray goes on**.

1. **Inserts.** Press the 10 heat-set inserts.
2. **Laser driver.** Stick the red base plate on its 4 pads (VHB), ZIF/laser end on the left. Seat the laser in the ZIF strips.
3. **RS-485 adapter and its wiring.** Lay the adapter on its 2 rails. Wire the driver's 5 V terminal and the adapter's terminal block now. Take the USB cable out the back notch and the 5 V cable out its own exit, with a zip tie inside each exit.
4. **Modules into the box.**
   - Lower each module in about 6 mm behind the front wall, then slide it forward until its nose sits in its window.
   - Lay the box on its **front face**, so the modules fall forward into their windows.
   - Fix them from below: M1 and M2 with M3 × 8 in the front pair and M3 × 6 in the rear-centre hole; the laser module with 3 × M3 × 6.
5. **Gold pieces.** From the outside, screw each gold piece onto the face of its module. The neck goes into the Ø5.0 hole, which centres the flange; if it is tight, ream it by hand with the 5 mm drill.
6. **LEDs.**
   - Solder the wires to each LED board.
   - Stick the board to the **flat face** of its aluminium heatsink with thermal tape, fins vertical. Put the push plate behind the fins, dimple toward the grub.
   - **Back the grub out** until its tip is inside the tab.
   - Lower the stack in from the top, held about 1 mm toward the back so the 425 dome clears the front wall. There is 3.0 mm (UVB) / 5 mm (425) of room in front of the board for the solder.
   - Lay the wires into the 9 mm slot on either side of the module.
7. **Contact.** Turn the grub (1.5 mm hex, from behind the module) until the LED **just touches** the gold neck, **then stop**. Don't press on the 425 lens or the UVB window.
8. **Laser port.**
   - Screw the pigtail's FC/APC onto the adapter.
   - Push the adapter into the laser module bore until **≥ 6 mm** of SMA thread sticks out in front.
   - Tighten the M3 × 12 grubs. If both land on the adapter body, tighten both, so it can't turn when the probe is screwed on.
9. **Fiber + tray in one step.**
   - Lay the pigtail in the 2 cradles and through partition window 3.
   - With the tray still in your hand, pass the fiber up through its 12 × 30 slot and coil it (R ≈ 45 mm, never under 20 mm).
   - Lower the tray onto its 3 posts and fix it with 3 × M3 × 8 (2.5 mm hex, from above).
10. **LED cables** out through their 20 × 18 back exits, with a zip tie inside each one.
11. **Light seal.** Run black foam or felt tape round each module nose inside the box. It closes the 1 mm gap around each window. Put dust caps on the unused ports.
12. **Lid.** 6 × M3 × 8. Stick the laser label next to port 3.

## 4. Power and safety (bench supply, constant-current mode)

| Port | Current | Note |
|---|---|---|
| UVB LED | **start at ≤ 0.10 A** | Put a thermocouple on the board edge. Go to 0.145 A only if it stays **< 55 °C** after about 10 min. Never above 0.15 A. |
| 425 nm LED | 0.665 A | Only with the aluminium heatsink. If the board edge goes above 80 °C, lower the current. |
| 1392 nm laser | 50 mA (< 100 mA), TEC 25 °C | Set in the PC software; it has its own 5 V adapter. |

- **Plug and unplug an LED only with the supply output OFF.** A constant-current supply that is hot-plugged gives a spike.
- **Set the current before you connect.** 0.665 A would destroy the UVB LED. The different keyed connectors are a second safeguard.
- **Laser:** 1392 nm is invisible and lies inside the 400–1400 nm band that can damage the retina. Keep the laser off unless the probe is on port 3. Keep port 3 capped when it is empty.
- **UVB:** don't look into port 1, and cap it when it is empty.

**Optional drivers, if you ever stop using the bench supply:**
- The Mean Well LDD-700H gives 700 mA ± 4 %, the 425 LED's maximum, not 0.665 A.
- An LM317 board needs an 8.6 Ω resistor for 0.145 A; with 24 Ω it gives only 52 mA.

## 5. Files in this package

- **Print files:** STLs in `stl/` and `plates/`, plus the STEP of the whole assembly.
- **Reports:** `FIT_REPORT.md`, `ASSEMBLY_CHECK.md`, `REVIEW_CHECK.md`, `INDEPENDENT_REVIEW.md` (the review that found the Rev 1.27 issues) and `REVIEW_PROMPT.md` (to run it again).
- **Images:**
  - `v128_modules_section.png`: both LED modules cut through the middle.
  - `solo_*.png`, `modules_from_above.png`: the modules alone.
  - `face_test_coupon.png`: the test coupon.
