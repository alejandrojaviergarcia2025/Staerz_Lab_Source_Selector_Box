# Source Selector Box v2 — SCOPE CO₂ (Rev 1.25)

**Live page:** https://alejandrojaviergarcia2025.github.io/Staerz_Lab_Source_Selector_Box/v2/

One 3D-printed box with three light sources. Screw the Avantes SMA905 probe onto the port of the gas you want to measure:

| Port | Source | Gas | Current |
|---|---|---|---|
| 1 | UVB LED 290–300 nm | SO₂ | 0.145 A from the bench supply (CC) |
| 2 | 425 nm LED | NO₂ | 0.665 A from the bench supply (CC), aluminium heatsink |
| 3 | 1392 nm butterfly laser (SMA → FC adapter) | H₂O | 50 mA, set in the PC software |

## Files
| Folder | What's inside |
|---|---|
| `index.html`, `meshes.json`, `*.png` | The interactive 3D page |
| `stl/` | One printable part per file (mm) |
| `plates/` | M1 and M2 with their pusher blocks, and both on one plate |
| `cad/` | CadQuery model, STEP, fit check, print guide |

## Print
Reprint everything for Rev 1.25 (see cad/PRINT_GUIDE.md): box A1, lid A2, modules M1, M2, M3 and tray A6.
Black ASA or PETG, 0.2 mm layers, 4 walls, 30 % gyroid, no supports. Each module has 1 mm of room per side in its bay; the 3 M3 screws underneath centre it.

© 2026 Colorado School of Mines — Staerz Lab. All rights reserved.
