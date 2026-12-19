# Staerz Lab — 3-Source Selector Box → Avantes SMA905 Probe

> **Current design: v2 (SO₂ / NO₂ / H₂O)** → see [`v2/`](v2/) · live page: https://alejandrojaviergarcia2025.github.io/Staerz_Lab_Source_Selector_Box/v2/
>
> Everything below is the older v1 (Rev 0.2).

**Live documentation:** https://alejandrojaviergarcia2025.github.io/Staerz_Lab_Source_Selector_Box/


Sources: (1) 420–425 nm LED on a 20 mm star · (2) UltraFire 502UV flashlight (395–405 nm) · (3) Ø12 laser module.
A carriage holding an SMA905 bulkhead slides on a dovetail rail and clicks (magnets) in front of one source at a time.
The laser lens seat is intentionally **empty** (Ø12.8 mm seat ready for later).

## Files
| File | Content |
|---|---|
| `Source_Selector_Box_Drawings_Rev0.2.pdf` | 9-sheet A3 drawing set (GA + BOM + revision table, every part with sections, alignment & wiring) |
| `index.html` | Interactive documentation site (GitHub Pages): 3D model (explode, stations, lid), part-by-part 3D + separate views, BOM, wiring, build guide, design review. Needs internet only to load the 3D library |
| `stl/*.stl` | One printable part per file, in mm |
| `source_selector_box_assembly.step` | Full assembly for Fusion 360 |
| `source_selector_box.py` | Parametric CadQuery model: edit the numbers at the top and re-run |
| `drawings.py`, `hlr.py`, `export_web.py` | Regenerate the PDF and the web data after changing parameters |

## Print order
1. **P_tolerance_coupon** (~10 min). Check the SMA bulkhead D-hole, the 6×2 magnet, the M3 heat-set insert, the DC jack and the Ø12 laser fit. If a fit is tight, increase `C` or that diameter in the `.py` file and regenerate.
2. J_rail, A3_carriage, F_switch_plunger
3. E1, E2, E3 (cartridges)
4. A1_base, A2_lid (large parts last)

## Suggested settings (black PETG or ASA)
- 0.2 mm layers, 4 perimeters, 25 % gyroid infill. Bed ≥ 180 mm.
- A1 upright · A2 plate down · A3 on its back face (round D-hole) · J on its narrow face · cartridges base down.
- Total filament ≈ 350–450 g.

## Assembly
1. Melt 4 M3 inserts into the base corner bosses.
2. Magnets: 3 in the rail, 1 in the carriage (polarity must ATTRACT).
3. Slide the carriage onto the rail, then screw the rail to the floor from below (4× M3×8).
4. Mount the SMA bulkhead in the carriage D-hole with its nut.
5. Drop each cartridge into its pocket; 2× M3×8 self-tapping from below.
6. DC jack in the rear wall (station 1), plunger through station 2, laser cable through the station 3 notch.
7. Black foam tape around the front slot (light seal). Close the lid with 4× M3×10.

## Parameters to update after measuring (calipers)
`FL_HEAD_D, FL_HEAD_L, FL_BODY_D` (flashlight) · `LED_STAR_T` and dome height · `LASER_D` · `HS, HS_L` (purchased heatsink) ·
`DRV_W, DRV_L` (driver) · `PANEL_Y` (bulkhead position so the ferrule face lands at Y = 31 mm) · `SMA_D, SMA_FLAT` (real D-hole).

## Revision history
| Rev | Change |
|---|---|
| 0.1 | Initial release |
| 0.2 | Crush ribs on cartridges (datum seating, removes ±0.3 mm pocket play); LED vent slots + light-baffle hood on the lid; engraved station labels; title block with Designed / Checked / Approved (PI) fields |

## License
© 2026 Colorado School of Mines — Staerz Lab. **All rights reserved.** Publicly viewable for collaboration and review only. See [LICENSE](LICENSE).
