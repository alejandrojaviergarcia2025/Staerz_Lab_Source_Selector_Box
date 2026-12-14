import json, base64, numpy as np, cadquery as cq
import source_selector_box as m, hlr

def mesh(wp, tol=0.25):
    v, f = wp.val().tessellate(tol, 0.3)
    V = np.array([(p.x, p.y, p.z) for p in v], np.float32)
    F = np.array(f, np.uint32).ravel()
    return {'v': base64.b64encode(V.tobytes()).decode(), 'i': base64.b64encode(F.tobytes()).decode()}

def svg_view(wp, view, section_x=None, pad=14):
    if section_x is not None:
        bb = wp.val().BoundingBox()
        keep = cq.Workplane('XY').box(section_x - bb.xmin + 1, bb.ylen + 20, bb.zlen + 20, centered=False).translate((bb.xmin - 1, bb.ymin - 10, bb.zmin - 10))
        half = wp.intersect(keep); vis, hid = hlr.project(half, 'right'); hatch = []
        for fc in half.faces().vals():
            if fc.geomType() != 'PLANE': continue
            c = fc.Center(); n = fc.normalAt()
            if abs(c.x - section_x) < 1e-3 and n.x > 0.99:
                for w in [fc.outerWire()] + fc.innerWires():
                    hatch.append([[w.positionAt(t).y, w.positionAt(t).z] for t in np.linspace(0, 1, 120)])
        hid = []
    else:
        vis, hid = hlr.project(wp, view); hatch = []
    P = np.array([q for l in vis for q in l])
    x0, y0 = P.min(0); x1, y1 = P.max(0)
    W, H = x1 - x0, y1 - y0
    def path(lines):
        out = []
        for l in lines:
            a = np.array(l); a[:, 0] -= x0; a[:, 1] = y1 - a[:, 1]
            if len(a) > 2:  # light decimation
                keep = [0] + [k for k in range(1, len(a) - 1) if np.linalg.norm(a[k] - a[out_last(a, k)]) > 0.15] + [len(a) - 1] if False else list(range(len(a)))
            out.append('M' + 'L'.join(f'{p[0]:.2f},{p[1]:.2f}' for p in a))
        return ''.join(out)
    hp = ''
    if hatch:
        hp = ''.join('M' + 'L'.join(f'{p[0]-x0:.2f},{y1-p[1]:.2f}' for p in h) + 'Z' for h in hatch)
    return {'w': round(float(W), 2), 'h': round(float(H), 2), 'vis': path(vis), 'hid': path(hid), 'hatch': hp,
            'x0': round(float(x0), 2), 'y1': round(float(y1), 2)}

def out_last(a, k): return k - 1

parts = [
 ('A1', 'Base (enclosure)', m.make_base, None),
 ('A2', 'Lid', m.make_lid, None),
 ('A3', 'Carriage', m.make_carriage, m.ST[1]),
 ('J', 'Dovetail rail', m.make_rail, None),
 ('E1', 'LED cartridge', m.make_cart_led, m.ST[0]),
 ('E2', 'Flashlight cartridge', m.make_cart_flash, m.ST[1]),
 ('E3', 'Laser cartridge', m.make_cart_laser, m.ST[2]),
 ('F', 'Switch plunger', m.make_rod, None),
 ('P', 'Tolerance coupon', m.make_coupon, None),
]
data = {'parts': [], 'refs': []}
for pid, name, fn, sec in parts:
    wp = fn(); bb = wp.val().BoundingBox()
    views = {}
    for v in ['top', 'front', 'right', 'iso']:
        views[v] = svg_view(wp, v)
    if sec is not None:
        views['section'] = svg_view(wp, 'right', section_x=sec)
    d = {'id': pid, 'name': name, 'mesh': mesh(wp), 'views': views,
         'size': [round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1)],
         'center': [round(bb.center.x, 2), round(bb.center.y, 2), round(bb.center.z, 2)],
         'vol': round(wp.val().Volume() / 1000, 1)}
    data['parts'].append(d); print(pid, 'ok')
# reference (purchased) parts for context
Z = m.AXIS_Z
refs = [
 ('LED star + heatsink', 'led', m.cyl_y(35, Z, 20, 35.2, 36.8).union(m.box(22.5, 47.5, 37.2, 57.2, 17.5, 42.5)).union(m.cyl_y(35, Z, 5, 33, 35.2))),
 ('LED driver', 'drv', m.box(24.5, 45.5, 85.5, 117.5, 9.5, 21.5)),
 ('UltraFire 502UV', 'fl', m.cyl_y(85, Z, 34, 33.5, 68.5).union(m.cyl_y(85, Z, 30, 68.5, 166.5))),
 ('Laser module', 'las', m.cyl_y(135, Z, 12, 45, 90)),
 ('SMA905 bulkhead', 'sma', m.cyl_y(85, Z, 6.3, 1, 31).union(m.cyl_y(85, Z, 9, -14, 1))),
 ('Probe cable', 'fib', m.cyl_y(85, Z, 3.5, -80, -14)),
]
for name, kind, wp in refs:
    data['refs'].append({'name': name, 'kind': kind, 'mesh': mesh(wp, 0.4)})
s = json.dumps(data, separators=(',', ':'))
open('web_data.json', 'w').write(s); print(len(s) / 1e6, 'MB')
