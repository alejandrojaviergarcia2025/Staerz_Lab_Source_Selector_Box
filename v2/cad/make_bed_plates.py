"""Rev 1.29: the whole print job on the fewest plates (256 x 256 bed; plate 3 also fits 250 x 210).

PLATE_1_box.stl                      A1 box, upright, open top up
PLATE_2_lid.stl                      A2 lid, flipped: outside face on the bed
PLATE_3_tray_modules_pushers.stl     A6 tray + M1 and M2 (each with its finned pusher) + M3 laser module

Run after source_selector_box_v2.py and make_print_plates.py.
"""
import os
import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
STL, PL = os.path.join(HERE, "stl"), os.path.join(HERE, "plates")
OUT = os.path.join(HERE, "bed_plates")
BED, MARGIN, GAP = 256.0, 5.0, 6.0


def load(path):
    return trimesh.load(path, force="mesh")


def to_bed(mesh, x0, y0, flip=False):
    """Optionally flip (180 deg about X), then drop the part on z = 0 with its corner at (x0, y0)."""
    m = mesh.copy()
    if flip:
        m.apply_transform(trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0]))
    lo = m.bounds[0]
    m.apply_translation([x0 - lo[0], y0 - lo[1], -lo[2]])
    return m


def save(name, parts):
    os.makedirs(OUT, exist_ok=True)
    allm = trimesh.util.concatenate([p for _, p in parts])
    allm.export(os.path.join(OUT, name))
    return allm


plates = {}
plates["PLATE_1_box.stl"] = [("A1 box", to_bed(load(f"{STL}/A1_box.stl"), (BED - 210) / 2, (BED - 207) / 2))]
plates["PLATE_2_lid.stl"] = [("A2 lid (outside face down)", to_bed(load(f"{STL}/A2_lid.stl"), (BED - 210) / 2, (BED - 207) / 2, flip=True))]

tray = load(f"{STL}/A6_fiber_coil_tray.stl")
m1 = load(f"{PL}/M1_UVB_module_plus_pusher.stl")
m2 = load(f"{PL}/M2_LED425_module_plus_pusher.stl")
m3 = load(f"{STL}/M3_laser_cord_guide.stl")
x, y = MARGIN, MARGIN
p3 = [("A6 fiber coil tray", to_bed(tray, x, y))]
y2 = y + (tray.bounds[1][1] - tray.bounds[0][1]) + GAP
xx = x
for name, mesh in (("M1 UVB module + pusher", m1), ("M2 425 nm module + pusher", m2), ("M3 laser module", m3)):
    p3.append((name, to_bed(mesh, xx, y2)))
    xx += (mesh.bounds[1][0] - mesh.bounds[0][0]) + GAP
# centre the whole group on the bed (then it is also centred on a 250 x 210 bed)
_lo = np.min([q.bounds[0] for _, q in p3], axis=0); _hi = np.max([q.bounds[1] for _, q in p3], axis=0)
_sh = [(BED - (_hi[0] - _lo[0])) / 2 - _lo[0], (BED - (_hi[1] - _lo[1])) / 2 - _lo[1], 0]
for _, q in p3:
    q.apply_translation(_sh)
plates["PLATE_3_tray_modules_pushers.stl"] = p3

report = []
for name, parts in plates.items():
    allm = save(name, parts)
    lo, hi = allm.bounds
    # bodies must not touch each other
    boxes = [p.bounds for _, p in parts]
    gaps = [min(max(b2[0][0] - b1[1][0], b1[0][0] - b2[1][0]), 1e9) if False else
            max(b2[0][0] - b1[1][0], b1[0][0] - b2[1][0], b2[0][1] - b1[1][1], b1[0][1] - b2[1][1])
            for i, b1 in enumerate(boxes) for b2 in boxes[i + 1:]]
    fit256 = lo[0] >= 0 and lo[1] >= 0 and hi[0] <= BED and hi[1] <= BED
    w, d = hi[0] - lo[0], hi[1] - lo[1]
    fit250 = (w <= 250 and d <= 210) or (w <= 210 and d <= 250)
    report.append((name, [n for n, _ in parts], w, d, hi[2], fit256, fit250, min(gaps) if gaps else None,
                   all(p.is_watertight for _, p in parts)))

if __name__ == "__main__":
    for r in report:
        name, names, w, d, h, f256, f250, g, wt = r
        print(f"{name}: {len(names)} parts {names}; footprint {w:.0f} x {d:.0f}, tallest {h:.0f} mm; "
              f"fits 256x256 {f256}; fits 250x210 {f250}; smallest gap {g if g is None else round(g, 1)} mm; watertight {wt}")
