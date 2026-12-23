"""One STL per LED module with everything it needs, laid out on the bed: module (base down) + printed pusher
block (stands in for the aluminium heatsink: it pushes board -> LED -> gold neck when the rear M3 grub is tightened)."""
import os, cadquery as cq
import source_selector_box_v2 as m

def pusher(hs, hs_l, base_t=2.0, fin_t=1.6, gap=2.0, core=4.0):
    """Rev 1.23: finned pusher (Alejandro). Thin base plate against the LED board, vertical fins behind it with
    open channels (warm air rises out of the module's open top), and a thicker centre fin where the grub pushes."""
    b = cq.Workplane('XY').box(hs, hs, hs_l, centered=(True, True, False))       # lies flat: base down, fins up
    x = core / 2 + gap / 2
    while x + gap / 2 <= hs / 2 - fin_t * 0.6:                                     # cut channels, keep fins
        for sgn in (-1, 1):
            b = b.cut(cq.Workplane('XY').box(gap, hs + 2, hs_l, centered=(True, True, False))
                      .translate((sgn * x, 0, base_t)))
        x += gap + fin_t
    b = b.faces('>Z').workplane().hole(2.6, 1.2)                                  # dimple for the grub tip (centre fin)
    return b

def plate(module, hs, hs_l, gap=8.0):
    bb = module.val().BoundingBox()
    mod = module.translate((-bb.xmin, -bb.ymin, -bb.zmin))
    w = bb.xmax - bb.xmin
    p = pusher(hs, hs_l).translate((w + gap + hs / 2, hs / 2 + 4, 0))
    return mod.union(p) if False else cq.Workplane('XY').add(mod.vals()).add(p.vals())   # separate bodies, one file

if __name__ == "__main__":
    os.makedirs('plates', exist_ok=True)
    for name, mk, hs, hsl in (('M1_UVB_module_plus_pusher', m.make_module_uvb, m.UV_HS, m.UV_HS_L),
                              ('M2_LED425_module_plus_pusher', m.make_module_425, m.HS, m.HS_L)):
        pl = plate(mk(), hs, hsl)
        comp = cq.Compound.makeCompound(pl.vals())
        cq.exporters.export(cq.Workplane('XY').add(comp), f'plates/{name}.stl', tolerance=0.05, angularTolerance=0.1)
        bb = comp.BoundingBox()
        print(name, f'{bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, bodies:', len(pl.vals()), 'valid:', all(v.isValid() for v in pl.vals()))
