# Source Selector Box v2 — SCOPE CO₂ (Rev 1.28b)

**Live page:** https://alejandrojaviergarcia2025.github.io/Staerz_Lab_Source_Selector_Box/v2/

One 3D-printed box with three light sources. Screw the Avantes SMA905 probe onto the port of the gas you want to measure:

| Port | Source | Gas | Current |
|---|---|---|---|
| 1 | UVB LED 290–300 nm | SO₂ | 0.145 A from the bench supply (CC) in short bursts (printed pusher); ≤ 0.05 A if left on |
| 2 | 425 nm LED | NO₂ | 0.665 A from the bench supply (CC) in short bursts (printed pusher); ≤ 0.25 A if left on; aluminium heatsink later |
| 3 | 1392 nm butterfly laser (SMA → FC adapter) | H₂O | 50 mA, set in the PC software |

## Files
| Folder | What's inside |
|---|---|
| `index.html`, `meshes.json`, `*.png` | The interactive 3D page |
| `stl/` | One printable part per file (mm) |
| `plates/` | M1 and M2 with their printed finned pushers, and both on one plate |
| `cad/` | CadQuery model, STEP, checks, print guide, independent review (`INDEPENDENT_REVIEW.md`, `REVIEW_PROMPT.md`), images |

## Print
Print everything in `stl/` and `plates/` for Rev 1.28b (see `cad/PRINT_GUIDE.md`). The checks in §0 of the guide can be done while it prints.

- Box A1, lid A2, laser module M3 and tray A6: PETG, on a bed of 256 mm or more.
- LED modules M1 and M2 with their pushers: ASA (or PETG).
- All parts: 0.2 mm layers, 4 walls, 30 % gyroid, no supports.

© 2026 Colorado School of Mines — Staerz Lab. All rights reserved.
