# Source Selector Box v2 (SCOPE CO₂) — Print & Assembly Guide, Rev 1.29

Rev 1.29 = the whole job on **3 print plates**, 10 mm more room for the laser driver (box 79 mm tall), and the **printed finned pushers** in use (no aluminium heatsinks yet). Rev 1.28 fixes everything found by an independent pre-print review (`INDEPENDENT_REVIEW.md`, prompt in `REVIEW_PROMPT.md`). After the fixes:

- **Clashes:** every part against every other part, 0 unexpected (`FIT_REPORT.md`).
- **Assembly:** every step simulated along its real path, 26/26 OK (`ASSEMBLY_CHECK.md`).
- **Screws, probe, walls:** screw holes, probe access and wall thickness all OK, 27/27 (`REVIEW_CHECK.md`).
- **Reviewer's own scripts:** re-run on this model, all pass:
  - M2 bite behind the gold piece: UVB 2.3 mm, 425 4.4 mm.
  - Tray screw heads and the hex key clear the coil rim.
  - No tray wall prints in mid-air.
  - Longest bridge in the box: 40 mm (partition windows).

## 0. Checks (none of them blocks printing; do them while it prints)

| Check | How | Why |
|---|---|---|
| **Gold pieces + probe** | Screw the Avantes probe fully onto each bare gold piece by hand. It must seat with no force. | The SMA905 ferrule (Ø3.17 × 9.9 mm) has to slide almost 10 mm into the gold piece. |
| **Flange thickness and hole pitch** | Measure both with calipers. | The model assumes 1.75 mm and a pitch of 8.4–9.8 mm. M2 screw length = flange + 2.3 mm (UVB) or flange + 4.4 mm (425), rounded down. With 1.75 mm that gives M2 × 4 and M2 × 6. |
| **SMA → FC adapter** | Measure it when you have it. | A round body Ø8–14 mm fits the Ø14.6 bore; a square-flange adapter does not. At least 6 mm of SMA thread must stick out in front. If it doesn't fit, only the small laser module needs a reprint. |
| **Laser driver height** | Bottom of the red plate to its tallest part (ZIFs, capacitors). | There is room for **up to 47 mm** under the tray (was 37). Also check the 4 corner holes have no screw heads under them, where the VHB pads go. |

## 1. What to print: 3 plates

Everything is already laid out in print orientation in `bed_plates/` (picture: `print_plates_top_view.png`). Open each file, slice, print. All 3 fit a 256 × 256 bed and also a 250 × 210 bed (centre the part).

| Plate | File | What's on it | Material | Size (mm) | Notes |
|---|---|---|---|---|---|
| 1 | `PLATE_1_box.stl` | Box, upright, open top up | PETG | 210 × 207 × 79 | The longest print. On a 250 × 210 bed there is only 1.5 mm to spare, so no brim or skirt there. |
| 2 | `PLATE_2_lid.stl` | Lid, already flipped: outside face on the bed | PETG | 210 × 207 × 8 | The light baffle is inside, so no supports. |
| 3 | `PLATE_3_tray_modules_pushers.stl` | Fiber tray + UVB module + 425 nm module + laser module + 2 finned pushers (UVB 20 × 20 × 8, 425 25 × 25 × 12) | ASA if you have it, else PETG | 208 × 192 × 45 | One material for the whole plate. In PETG, use the lower temperature limit in §4. |

If the slicer asks whether to load a plate as one object with several parts, say yes; or use "split to objects" to move parts. Don't print anything else: the single-part files in `reference/` are the same parts.

**Settings:**
- Black filament, 0.2 mm layers, 4 walls, 30 % gyroid infill, **no supports**.
- Bridge cooling on. The longest bridge is 40 mm (partition windows). The side vents are now 2 × 24 mm each, split by a centre rib.
- ASA is better for plate 3 (it holds its shape to about 93 °C; PETG softens at about 74 °C). PETG is fine if you keep to the currents in §4.
- Print plates 1 and 2 in PETG, because ASA warps on large parts without an enclosure.

**The printed pushers push the LED onto the gold neck, but they barely cool it** (plastic conducts heat about 1000 × worse than aluminium). So keep to the currents in §4. The module space is sized so that an aluminium heatsink + a 2 mm push plate fit later in the same place, with no reprint of the modules.

## 2. Hardware

| Item | Qty | Where |
|---|---|---|
| M3 heat-set inserts (Ø4.0 hole, 5.7 mm long) | 10 | 6 lid bosses in the box · 2 on top of the laser module · 1 in the back tab of each LED module |
| M3 × 8 socket-head screws | 13 | Front pair under M1 and M2 (4) · lid (6) · fiber tray (3) |
| **M3 × 6** socket-head screws | 5 | Rear-centre hole under M1 and M2 (2) · all 3 under the laser module. These holes have only a 3 mm base plate, so an M3 × 8 would poke 2.2 mm into the module. |
| M3 × 10 grub screws | 2 | Back tab of each LED module, pushing on the pusher |
| M3 × 12 grub screws | 2 | Laser module: clamp the SMA → FC adapter |
| M2 self-tapping screws | 4 + 4 | Gold pieces. UVB M2 × 4, 425 M2 × 6, if the flange is 1.75 mm (see §0). |
| Thermal tape | 2 pieces | LED board → flat face of the pusher |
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
   - Stick the board to the **flat face** of its printed pusher with thermal tape, fins vertical, dimple toward the grub.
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

With the printed pushers the LEDs can only shed a little heat, so the current depends on how long the LED stays on (estimates; check with a thermocouple, or by touch, the first times):

| Port | LED on for a long time | Measuring (short bursts) | Stop if the board edge is above |
|---|---|---|---|
| UVB LED | ≤ 0.05 A | 0.145 A for ≤ 30 s, then off to cool | 55 °C (too hot to hold a finger on) |
| 425 nm LED | ≤ 0.25 A | 0.665 A for ≤ 30 s, then off to cool | 70 °C in ASA, 60 °C in PETG |
| 1392 nm laser | 50 mA (< 100 mA), TEC 25 °C | same | — (the driver's TEC controls it) |

With the aluminium heatsinks later (20 × 20 × ≤ 6 mm UVB, 25 × 25 × 10 mm 425, e.g. CUI HSB24-252510, plus a printed 2 mm push plate behind each), the 425 can run 0.665 A continuously and the UVB 0.10 A, then 0.145 A if it stays below 55 °C.

- **Plug and unplug an LED only with the supply output OFF.** A constant-current supply that is hot-plugged gives a spike.
- **Set the current before you connect.** 0.665 A would destroy the UVB LED. The different keyed connectors are a second safeguard.
- **Laser:** 1392 nm is invisible and lies inside the 400–1400 nm band that can damage the retina. Keep the laser off unless the probe is on port 3. Keep port 3 capped when it is empty.
- **UVB:** don't look into port 1, and cap it when it is empty.

**Optional drivers, if you ever stop using the bench supply:**
- The Mean Well LDD-700H gives 700 mA ± 4 %, the 425 LED's maximum, not 0.665 A.
- An LM317 board needs an 8.6 Ω resistor for 0.145 A; with 24 Ω it gives only 52 mA.

## 5. Files in this package

- **Print files:** the 3 plates in `bed_plates/`. The same parts one per file are in `stl/` and `plates/` (reference only), plus the STEP of the whole assembly.
- **Reports:** `FIT_REPORT.md`, `ASSEMBLY_CHECK.md`, `REVIEW_CHECK.md`, `INDEPENDENT_REVIEW.md` (the review that found the Rev 1.27 issues) and `REVIEW_PROMPT.md` (to run it again).
- **Images:**
  - `v128_modules_section.png`: both LED modules cut through the middle.
  - `solo_*.png`, `modules_from_above.png`: the modules alone.
