"""Rev 1.28 deep review: screw-hole alignment (rod tests), probe access, wall thickness and overhangs per STL."""
import os, numpy as np, trimesh
import source_selector_box_v2 as m
src = open('export_web_v2.py').read().split("\nmeta = dict(")[0].replace("def add(", "def _old_add(")
P = {}
def cap(i, name, grp, col, shape, *a, **k): P[i] = shape
ns = {'__name__': 'x', 'add': cap}; exec(compile(src, 'e', 'exec'), ns)
vol = lambda s: sum(x.Volume() for x in s.vals()) if s.vals() else 0.0
ov = lambda a, b: vol(a.intersect(b))
rows = []
def row(group, test, result, ok):
    rows.append((group, test, result, 'OK' if ok else 'CHECK')); print(('OK ' if ok else '!! ') + f'[{group}] {test}: {result}')
box_, lid = m.make_box(), m.make_full_lid()
mods = {'UVB': m.make_module_uvb(), '425': m.make_module_425(), 'Laser': m.make_cord_guide()}
A6 = m.make_coil_tray()
R3 = 2.4      # M3 thread core rod
# --- floor screws: rod through the box floor slot and the module pilot
for (name, mod), xs in zip(mods.items(), m.ST):
    bad = []
    for dx, y in ((-14, 12.0), (14, 12.0), (0, 40.0)):
        rod = m.cyl_z(xs + dx, y, R3, -2, m.TOP_BASE + 0.5)
        a, b = ov(rod, box_), ov(rod, mod)
        if a > 0.01 or b > 0.01: bad.append((dx, y, round(a, 2), round(b, 2)))
    row('Screws', f'{name} module: 3 floor screws line up (box slot ↔ module pilot)', 'all 3 clear' if not bad else str(bad), not bad)
# --- lid screws ↔ inserts
lid_xy = [(m.T + 5, m.T + 5), (m.W - m.T - 5, m.T + 5), (m.T + 5, m.D - m.T - 5), (m.W - m.T - 5, m.D - m.T - 5),
          (m.T + 5, m.Y_A1 - m.T - 5), (m.W - m.T - 5, m.Y_A1 - m.T - 5)]
bad = []
for x, y in lid_xy:
    rod = m.cyl_z(x, y, R3, m.H - 6, m.H + 4)
    a, b = ov(rod, lid), ov(rod, box_)
    if a > 0.01 or b > 0.01: bad.append((x, y, round(a, 2), round(b, 2)))
    if ov(m.cyl_z(x, y, 5.5, m.H - 6.5, m.H - 1), box_) < 30: bad.append((x, y, 'no boss wall around insert'))
row('Screws', 'Lid: 6 screws line up with the 6 inserts (with plastic around each insert)', 'all 6 clear' if not bad else str(bad), not bad)
# --- tray screws ↔ posts
bad = []
for px, py in m.COIL_POSTS():
    rod = m.cyl_z(px, py, R3, m.COIL_TRAY_Z - 7.5, m.COIL_TRAY_Z + 3)
    a, b = ov(rod, A6), ov(rod, box_)
    if a > 0.01 or b > 0.01: bad.append((round(px, 1), round(py, 1), round(a, 2), round(b, 2)))
    if ov(m.cyl_z(px, py, 7.0, m.COIL_TRAY_Z - 6, m.COIL_TRAY_Z - 0.2), box_) < 60: bad.append(('post missing', px, py))
row('Screws', f'Fiber tray: {len(m.COIL_POSTS())} screws line up with the posts', 'all clear' if not bad else str(bad), not bad)
# --- LED grub: rod along the grub axis through the insert hole, then it must meet the pusher
for name, s_, hs in (('UVB', ns['s1'], 'PP1'), ('425', ns['s2'], 'PP2')):
    xs = m.ST[0] if name == 'UVB' else m.ST[1]
    y1 = s_[1]
    rod = m.cyl_y(xs, m.AXIS_Z, R3, y1 - m.MOD_TAB - 0.05, y1 + 1)
    a = ov(rod, mods[name])
    hb = P[hs].val().BoundingBox().ymax                                   # pusher back face
    need = (y1 - hb) + 1.0 + 0.5                                         # to the plate back + dimple depth + 0.5 mm push
    for L in (10,):                                                     # M3 x 10 (an M3 x 8 is 0.7 mm short)
        row('Screws', f'{name}: back grub M3 × {L} reaches into the push-plate dimple and can still push', f'needs ≥ {need:.1f} mm, has {L} mm', L >= need)
# --- laser grubs: rod from the top into the bore, M3x12 reaches the adapter
bad = []; reached = False; bad_reach = None
for yg in m.P3_GRUB_Y:
    rod = m.cyl_z(m.ST[2], yg, R3, m.AXIS_Z + 1, m.P3_TOP + 1)
    a = ov(rod, mods['Laser'])
    tip = m.cyl_z(m.ST[2], yg, R3, m.P3_TOP - 12, m.P3_TOP)
    hit = ov(tip, P['BH3'])
    if a > 0.01: bad.append((yg, 'blocked'))
    if hit > 0.01: reached = True
    else: bad_reach = yg
row('Screws', 'Laser module: both grub holes run free to the bore', 'both clear' if not bad else str(bad), not bad)
row('Screws', 'Laser module: at least one M3 × 12 grub lands on the silver adapter body', f'the grub at y = {[g for g in m.P3_GRUB_Y if g != bad_reach]} reaches it', reached)
# --- M2 flange holes at every pitch the slots allow
for name in ('UVB', '425'):
    xs = m.ST[0] if name == 'UVB' else m.ST[1]
    bad = []
    for pitch in np.linspace(m.PITCH_MIN, m.PITCH_MAX, 8):
        for dx in (-1, 1):
            for dz in (-1, 1):
                rod = m.cyl_y(xs + dx * pitch / 2, m.AXIS_Z + dz * pitch / 2, 1.4, -1, 3.5)
                if ov(rod, mods[name]) > 0.01: bad.append(round(pitch, 2))
    row('Screws', f'{name}: M2 flange screws find a pilot for any hole pitch {m.PITCH_MIN}–{m.PITCH_MAX} mm', 'all pitches OK' if not bad else f'blocked at {sorted(set(bad))}', not bad)
# --- probe access: nut (Ø12 hex across corners) + fingers (Ø25) in front of each port
asm = box_
for k in mods.values(): asm = asm.union(k)
for i in ('SMA1', 'SMA2', 'BH3', 'M2F1', 'M2F2'): asm = asm.union(P[i])
for name, xs in zip(('UVB', '425', 'Laser'), m.ST):
    port = P['SMA1'] if name == 'UVB' else P['SMA2'] if name == '425' else P['BH3']
    prb = P['PRB'].translate((xs - m.ST[1], 0, 0))                       # the real probe model on this port
    fing = m.cyl_y(xs, m.AXIS_Z, 25.0, -45, -12)
    a = ov(prb, asm.cut(port)); b = ov(fing, asm)
    row('Probe', f'{name} port: room to screw the probe on and grip it with fingers', f'probe vs box/screws {a:.2f} mm³, finger zone {b:.2f} mm³', a < 0.5 and b < 0.5)
    thr = -port.val().BoundingBox().ymin
    row('Probe', f'{name} port: thread sticking out for the probe nut', f'{thr:.1f} mm (SMA nut needs ~4)', thr >= 4)
# --- printability per STL: thinnest walls (ray sampling) and overhangs that need support
def thickness(t, n=4000, seed=1):
    pts, fi = trimesh.sample.sample_surface(t, n, seed=seed)
    nrm = t.face_normals[fi]
    loc, ir, _ = t.ray.intersects_location(pts - nrm * 1e-3, -nrm, multiple_hits=False)
    d = np.full(n, np.inf); d[ir] = np.linalg.norm(loc - pts[ir], axis=1)
    return d[np.isfinite(d)]
orient = {'A2_lid.stl': 'flip'}   # lid prints outside face down
for f in ['stl/A1_box.stl', 'stl/A2_lid.stl', 'stl/M3_laser_cord_guide.stl', 'stl/A6_fiber_coil_tray.stl', 'plates/M1_M2_both_modules_plus_pushers_ONE_PLATE.stl']:
    t = trimesh.load(f)
    if orient.get(os.path.basename(f)) == 'flip': t.apply_transform(trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0]))
    d = thickness(t)
    p1 = np.percentile(d, 1)
    row('Print', f'{os.path.basename(f)}: thinnest walls', f'1st percentile {p1:.2f} mm, min {d.min():.2f} mm', p1 >= 1.0)
    z0 = t.bounds[0][2]
    down = (t.face_normals[:, 2] < -0.70) & (t.triangles_center[:, 2] > z0 + 0.3)
    area = t.area_faces[down].sum()
    # spans: connected down-facing patches -> smallest bbox side = bridge span
    sub = t.submesh([np.where(down)[0]], append=True) if down.any() else None
    worst = 0.0
    if sub is not None:
        for c in sub.split(only_watertight=False):
            ext = sorted(c.extents[:2])
            worst = max(worst, ext[0])
    row('Print', f'{os.path.basename(f)}: down-facing surfaces (bridges)', f'{area:.0f} mm², widest bridge {worst:.1f} mm', worst <= 52)
with open('REVIEW_CHECK.md', 'w') as fh:
    fh.write('# Deep review — Rev 1.28\n\n| Area | Check | Result | |\n|---|---|---|---|\n')
    for r in rows: fh.write('| ' + ' | '.join(r) + ' |\n')
