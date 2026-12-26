"""One STL per LED module with everything it needs, laid out on the bed: module (base down) + printed pusher
block (Rev 1.28b: the pusher in use until aluminium heatsinks are bought; then heatsink + push_plate())."""
import os, cadquery as cq
import source_selector_box_v2 as m

def pusher(hs, hs_l, base_t=2.0, fin_t=1.6, gap=2.0, core=5.0, board_d=None):
    """Finned printed pusher (Rev 1.23). Pushes board -> LED -> gold neck; it barely cools (see the guide's current limits). Thin base against the LED board, vertical fins, a 5 mm centre fin for the grub (Rev 1.28:
    was 4, the dimple walls were 0.7 mm), flat base face."""
    b = cq.Workplane('XY').box(hs, hs, hs_l, centered=(True, True, False))       # lies flat: base down, fins up
    x = core / 2 + gap / 2
    while x + gap / 2 <= hs / 2 - fin_t * 0.6:                                     # cut channels, keep fins
        for sgn in (-1, 1):
            b = b.cut(cq.Workplane('XY').box(gap, hs + 2, hs_l, centered=(True, True, False))
                      .translate((sgn * x, 0, base_t)))
        x += gap + fin_t
    b = b.faces('>Z').workplane().hole(2.6, 1.2)                                  # dimple for the grub tip (centre fin)
    # (Rev 1.28: no board recess: it printed as a 19.6 mm bridge 0.5 mm above the bed; this pusher is test-only)
    return b

def push_plate(hs, t=None):
    """Rev 1.28: flat printed plate that sits between the aluminium heatsink's fins and the grub, so the grub always
    pushes on solid plastic (never into a fin gap) and spreads the load over all the fins."""
    t = t or m.PUSH_PLATE_T
    return cq.Workplane('XY').box(hs, hs, t, centered=(True, True, False)).faces('>Z').workplane().hole(2.6, 1.0)

def plate(module, hs, hs_l, gap=8.0, board_d=None):
    """Rev 1.28b: module + its printed finned pusher (hs_l + PUSH_PLATE_T long, so it fills the same space as a
    future aluminium heatsink + push plate). No push plate on the plate: print it only when the aluminium arrives."""
    bb = module.val().BoundingBox()
    mod = module.translate((-bb.xmin, -bb.ymin, -bb.zmin))
    w = bb.xmax - bb.xmin
    p = pusher(hs, hs_l + m.PUSH_PLATE_T).translate((w + gap + hs / 2, hs / 2 + 4, 0))
    return cq.Workplane('XY').add(mod.vals()).add(p.vals())       # separate bodies, one file

if __name__ == "__main__":
    os.makedirs('plates', exist_ok=True)
    for name, mk, hs, hsl, bd in (('M1_UVB_module_plus_pusher', m.make_module_uvb, m.UV_HS, m.UV_HS_L, m.UV_STAR_D),
                              ('M2_LED425_module_plus_pusher', m.make_module_425, m.HS, m.HS_L, m.LED_STAR_D)):
        pl = plate(mk(), hs, hsl, board_d=bd)
        comp = cq.Compound.makeCompound(pl.vals())
        cq.exporters.export(cq.Workplane('XY').add(comp), f'plates/{name}.stl', tolerance=0.05, angularTolerance=0.1)
        bb = comp.BoundingBox()
        print(name, f'{bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, bodies:', len(pl.vals()), 'valid:', all(v.isValid() for v in pl.vals()))
