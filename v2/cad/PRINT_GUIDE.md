# Source Selector Box v2 (SCOPE CO₂) — Print & Assembly Guide, Rev 1.27

Checked before release: every part against every other part (0 unexpected clashes, see `FIT_REPORT.md`) and every assembly step simulated along its real path (27/27 OK, see `ASSEMBLY_CHECK.md`), plus a deep review of every screw hole, the probe access, wall thickness and bridges (all OK, see `REVIEW_CHECK.md`). All files are closed solids and fit a 256 × 256 or 250 × 210 bed.

## 1. What to print

| File | Qty | Orientation | Approx. size (mm) | Notes |
|---|---|---|---|---|
| `A1_box.stl` | 1 | Upright, open top up | 210 × 207 × 69 | Longest print (~9–10 h). Bridges up to 50 mm (vent slots) print fine without supports. |
| `A2_lid.stl` | 1 | Flat, **outside face down** | 210 × 207 × 8 | The outside is flat now (light baffle is inside), so no supports. |
| `M1_M2_both_modules_plus_pushers_ONE_PLATE.stl` | 1 | As placed | 161 × 67 × 45 | UVB module + 425 nm module + both finned pusher blocks. (Or the two single-module files in `plates/`.) |
| `M3_laser_cord_guide.stl` | 1 | Base down | 80 × 45 × 40 | Laser port: adapter clamp + fiber cradles. |
| `A6_fiber_coil_tray.stl` | 1 | Flat | 197 × 106 × 12 | |
| `P_tolerance_coupon.stl` | optional | Flat | 90 × 44 × 5 | Only if the printer's tolerance is unknown. |

**Settings:** black PETG or ASA · 0.2 mm layers · 4 walls · 30 % gyroid infill · **no supports** · brim on A1 if the bed is cold-prone.

## 2. Hardware

| Item | Qty | Where |
|---|---|---|
| M3 heat-set inserts (Ø4.0 hole, 5.7 mm long) | 10 | 6 lid bosses in the box · 2 on top of the laser module · 1 in the back tab of each LED module |
| M3 × 8 socket-head screws | 18 | 9 floor screws (3 per module, from below, heads sink in the 3.2 mm counterbores) · 6 lid · 3 fiber tray |
| **M3 × 10** grub screws | 2 | Back tab of each LED module (push the LED forward). An M3 × 8 is 0.7 mm too short. |
| M3 × 12 grub screws | 2 | Laser module (clamp the SMA→FC adapter; tighten the one that lands on the silver body) |
| M2 × 4 self-tapping screws | 4 | Gold piece on the UVB module |
| M2 × 6 self-tapping screws | 4 | Gold piece on the 425 nm module |
| Thermal tape (≥ 20 mm) | 2 pieces | LED board → pusher block / heatsink |
| SMA905-F → FC-F hybrid adapter | 1 | Laser port |
| Aluminium heatsink 25 × 25 × 10 mm (recommended) | 1 | 425 nm LED at 0.665 A — replaces the printed pusher there |
| VHB tape | 4 pads | Laser driver plate on its 4 flat pads |

## 3. Assembly order

1. **Inserts.** Press the 10 heat-set inserts with a soldering iron (lid bosses, laser module top, LED module back tabs).
2. **Modules into the box.** For each module: lower it in ~6 mm behind the front wall, then slide it forward until its nose sits flush in its window (1 mm of room per side). Fix it with 3 × M3 × 8 from under the floor — the screws centre it.
3. **Gold pieces.** From the outside, screw each gold SMA receptacle onto the face of its module (UVB: M2 × 4, 425 nm: M2 × 6). The neck goes into the Ø5.6 hole.
4. **LEDs.** Solder the red/black wires to each LED board. Stick the board to its pusher block (flat side to the board, fins facing back and standing vertical) or to the aluminium heatsink. Lower the stack into the module from the top, **held about 1 mm toward the back** (so the 425 nm dome clears the front wall); the grub then pushes it forward. Inside each module there is one even space (1 mm per side around the pusher, open to the top). The pusher rests on its floor, which puts the LED at the height of the gold neck; centre it side to side by eye (the 425 nm dome finds the neck hole by itself). There is 5 mm (425 nm) / 3.8 mm (UVB) of room in front of the board for the solder. Lay the wires into the 9 mm slot on either side of the module; they come straight out the side.
5. **Contact.** Turn the back grub (M3 × 10, 1.5 mm hex key, reached from behind the module) until the LED touches the gold neck, then about ¼ turn more. UVB: light finger pressure only — the quartz window presses on brass.
6. **Laser driver.** Stick the red base plate on its 4 pads (VHB), ZIF/laser end on the left. Seat the laser in the ZIF sockets.
7. **Laser port.** Screw the laser fiber's FC/APC onto the adapter, push the adapter into the laser module bore until 4–5 mm of SMA thread sticks out, tighten the grub (M3 × 12) that lands on the silver body.
8. **Fiber.** Lay the white pigtail in the 2 cradles, through the partition window, under the tray, up through the tray slot, and coil it (radius ≈ 45 mm; never under 20 mm).
9. **Tray.** Drop the tray onto its 3 posts, 3 × M3 × 8.
10. **RS-485 adapter.** Lay it on its 2 rails, USB cable out through the back notch.
11. **Cables out the back.** UVB and 425 nm LED cables through their 20 × 18 exits; laser 5 V cable through its own exit.
12. **Lid.** 6 × M3 × 8.

## 4. Power (bench supply, constant-current mode)

| Port | Current | Note |
|---|---|---|
| UVB LED | 0.145 A | At its limit — check it doesn't get hot. |
| 425 nm LED | 0.665 A | Use the aluminium heatsink. |
| 1392 nm laser | 50 mA (< 100 mA) | Set in the PC software; own 5 V adapter. |

**Always lower the current before switching LEDs** — 0.665 A would destroy the UVB LED.

## 5. Before assembly (not before printing)
- Look through each gold piece at a lamp: a clean round hole ≥ 3.2 mm.
- Laser driver height (bottom of the red plate to the top of the ZIFs): up to 38 mm fits under the tray.
