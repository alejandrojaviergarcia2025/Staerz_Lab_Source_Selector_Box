# Print & assembly guide — Source Selector Box v2, Rev 1.2 (screw-in ports)
SCOPE CO₂ · Staerz Lab · Colorado School of Mines. All rights reserved. Dimensions are PRELIMINARY: print the coupon first.

## 1. Print order
| # | File | Qty | Orientation | Notes |
|---|---|---|---|---|
| 1 | `P_tolerance_coupon.stl` | 1 | flat | **Print first** (~15 min). Test-fit the gold flange, the SMA905 bulkhead (D-hole), the 16 mm and 20 mm LED boards. |
| 2 | `M1_UVB_module.stl` | 1 | base down | |
| 3 | `M2_LED425_module.stl` | 1 | base down | |
| 4 | `M3_laser_cord_guide.stl` | 1 | base down | |
| 5 | `A6_fiber_coil_tray.stl` | 1 | flat | |
| 6 | `A1_box.stl` | 1 | upright, open top up | ~8 h. The port pockets bridge 13.3 mm — no supports needed. |
| 7 | `A2_lid.stl` | 1 | plate down | Light-baffle hood prints on top. |
`source_selector_box_v2.step` = full assembly for CAD.

## 2. Slicer settings
| Setting | Value | Why |
|---|---|---|
| Material | **ASA** (best) or **PETG**, **black** | Light-tight; ASA resists UV; LED heatsink zone can reach ~50–60 °C (PLA softens) |
| Layer height | 0.20 mm (0.12 mm for the coupon and modules if possible) | Hole accuracy |
| Walls / perimeters | 4 | Heat-set inserts and self-tapping screws need solid walls |
| Infill | 30 % gyroid | |
| Supports | none | All overhangs designed ≤ 45° or bridged |
| Hole compensation | off (clearances are already in the model, C = 0.30 mm) | If the coupon is tight: set `C = 0.35` in `source_selector_box_v2.py` and re-run |

## 3. Hardware
| Item | Qty | Where |
|---|---|---|
| Gold square-flange SMA905 receptacle | 2 (in hand) | ports 1, 2 — thread OUT |
| SMA905 bulkhead adapter, female–female, D-flat | 1 (buy) | port 3 |
| M2 × 5 self-tapping (pan/socket) | 8 | receptacles to front wall (from inside) |
| M3 × 10 self-tapping (from under the floor) | 7 | modules M1, M2 (3 each), M3 (1) |
| M3 heat-set insert (Ø4.0 hole, 5.7 mm) | 8 | 6 lid corners, 2 grub screws |
| M3 × 8 socket | 6 | lid |
| M3 × 6 grub (set) screw | 2 | M1, M2 rear tab |
| M3 × 6 self-tapping | 7 | laser driver standoffs (4), coil-tray posts (3) |
| Heatsink 20 × 20 × 10 / 25 × 25 × 20 + thermal tape | 1 / 1 | UVB / 425 nm |
| 4 mm binding posts red + black, 5×20 fuse holder + 1 A fuse, ON-OFF-ON toggle (6.4 mm), 2 × 5 mm LEDs + 1 kΩ, 5.5×2.1 panel jack | 1 set | back panel |
| LM317 + 24 Ω ¼ W + perfboard; Mean Well LDD-700H | 1 / 1 | drivers |
| FC/APC mating sleeve; hybrid FC/APC → SMA905 MM patch cord (low-OH, 0.5 m) | 1 / 1 | laser path |
| Dust caps for SMA905 | 3 | open ports |

## 4. Before powering
- KIPRIM DC310S: **CV 12.00 V, OCP 1.000 A**, then ON. Selector: 1 = UVB, 0 = off, 2 = 425 nm.
- Laser: own 5 V adapter; software current **≈ 50 mA (< 100 mA)**, TEC 25 °C. Laser eyewear for 1392 nm (≥ 10 mW).
- Switch the source OFF before unscrewing the probe. UV eyewear when working on port 1.

See `FIT_REPORT.md` for the interference / clearance verification.


## Rev 1.2 changes (measured parts, 2026-12-15)
- Gold receptacles: flange 12.6-12.8 mm (measured), total length 14.36 mm, rear neck Ø4.58 mm. **No M2 screws:** the flange drops into a 1.5 mm pocket and the LED module face clamps it.
- LED modules **slide ±1.5 mm** (slotted floor holes). Assembly: put the 3 M3 screws in loosely from below, push the module forward until it presses the flange, then tighten.
- Ø11 × 1 mm counterbore outside each gold port: about 4.5 mm of free thread for the probe nut.
- Laser driver (red frame about 118 × 86 mm) sits on 4 flat 16 × 16 pads. Use VHB tape, or mark through the frame holes, drill 2.5 mm and self-tap M3.
- USB-RS485 adapter and 5 V adapter stay outside. Only the 4 RS-485 wires go through the back-panel notch.
- The coupon is optional now (90 × 44 × 5); use it only if your printer's tolerance is unknown.

## Check before assembly (not before printing)
- Light through each gold receptacle: a clean round hole of at least 3.2 mm. If it is smaller, the ferrule won't enter; buy fiber SMA905 receptacles with a 12.7 mm flange (no reprint needed).

## Rev 1.4: port 3 uses an SMA905 → FC hybrid adapter (as in the lab write-up)
- No bulkhead, no hybrid patch cord, no FC/APC sleeve. The laser pigtail's FC/APC screws onto the adapter's FC end, and the probe screws onto its SMA end.
- Front wall: Ø14.6 through-hole. **M3 (clamp + pigtail guide)** has an Ø14.6 bore and **2× M3 heat-set inserts from the top**, plus 2× M3 × 12 grub screws. Any adapter body Ø8–14 fits.
- Assembly: screw the pigtail onto the adapter first, push it through from inside until 4–5 mm of SMA thread sticks out, push M3 against the wall, then tighten the 3 floor screws and the 2 grubs.
- Coil the extra pigtail on tray A6 (R ≈ 45 mm; the pigtail needs ≥ 20 mm).
- Light leak: if needed, wrap black tape around the adapter body at the wall.

## Print list for Kazi
| Part | Qty | Orientation | Notes |
|---|---|---|---|
| A1_box | 1 | Upright, open top up | About 8 h, 4 walls, no supports |
| A2_lid | 1 | Top plate down | |
| M1_UVB_module | 1 | Base down | |
| M2_LED425_module | 1 | Base down | |
| M3_laser_cord_guide (port-3 clamp) | 1 | Base down | 2 inserts from the top |
| A6_fiber_coil_tray | 1 | Flat | |
| P_tolerance_coupon | optional | Flat | |

Material: black PETG or ASA. Layer 0.2 mm, 4 walls, 30 % gyroid infill.

## Hardware
- M3 heat-set inserts (Ø4.0 hole, 5.7 long): 6 lid bosses in A1 + 2 on M3 + 1 per LED module (2) = 10.
- M3 × 8 screws: 9 floor screws (3 per module/clamp) + 6 lid screws = 15.
- M3 × 12 grub screws: 4 (2 on M3, 1 per LED module).
- VHB tape or M3 screws for the laser driver pads.
- SMA905-female to FC-female hybrid adapter (if the lab doesn't have one).

## Rev 1.4 (2026-12-16): LED positions set from measured stacks
- Gold neck resting on the LED, board bottom to flange front: UVB 8.5 mm, 425 nm 12.66 mm. From this, neck ≈ 3.7 mm and thread ≈ 8.7 mm, which gives about 6 mm of free thread for the probe nut.
- M1: UVB window 0.5 mm behind the neck tip. M2: 425 lens 0.3 mm behind the neck tip. The gap absorbs the ±0.5 mm flange-thickness tolerance, so the neck never presses the quartz window hard.
- Only M1 and M2 changed versus Rev 1.2b. If A1, A2, A6 or M3 were already printed from 1.2b, they are still valid.

## Rev 1.4 (2026-12-16): solder and wire relief on M1 and M2
- In the first print, the star's solder blobs and wires hit the full ledge in front of the board, so it had to be cut by hand.
- Now the board front rests only on a narrow ring around the LED body (inner Ø: UVB 6, 425 nm 9; outer Ø: UVB 8.4, 425 nm 11.4).
- In front of the board there is a 3 mm deep pocket out to the board edge for solder blobs and wire bends. It is open to the top, and side slots lead down to the floor wire channel.
- Only M1 and M2 changed.

## Rev 1.4 (2026-12-16): drop-in modules (Alejandro's idea)
- The square flange pocket (same as on the coupon) is now in the **front of each LED module**, not in the box wall. Each module holds its own gold receptacle + LED + heatsink, so it can be tested on the bench with the probe before going into the box.
- Box front wall: only an Ø8 hole + Ø14 × 2.5 outside counterbore per LED port (≈6 mm of free thread for the probe nut). Port 3 keeps its Ø14.6 hole.
- 2 guide rails (2.5 mm, at X 60 and 110) make 3 bays. Each module base (46 wide) drops in with 0.75 mm/side clearance.
- Assembly: put the flange into the module pocket, drop the module into its bay, put 3 M3 screws in loosely from below, push the module forward until the flange presses the wall, then tighten.
- UVB stack re-read as 8.59 mm, 425 nm stack 12.66 mm. The LEDs sit 0.5 / 0.3 mm behind the neck tip.
- Reprint needed: A1 box, M1, M2, M3. A2 lid and A6 tray are unchanged.

## Rev 1.4 (2026-12-16): each module in its own window (no wall in front)
- The box front wall has a window per module (36.6 × 38.6 mm for M1 and M2, 22.6 wide for M3). Each module's nose comes through it, flush with the outside face, and its base plate stops on the inside of the wall.
- Gold piece: drops in **from the top** into a 13.4 × 2.6 mm slot in the nose, behind a 1.5 mm lip with a U-slot for the thread. The probe nut pulls the flange onto the lip, so the **flange thickness doesn't matter** (any flange up to 2.4 mm). About 7 mm of free thread for the nut.
- LEDs: board set from the measured stacks (UVB 8.59, 425 nm 12.66) with a 0.2 mm gap to the neck tip. If the flange floats back, the LED itself is the back stop (light touch, as in the lab).
- Labels are engraved along the top edge of the front face.
- Reprint: A1, M1, M2, M3. A2 and A6 are unchanged.
- Board seats from caliper measurements: 425 nm star Ø19.25 → seat Ø19.85; UVB board Ø15.60 → seat Ø16.2 (0.3 mm per side, so the LED stays centred on the gold bore).
- **Grace clearances (2026-12-16):** 0.5 mm per side on every drop-in fit in the modules (board seats Ø16.6 / Ø19.75+1, heatsink pockets, flange slot 13.8 × 3.0, U-slot Ø7.4, wall windows), so nothing goes in tight.

## Rev 1.5 (2026-12-16): centred LEDs + room for the wires
- **Centring:** only the two fits that set LED-to-gold-bore alignment are 0.25 mm per side: the flange slot (13.3) and the board seat (UVB Ø16.1, 425 nm Ø19.75). Both pieces rest on the bottom, so they drop by the same amount. Vertical offset ≤ 0.1 mm, lateral worst case ±0.65 mm against a Ø3.2 bore. Everything else (windows, rails, heatsink pocket, slot depth) keeps 0.5 mm per side.
- **Wires:** solder pocket (3 mm) → 7 mm side drops → 12 × 5 mm channel in the floor of the module, under the heatsink → out the back. The wires never press on the LED.
- **Cable clip / zip tie:** a wire comb (2 posts, 3.4 mm gap) right behind each module: press the red/black pair into it (a zip tie around the posts is optional), so a pull on the wires doesn't move the LED. The driver sits right behind on the base rails, so the wires stay short.
- Reprint M1 and M2. A1 and M3 from Rev 1.4 are unchanged.

## Rev 1.6 (2026-12-16): gold neck in DIRECT contact with the LED (both M1 and M2)
- There is no fixed ledge in front of the LED board any more. The board slides in a centring bore (±0.8 mm, 0.25 mm per side radially).
- Force chain: **M3 grub screw (rear tab) → heatsink → thermal tape → board → LED → gold neck → flange → 1.5 mm lip**. Everything sits in hard contact, whatever the small tolerances of the flange, the neck or the print.
- Assembly order:
  1. Drop the gold piece into the top slot.
  2. Drop in the board + heatsink stack (taped together).
  3. Screw the M3 grub (M3 × 8) in the rear insert until it touches the heatsink, then about 1/4 turn more.
- **UVB:** the quartz window presses on the brass neck. Stop at light finger pressure (the grub should just stop turning easily). Don't crank it.
- About 1.3 mm of grub travel is left behind the heatsink (up to 2.1 mm if the stack sits further forward).

## One-file print plates (2026-12-16)
- `plates/M1_UVB_module_plus_pusher.stl`: M1 + printed pusher block 20 × 20 × 10 mm.
- `plates/M2_LED425_module_plus_pusher.stl`: M2 + printed pusher block 25 × 25 × 20 mm.
- Each file is already laid out on the bed: open it, slice, print. Both bodies sit flat and need no supports.
- The pusher replaces the aluminium heatsink as the part that pushes **board → LED → gold neck** when the rear M3 grub is tightened. It has a small dimple for the grub tip. Stick the LED board to the pusher with thermal tape or a dot of glue.
- ⚠️ Plastic does not cool like aluminium. With printed pushers, run the UVB at ≤ 100 mA and the 425 nm at ≤ 350 mA. Print in ASA if you can (it handles heat better than PETG). For more current, swap in the aluminium heatsink later: same size, same pocket.

## Rev 1.7 (2026-12-17): the gold piece really drops in from the top
- Bug in 1.4–1.6: the gold piece's rear neck (Ø4.58 × ~3.7) had no path down, because the block above the LED bore was solid. The insertion test showed M1 and M2 BLOCKED.
- Fix: a 5.6 mm wide slot from the top down to the axis, running from the flange slot back to the board bore (`NECK_DROP_W`). Insertion test: 0 overlap in M1 and M2, for any flange from 1.5 to 2.4 mm.
- **Already printed M1/M2 (Rev 1.6)?** You can fix them by hand. Cut a 5.6 mm wide slot straight down from the top to the centre of the hole, just behind the flange slot, about 4 mm long toward the LED. A 5–6 mm drill or a hobby knife works. Otherwise reprint from `plates/`.

## Rev 1.8 (2026-12-18)
- **Gold piece screwed onto the module FACE (like the coupon):** 13.3 mm square pocket, 1.0 mm deep, on the outside of M1/M2 + Ø5.6 hole for the neck + 4 M2 self-tap pilots. The pilots are slotted along the diagonals, so any flange hole pitch from 8.4 to 9.8 mm works. Screws: **M2 × 4 on M1 (UVB, the LED sits close)**, **M2 × 6 on M2 (425 nm)**. The rear grub still pushes the LED into direct contact with the gold neck, and the screws hold the flange.
- **Box 210 × 207 × 63** (was 170 × 207 × 55). The USB–RS485 adapter now lives **inside**, on two rails on the right of the laser driver, with the USB cable out through a notch in the back wall. Still fits a 256 × 256 or 250 × 210 bed.
- **Coil tray:** raised 8 mm (driver height allowance 32 mm, was 24), because the tray sat tilted on the laser driver. Ring walls are 3 mm now (were 2 mm and warped).
- Reprint everything: A1, A2, M1, M2, M3, A6 (the box size changed).

## Rev 1.9 (2026-12-18)
- **Open partition:** the wall between the LED bay and the laser bay now has 3 big windows (40 mm wide, centred on ports 1/2/3) instead of 3 small holes. Wires, the laser pigtail and air pass freely under the coil tray.
- **Laser visible:** the coil-tray plate is open inside the coil hub (Ø78 hole), and the rear window is bigger, so the tray no longer covers the laser.
- **Taller again:** box 210 × 207 × **69**. The tray sits 38 mm above the driver pads, about 25 mm above the top of the laser.
- Reprint: A1, A2 and A6. M1, M2 and M3 from Rev 1.8 are unchanged.

## Rev 1.10 (2026-12-18): fiber pass-through in the coil tray
- A rounded slot 12 × 30 mm (x 129–141, y 100–130), right where Alejandro marked it. The laser pigtail comes from port 3 under the tray and rises through it to the coil gap. The slot is long so the SM fiber climbs gently (bend radius ≥ 20 mm).
- Only A6 (coil tray) changed versus Rev 1.9.

## Rev 1.11 (2026-12-18)
- The FC/APC sleeve clip on the coil tray is removed (left over from the patch-cord design). The laser pigtail coils on the tray and goes down through the same 12 × 30 slot to the SMA-FC adapter at port 3.
- Only A6 changed.
