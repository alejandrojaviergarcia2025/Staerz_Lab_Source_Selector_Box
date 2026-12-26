# Source Selector Box v2 — SCOPE CO₂ (Rev 1.28)

**Live page:** https://alejandrojaviergarcia2025.github.io/Staerz_Lab_Source_Selector_Box/v2/

One 3D-printed box with three light sources. Screw the Avantes SMA905 probe onto the port of the gas you want to measure:

| Port | Source | Gas | Current |
|---|---|---|---|
| 1 | UVB LED 290–300 nm | SO₂ | ≤ 0.10 A until the board stays < 55 °C, then 0.145 A (bench supply, CC), aluminium heatsink |
| 2 | 425 nm LED | NO₂ | 0.665 A from the bench supply (CC), aluminium heatsink (required) |
| 3 | 1392 nm butterfly laser (SMA → FC adapter) | H₂O | 50 mA, set in the PC software |

## Files
| Folder | What's inside |
|---|---|
| `index.html`, `meshes.json`, `*.png` | The interactive 3D page |
| `stl/` | One printable part per file (mm) |
| `plates/` | M1 and M2 with their push plates (and test-only printed pushers), and both on one plate |
| `cad/` | CadQuery model, STEP, checks, print guide, independent review (`INDEPENDENT_REVIEW.md`, `REVIEW_PROMPT.md`), images |

## Print
Reprint everything for Rev 1.28 (see `cad/PRINT_GUIDE.md`). **Do §0 of the guide first:** screw the probe onto each bare gold piece, print `stl/P_face_test_coupon.stl`, and measure the SMA → FC adapter and the laser driver height.

- Box A1, lid A2, laser module M3 and tray A6: PETG, on a bed of 256 mm or more.
- LED modules M1 and M2: ASA.
- All parts: 0.2 mm layers, 4 walls, 30 % gyroid, no supports.

© 2026 Colorado School of Mines — Staerz Lab. All rights reserved.
