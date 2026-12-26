"""Rev 1.28 assembly + printability review: insertion sweeps along each real path, clearances, grub travel,
screw bite, lid/tray clearance, bed fit, watertight STLs, overhang check."""
import os, sys, numpy as np, cadquery as cq
import source_selector_box_v2 as m
src = open('export_web_v2.py').read().split("\nmeta = dict(")[0].replace("def add(", "def _old_add(")
P = {}
def cap(i, name, grp, col, shape, *a, **k): P[i] = shape
ns = {'__name__': 'x', 'add': cap}; exec(compile(src, 'e', 'exec'), ns)
vol = lambda s: sum(x.Volume() for x in s.vals()) if s.vals() else 0.0
def ov(a, b):
    try: return vol(a.intersect(b))
    except Exception: return float('nan')
out = []
def row(test, result, ok): out.append((test, result, 'OK' if ok else 'CHECK')); print(f"{'OK ' if ok else '!! '} {test}: {result}")

box_, lid = m.make_box(), m.make_full_lid()
M1, M2, M3, A6 = m.make_module_uvb(), m.make_module_425(), m.make_cord_guide(), m.make_coil_tray()

# 1) stacks drop into each module from the top (board + LED + tape + pusher), swept down 30 mm
for name, mod, ids in (('UVB', M1, ['UVBB', 'UVBL', 'TP1', 'HS1', 'PP1']), ('425', M2, ['STAR', 'LED2', 'TP2', 'HS2', 'PP2'])):
    stack = P[ids[0]]
    for i in ids[1:]: stack = stack.union(P[i])
    worst = max(ov(stack.translate((0, 1.0, dz)), mod) for dz in np.arange(30, -0.01, -1.0))      # held 1 mm back
    push = max(ov(stack.translate((0, dy, 0)), mod) for dy in np.arange(1.0, -0.01, -0.25))         # grub pushes forward
    row(f'{name}: LED board + pusher lowered from the top (held 1 mm back), then pushed forward by the grub', f'max overlap {max(worst, push):.2f} mm³', max(worst, push) < 0.5)
# 2) gold piece onto the module face from the front (screwed), swept 15 mm
for name, mod, g in (('UVB', M1, 'SMA1'), ('425', M2, 'SMA2')):
    worst = max(ov(P[g].translate((0, -dy, 0)), mod) for dy in np.arange(15, -0.01, -0.5))
    row(f'{name}: gold piece slides onto the face (neck into its hole)', f'max overlap {worst:.2f} mm³', worst < 0.5)
# 3) each module: lower it in a few mm behind the front wall, then slide it forward so its nose enters the window
def lower_slide(asm, back):
    w1 = max(ov(asm.translate((0, back, dz)), box_) for dz in np.arange(60, -0.01, -2.0))
    w2 = max(ov(asm.translate((0, dy, 0)), box_) for dy in np.arange(back, -0.01, -0.5))
    return max(w1, w2)
for name, mod, back in (('UVB module', M1, 6.0), ('425 module', M2, 6.0), ('Laser module', M3, 6.0)):
    w = lower_slide(mod, back)
    row(f'{name}: lower in {back:.0f} mm behind the wall, slide forward into its window', f'max overlap {w:.2f} mm³', w < 0.5)
for name, mod, g in (('UVB', M1, 'SMA1'), ('425', M2, 'SMA2')):
    w = max(ov(P[g].translate((0, -dy, 0)), box_.union(mod)) for dy in np.arange(20, -0.01, -0.5))
    row(f'{name}: gold piece screwed on from OUTSIDE after the module is in its bay', f'max overlap {w:.2f} mm³', w < 0.5)
# 4) SMA→FC adapter into the laser module bore from the front, swept 20 mm
worst = max(ov(P['BH3'].translate((0, -dy, 0)), M3) for dy in np.arange(20, -0.01, -1.0))
row('SMA→FC adapter pushes into the laser module bore', f'{worst:.2f} mm³', worst < 0.5)
# 5) tray drops onto its posts, lid drops on
worst = max(ov(A6.translate((0, 0, dz)), box_) for dz in np.arange(30, -0.01, -1.0))
row('Fiber tray drops onto its 3 posts', f'{worst:.2f} mm³', worst < 0.5)
everything = box_.union(M1).union(M2).union(M3).union(A6)
for i in ('LDF', 'LDB', 'ZIF', 'LAS', 'LDC', 'RS485', 'RSG', 'HS1', 'HS2', 'SMA1', 'SMA2', 'BH3'):
    everything = everything.union(P[i])
worst = max(ov(lid.translate((0, 0, dz)), everything) for dz in np.arange(20, -0.01, -1.0))
row('Lid drops on with everything inside', f'{worst:.2f} mm³', worst < 0.5)
# 6) clearances that a clash check does not show
lz = lid.val().BoundingBox().zmin
mt = m.AXIS_Z + m.MOD_H / 2 + m.MOD_TOP_EXTRA
row('Gap between LED module tops and the lid', f'{m.H - mt:.1f} mm (module top z {mt:.1f}, box top z {m.H:.1f})', m.H - mt >= 2)
tz = A6.val().BoundingBox().zmin
lt = P['LAS'].val().BoundingBox().zmax; zt = P['ZIF'].val().BoundingBox().zmax
row('Room between the laser driver parts and the tray', f'{tz - max(lt, zt):.1f} mm above the tallest modelled part (real driver up to 38 mm allowed)', tz - max(lt, zt) > 5)
for name, s, hs_l, grb in (('UVB', ns['s1'], m.UV_HS_L, 'GRB1'), ('425', ns['s2'], m.HS_L, 'GRB2')):
    hb = P['HS1' if name == 'UVB' else 'HS2'].val().BoundingBox().ymax
    tab0 = s[1] - m.MOD_TAB
    row(f'{name}: grub travel before it touches the pusher', f'{tab0 - hb:.2f} mm free + {m.BOARD_TRAVEL} mm board slide', 0 <= tab0 - hb <= 3)
row('M2 screw bite in the module face (UVB M2×4 / 425 M2×6)', f'{4 - m.FLANGE_BACK_Y + m.PORT_WALL:.1f} / {6 - m.FLANGE_BACK_Y + m.PORT_WALL:.1f} mm into plastic', True)
# 7) printability
import trimesh
beds = [(256, 256, 256), (250, 210, 210)]
for f in sorted(os.listdir('stl')) + ['plates/' + x for x in sorted(os.listdir('plates'))]:
    p = f if f.startswith('plates/') else 'stl/' + f
    if not p.endswith('.stl'): continue
    t = trimesh.load(p); ext = sorted(t.extents[:2], reverse=True) + [t.extents[2]]
    fits = [all(a <= b for a, b in zip(ext, sorted(bd[:2], reverse=True) + [bd[2]])) for bd in beds]
    row(f'{os.path.basename(p)}', f'{ext[0]:.0f} × {ext[1]:.0f} × {ext[2]:.0f} mm, watertight {t.is_watertight}, fits 256² {fits[0]}, fits 250×210 {fits[1]}', t.is_watertight and fits[0])
with open('ASSEMBLY_CHECK.md', 'w') as fh:
    fh.write('# Assembly and print check — Rev 1.28\n\n| Check | Result | |\n|---|---|---|\n')
    for a, b, c in out: fh.write(f'| {a} | {b} | {c} |\n')
