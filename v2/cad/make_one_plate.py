"""Both LED modules + their test pushers + push plates on ONE bed plate (single STL)."""
import cadquery as cq
import source_selector_box_v2 as m
from make_print_plates import plate
p1 = plate(m.make_module_uvb(), m.UV_HS, m.UV_HS_L, board_d=m.UV_STAR_D)
p2 = plate(m.make_module_425(), m.HS, m.HS_L, board_d=m.LED_STAR_D)
w1 = cq.Compound.makeCompound(p1.vals()).BoundingBox().xmax
bodies = list(p1.vals()) + [v.translate(cq.Vector(w1 + 10, 0, 0)) for v in p2.vals()]
comp = cq.Compound.makeCompound(bodies)
bb = comp.BoundingBox()
# centre on a 256 x 256 bed
comp = comp.translate(cq.Vector(128 - bb.xlen / 2 - bb.xmin, 128 - bb.ylen / 2 - bb.ymin, -bb.zmin))
cq.exporters.export(cq.Workplane('XY').add(comp), 'plates/M1_M2_both_modules_plus_pushers_ONE_PLATE.stl', tolerance=0.05, angularTolerance=0.1)
print(f'{bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, bodies: {len(bodies)}, valid: {all(b.isValid() for b in bodies)}')
# check no two bodies overlap on the plate
import itertools
print('overlaps:', sum(1 for a, b in itertools.combinations(bodies, 2) if a.intersect(b).Volume() > 1e-3))
