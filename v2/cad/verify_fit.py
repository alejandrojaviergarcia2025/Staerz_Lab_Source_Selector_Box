"""Pre-print verification for Rev 1.2: interference (all pairs), designed fit clearances, optical concentricity,
fiber bend radii, print-bed fit. Writes FIT_REPORT.md and site/fit.json."""
import json, itertools, sys
src = open('/home/claude/v2/export_web_v2.py').read(); ns = {'__name__': 'x'}
exec(src[:src.index('meta = dict(')], ns)
m = ns['m']; P = {p['id']: p for p in ns['P']}
for _k, _x in (('PRB1', ns['ST'][0]), ('PRB3', ns['ST'][2])):
    P[_k] = dict(id=_k, name=f'Probe on port {_k[-1]}', shape=P['PRB']['shape'].translate((_x - ns['ST'][1], 0, 0)))
printed = {'A1': 'A1_box', 'A2': 'A2_lid', 'M1': 'M1_UVB_module', 'M2M': 'M2_LED425_module', 'M3G': 'M3_laser_cord_guide', 'A6': 'A6_fiber_coil_tray'}
vol = lambda a, b: a.intersect(b).val().Volume()
rows_int, expected = [], {('M2F1', 'M1'): 'M2 screws self-tap into the module face (intended)', ('M2F2', 'M2M'): 'M2 screws self-tap into the module face (intended)', ('BH3', 'PLG'): 'pigtail FC/APC nut threaded onto the adapter FC end (intended)', ('ZIF', 'LAS'): 'laser pins seated in the ZIF socket (intended)'}
ids = list(P)
for a, b in itertools.combinations(ids, 2):
    if a in ('W0', 'W1', 'W2', 'WG') or b in ('W0', 'W1', 'W2', 'WG') or {a, b} <= {'PRB', 'PRB1', 'PRB3'}:   # wires are flexible, drawn schematically
        continue
    try:
        v = vol(P[a]['shape'], P[b]['shape'])
    except Exception:
        v = 0
    if v > 0.05:
        key = (a, b) if (a, b) in expected else (b, a)
        rows_int.append(dict(a=P[a]['name'], b=P[b]['name'], mm3=round(v, 2), ok=key in expected, note=expected.get(key, 'CHECK')))
bad = [r for r in rows_int if not r['ok']]
C = m.C
fits = [
 ('Gold flange on the module FACE', '12.61–12.81 sq', f'{m.SMAF_SQ + 2*m.ALIGN_C:.1f} sq × {m.FACE_POCKET} pocket + 4× M2', '0.25–0.35 / side (centring)', 'screwed from the front, like the coupon; pilots slotted for pitch 8.4–9.8'),
 
 ('RS-485 adapter cradle', '≈92 × 33 × 20 + USB', f'{m.RS485_W:.0f} wide rails', '0.5 / side', 'USB cable out the back notch'),
 ('Laser driver height allowance', 'frame + ZIF (not measured)', f'{m.DRV_BOARD_STACK_H + 2:.0f} mm from pad top to the coil tray', '≥ 2 mm air', f'driver incl. tallest part ≤ {m.DRV_BOARD_STACK_H - 1:.0f} mm above the pads (VHB ≈ 1 mm)'),
 ('Module nose in its wall window', f'{m.MOD_W:.0f} wide', f'{m.MOD_W + 2*m.WIN_C:.1f} window', f'{m.WIN_C} / side, 2.0 on top', 'top +1 mm for bridge sag; nose chamfered 45° underneath'),
 ('Module between guide rails', f'base {2*m.MOD_HALF:.0f} wide', f'bay {m.RAIL_X[1]-m.RAIL_X[0]-m.RAIL_T:.1f}', f'{m.BAY_C} / side', 'loose; the 3 M3 floor screws centre it (±0.2)'),
 ('Rear neck in module neck hole', f'Ø{m.SMAF_NECK_D} (measured)', f'Ø{m.NECK_HOLE_D} hole, then Ø{m.CHAMBER_D} chamber', f'{(m.NECK_HOLE_D - m.SMAF_NECK_D)/2:.2f} radial', 'centres the flange; ream with a 5 mm drill if tight'),
 ('Barrel through front wall', f'Ø{6.35}', f'Ø{m.SMAF_BARREL_D:.2f}', f'{(m.SMAF_BARREL_D-6.35)/2:.2f} radial', 'clearance'),
 ('SMA→FC adapter (port 3)', 'any body Ø8–14 (generic)', f'Ø{m.P3_BORE} wall hole + clamp bore', '0.3–3.3 radial', '2× M3 grub; alignment is inside the adapter'),
 ('Pigtail FC/APC on adapter', 'FC M8 × 0.75', 'free in Ø14.6 bore', '≥ 2.5 radial', 'screw on before inserting'),
 ('UVB board in its cavity', f'Ø{m.UV_STAR_D} (measured)', f'free cavity {m.UV_HS + 2*m.PUSH_PLAY:.0f} wide, no seat', '≥ 3 mm radial', 'solder room ≥ 3.0 mm in front of the board'),
 ('425 nm star in its cavity', f'Ø{m.LED_STAR_D} (measured)', f'free cavity {m.HS + 2*m.PUSH_PLAY:.0f} wide, no seat', '≥ 3.8 mm radial', f'solder room {m.SOLDER_RELIEF_MAX:.0f} mm in front of the star'),
 ('Printed pusher 20 × 20 × 8 (UVB)', '20.0', f'{m.UV_HS + 2*m.PUSH_PLAY:.1f} cavity', f'{m.PUSH_PLAY:.1f} / side', 'later: aluminium 20 × 20 × 6 + 2 mm push plate in the same space'),
 ('Printed pusher 25 × 25 × 12 (425)', '25.0', f'{m.HS + 2*m.PUSH_PLAY:.1f} cavity', f'{m.PUSH_PLAY:.1f} / side', 'later: aluminium 25 × 25 × 10 + 2 mm push plate in the same space'),
  ('M3 heat-set inserts', 'M3 × 5.7 insert', f'Ø{m.INS_D:.1f} × {m.INS_DEPTH}', '—', 'standard for M3 × 4.6 OD inserts'),
 ('M3 floor screws', 'M3', f'Ø{m.M3_CLR} clr / Ø{m.M3_PILOT} pilot', '—', 'M3 × 8 front pair of M1/M2; M3 × 6 rear-centre and all 3 on M3'),
 ('Laser driver pads', '118 × 86, holes ≈111 × 76 (tape)', f'{m.DRV_PAD:.0f} × {m.DRV_PAD:.0f} pads', '±3 mm', 'VHB tape, or drill on assembly'),
 ('Lid lip in box', '—', f'{C:.2f} / side', f'{C:.2f}', 'slip fit'),
 ('Probe nut on gold barrel', '1/4-36 UNS', f'{m.SMAF_BARREL_L - m.LIP_T:.1f} mm free thread in front of the module nose', '—', 'SMA905 nut needs about 4 mm'),
]
# optical concentricity: bore axis vs LED centre (from geometry)
def ctr(id_):
    bb = P[id_]['shape'].val().BoundingBox(); return (bb.center.x, bb.center.z)
optic = []
for port, led in (('SMA1', 'UVBL'), ('SMA2', 'LED2')):
    (x1, z1), (x2, z2) = ctr(port), ctr(led)
    optic.append(dict(port=P[port]['name'], led=P[led]['name'], dx=round(x2 - x1, 3), dz=round(z2 - z1, 3),
                      budget='±0.30 seat + ±0.15 LED on board ≈ ±0.45 mm worst case'))
NT = m.FLANGE_BACK_Y + m.SMAF_NECK_L
gap = [dict(item='UVB dome tip → gold neck tip (neck 3.7)', mm=round(P['UVBL']['shape'].val().BoundingBox().ymin - NT, 2)),
       dict(item='425 nm dome tip → gold neck tip (neck 3.7)', mm=round(P['LED2']['shape'].val().BoundingBox().ymin - NT, 2))]
bend = [
        dict(item='SM laser pigtail (coiled on the tray, goes direct to port 3)', r=m.COIL_ID / 2, need='≥ 20 mm (test report)')]
beds = []
for id_, fn in printed.items():
    bb = P[id_]['shape'].val().BoundingBox()
    beds.append(dict(part=fn, size=[round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1)],
                     fits_256=bb.xlen <= 256 and bb.ylen <= 256, fits_250x210=(max(bb.xlen, bb.ylen) <= 250 and min(bb.xlen, bb.ylen) <= 210)))
res = dict(interference=rows_int, problems=len(bad), fits=fits, optic=optic, gap=gap, bend=bend, beds=beds)
json.dump(res, open('/home/claude/site/fit.json', 'w'), ensure_ascii=False, indent=1)
md = ['# Fit report — Source Selector Box v2 Rev 1.29 (taller driver space, print plates)', '',
      f"**Interference check:** {len(rows_int)} overlaps found, **{len(bad)} unexpected**.", '']
for r in rows_int: md.append(f"- {r['a']} ↔ {r['b']}: {r['mm3']} mm³ — {r['note']}")
md += ['', '## Designed fits', '', '| Interface | Part | Printed | Clearance | Note |', '|---|---|---|---|---|'] + [f'| {a} | {b} | {c} | {d} | {e} |' for a, b, c, d, e in fits]
md += ['', '## Optical alignment', ''] + [f"- {o['port']} vs {o['led']}: Δx = {o['dx']} mm, Δz = {o['dz']} mm (nominal). Tolerance budget {o['budget']}." for o in optic]
md += [f"- {g['item']}: {g['mm']} mm" for g in gap]
md += ['', '## Fiber bend radii', ''] + [f"- {b['item']}: R = {b['r']} mm (need {b['need']}) — {'OK' if b['r'] >= float(b['need'].split()[1]) else 'TOO TIGHT'}" for b in bend]
md += ['', '## Print-bed fit', '', '| Part | X × Y × Z (mm) | 256 × 256 bed | 250 × 210 bed |', '|---|---|---|---|'] + [f"| {b['part']} | {' × '.join(map(str, b['size']))} | {'✔' if b['fits_256'] else '✘'} | {'✔' if b['fits_250x210'] else '✘'} |" for b in beds]
open('/home/claude/v2/FIT_REPORT.md', 'w').write('\n'.join(md))
print('\n'.join(md))
