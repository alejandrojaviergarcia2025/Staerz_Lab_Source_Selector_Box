# Independent pre-print review — Source Selector Box v2 (Rev 1.27)

You are an independent mechanical/optical design reviewer. You did NOT design this. Your job is to find every reason this
assembly would fail to print, fail to assemble, or fail to work — before 5 printed parts go to the printer. Assume nothing
is right until you have checked it yourself. Do not modify the design files; report findings only.

## What the device is
A 3D-printed box (PETG/ASA, FDM, 0.2 mm layers) with three light ports in the front wall. An Avantes SMA905 fiber probe
is screwed onto one port at a time:
- Port 1 (x = 55): UVB LED 290–300 nm, 1 W, 3535 package on a Ø15.6 mm aluminium board, run at 0.145 A from a bench supply (CC).
- Port 2 (x = 105): 425 nm LED (LEDGUHON JH-3V14G45-T2B-M425, 3 W) on a Ø19.25 mm hex star, run at 0.665 A.
- Port 3 (x = 155): 1392 nm 14-pin butterfly laser (LD-DRV-2601 driver board, red base plate ~118 × 86 mm) whose FC/APC
  pigtail goes into an SMA905-F → FC-F hybrid adapter clamped in a printed module.
Each LED sits in a printed module. A gold square-flange SMA905 jack (pin removed, measured: flange 12.61–12.81 mm,
total length 14.36 mm, rear neck Ø4.58 mm) is screwed onto the module's front face with 4 × M2 self-tapping screws.
The LED is pressed directly onto the gold neck by a finned printed pusher block (or aluminium heatsink) and an M3 grub
screw from the back. Rear bay: laser driver on 4 flat pads, USB–RS485 adapter on rails, a fiber coil tray above.

## Files (all in /home/claude/v2)
- Model: `source_selector_box_v2.py` (CadQuery, all parameters at the top). Visual parts: `export_web_v2.py`.
- Print files: `stl/A1_box.stl`, `stl/A2_lid.stl`, `stl/M3_laser_cord_guide.stl`, `stl/A6_fiber_coil_tray.stl`,
  `plates/M1_M2_both_modules_plus_pushers_ONE_PLATE.stl` (+ single-module plates). STEP: `source_selector_box_v2.step`.
- Guide for the printer/assembler: `PRINT_GUIDE.md`.
- Previous automated checks: `verify_fit.py` → `FIT_REPORT.md`, `assembly_check.py` → `ASSEMBLY_CHECK.md`,
  `review_check.py` → `REVIEW_CHECK.md`. Re-run them (`cd /home/claude/v2 && python3 <script>`), but do not trust them:
  look for what they do NOT test.
- Python: run scripts from /home/claude/v2 with PYTHONPATH=. ; cadquery, trimesh, numpy are installed.

## What to check (be exhaustive; quote numbers)
1. **Purchased parts vs. datasheets.** For every bought part the model assumes a size for, find the real datasheet or
   catalog dimension with web search (manufacturer pages first) and compare with the model's value:
   M3 heat-set insert (hole Ø and length the model uses: INS_D 4.0, depth 6.7), M3 socket head (head Ø/height vs.
   counterbore CB_D 6.5 / CB_DEPTH 3.2), M3 and M2 self-tap pilot sizes for PETG (M3_PILOT 2.8, M2_PILOT 1.6),
   M3 grub screw lengths chosen (M3 × 10 in the LED modules, M3 × 12 in the laser module), SMA905 plug coupling nut size
   (hex across flats / corners) vs. the space around the gold flange's M2 screw heads, standard 14-pin butterfly package,
   Mean Well LDD-700H and LM317 TO-220 (optional driver bays), the LED datasheets (3535 package height, 425 nm star and
   dome size), a typical SMA905-F to FC-F hybrid adapter body (e.g. Thorlabs), USB-RS485 adapter, and a 25 × 25 × 10 mm
   aluminium heatsink. Flag every mismatch that matters and say what the fit becomes.
2. **Fit and clearances.** Re-check every mating pair: module ↔ bay (window and rails), gold flange ↔ face pocket,
   neck ↔ hole, LED ↔ neck contact, board/pusher ↔ module cavity, pusher floor height vs. LED centre on the optical axis
   (vertical error), grub reach and travel, floor screws, lid screws ↔ inserts, tray screws ↔ posts, lid ↔ everything
   inside, probe on all three ports. Consider FDM reality: holes print ~0.2–0.3 mm small, horizontal holes droop, first
   layer elephant foot, PETG shrink.
3. **Assembly sequence.** Walk through PRINT_GUIDE.md step by step against the geometry. Can every step physically be done
   in that order, with fingers and a 1.5 mm hex key / screwdriver reaching every screw? Is any part trapped, any screw
   unreachable, any cable unroutable (LED cables out the side slots and the 20 × 18 mm back exits; laser 5 V; USB)?
   Can the fiber be routed with bend radius ≥ 20 mm everywhere?
4. **Optics.** Is each LED centred on its gold bore within a sensible tolerance? Is anything in the UVB path plastic?
   Does stray light leak out (lid vents, side vents, cable exits)?
5. **Thermal and electrical.** 425 nm LED at 0.665 A: is a printed pusher acceptable or must the aluminium heatsink be
   mandatory? Is there airflow? UVB at 0.145 A vs. its unpublished max. Any risk of shorts (wires on metal, screws near pads)?
6. **Printability.** For each STL: watertight, single body, fits a 250 × 210 mm bed, orientation in the guide, overhangs
   and bridges, thinnest walls, small features below 2 × nozzle (0.8 mm), first-layer area, warping risk on the 210 mm box.
7. **Documentation.** Is PRINT_GUIDE.md correct and complete (quantities, screw sizes, orientations, steps)? Anything
   missing that the assembler would need (e.g. thermal tape size, wire gauge, insert tool, test of the gold bore)?
8. **Anything else needed** before printing or assembling that no one has asked about.

## Output
A report in English, in this format:
- **Verdict:** READY TO PRINT / READY WITH MINOR NOTES / NOT READY.
- **Blocking issues** (would cause a reprint or a failure), each with: part, what is wrong, evidence (number, source
  link), and the smallest fix.
- **Should fix** (works, but risky or annoying).
- **Notes / nice to have.**
- **Datasheet table:** part | value used in model | datasheet value | source URL | OK?
- **Checks you ran** (commands and their results).
Be concrete and short. Do not pad. If you could not verify something, say so plainly.
