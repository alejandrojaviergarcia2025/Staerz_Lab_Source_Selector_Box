"""
3-Source Selector Box (LED 425 nm / UltraFire 502UV / laser module) -> Avantes SMA905 reflection probe
Parametric model v0.2  (PRELIMINARY dimensions: verify with calipers)

Axes: X = width (0..W), Y = depth (0 = front/fiber side .. D = back), Z = height.
Optical axis of all sources: Z = AXIS_Z. Stations at X = ST.
Reference plane (emitting face of each source) at Y = REF_Y.

Run:  python3 source_selector_box.py   -> one STL per part + STEP assembly
"""
import cadquery as cq
import os

# ---------------- GLOBAL PARAMETERS ----------------
W, D, H = 170.0, 180.0, 55.0     # box (without lid)
T = 5.0                          # wall
FLOOR = 6.0                      # floor
AXIS_Z = 30.0                    # optical axis
ST = [35.0, 85.0, 135.0]         # X center of each station (50 mm pitch)
REF_Y = 32.0                     # reference plane
C = 0.3                          # print clearance (tune with the test coupon)

# Front slot (fiber + carriage handle)
SLOT_X = (15.0, 155.0)
SLOT_Z = (14.0, 40.0)

# Dovetail rail (separate part, screwed to the floor)
RAIL_X = (16.0, 154.0)
RAIL_YC = 18.0                   # Y center
RAIL_BOT, RAIL_TOP, RAIL_H = 14.0, 18.0, 5.0   # bottom width / top width / height
RAIL_SCREW_X = [20.0, 60.0, 110.0, 150.0]

MAG_D, MAG_H = 6.0, 2.0          # 6x2 mm magnets

# Cartridges
CART_W = 46.0
CART_Y = (33.2, 163.2)
CART_BASE = 5.0
POCKET = 1.5                     # floor pocket depth
CART_HOLES = [(-15.0, 45.0), (15.0, 150.0)]   # (dx, y) M3 screws from below

# Back-wall connectors
DC_JACK_D = 8.2                  # 5.5x2.1 panel DC jack (M8x1 typ.)
ROD_HOLE_D = 6.4                 # flashlight switch plunger
CABLE_NOTCH_W = 6.0              # laser cable notch (open at top)

# SMA bulkhead (typical .250" D-hole, flat at .235")
SMA_D, SMA_FLAT = 6.35 + 0.25, 5.97 + 0.2
PANEL_Y = (22.0, 25.0)           # carriage wall holding the bulkhead (ADJUST)

# Sources (PRELIMINARY)
LED_STAR_D, LED_STAR_T = 20.0, 1.6
HS = 25.0                        # 25x25x20 heatsink
HS_L = 20.0
DRV_W, DRV_L = 21.0, 33.0        # driver bay (LDD-700H ~20x32)
FL_HEAD_D, FL_HEAD_L = 34.0, 35.0
FL_BODY_D = 30.0
LASER_D = 12.0
LENS_CB_D = 12.8                 # future 1/2" lens seat (EMPTY for now)

LABELS = ['1  LED 425', '2  UV 400', '3  LASER']
INS_D, INS_DEPTH = 4.0, 6.7      # M3x5.7 heat-set insert (CNC Kitchen: 4.0 hole, depth = length+1)
M3_CLR, M3_PILOT = 3.4, 2.8
CB_D, CB_DEPTH = 6.5, 2.5        # M3 head counterbore under the floor

OUT = os.path.dirname(os.path.abspath(__file__))


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def cyl_y(x, z, d, y0, y1):
    """cylinder along Y"""
    return (cq.Workplane("XZ", origin=(0, y0, 0)).center(x, z).circle(d / 2).extrude(-(y1 - y0)))


def cyl_z(x, y, d, z0, z1):
    return cq.Workplane("XY", origin=(0, 0, z0)).center(x, y).circle(d / 2).extrude(z1 - z0)


def cyl_x(y, z, d, x0, x1):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).center(y, z).circle(d / 2).extrude(x1 - x0)


def dovetail(x0, x1, yc, bot, top, z0, h):
    pts = [(yc - bot / 2, z0), (yc + bot / 2, z0), (yc + top / 2, z0 + h), (yc - top / 2, z0 + h)]
    return cq.Workplane("YZ", origin=(x0, 0, 0)).polyline(pts).close().extrude(x1 - x0)


# ---------------- A1. BASE ----------------
def make_base():
    b = box(0, W, 0, D, 0, H)
    b = b.cut(box(T, W - T, T, D - T, FLOOR, H + 1))
    # corner bosses for lid inserts
    for (x0, y0) in [(T, T), (W - T - 10, T), (T, D - T - 10), (W - T - 10, D - T - 10)]:
        b = b.union(box(x0, x0 + 10, y0, y0 + 10, FLOOR, H))
        b = b.cut(cyl_z(x0 + 5, y0 + 5, INS_D, H - INS_DEPTH, H + 1))
    # front slot
    b = b.cut(box(SLOT_X[0], SLOT_X[1], -1, T + 1, SLOT_Z[0], SLOT_Z[1]))
    # cartridge pockets + counterbored M3 holes from below
    for xs in ST:
        b = b.cut(box(xs - CART_W / 2 - C, xs + CART_W / 2 + C, CART_Y[0] - C, CART_Y[1] + C,
                      FLOOR - POCKET, FLOOR + 1))
        for dx, y in CART_HOLES:
            b = b.cut(cyl_z(xs + dx, y, M3_CLR, -1, FLOOR))
            b = b.cut(cyl_z(xs + dx, y, CB_D, -1, CB_DEPTH))
    # rail screw holes
    for x in RAIL_SCREW_X:
        b = b.cut(cyl_z(x, RAIL_YC, M3_CLR, -1, FLOOR + 1))
        b = b.cut(cyl_z(x, RAIL_YC, CB_D, -1, CB_DEPTH))
    # back wall: DC jack (LED), plunger (flashlight), cable notch (laser)
    b = b.cut(cyl_y(ST[0], AXIS_Z, DC_JACK_D, D - T - 1, D + 1))
    b = b.cut(cyl_y(ST[1], AXIS_Z, ROD_HOLE_D, D - T - 1, D + 1))
    b = b.cut(box(ST[2] - CABLE_NOTCH_W / 2, ST[2] + CABLE_NOTCH_W / 2, D - T - 1, D + 1, AXIS_Z - 6, H + 1))
    return b


# ---------------- A2. LID ----------------
def make_lid():
    t = 3.0
    lid = box(0, W, 0, D, H, H + t)
    lip_h, lip_t = 3.0, 1.6
    outer = box(T + C, W - T - C, T + C, D - T - C, H - lip_h, H)
    inner = box(T + C + lip_t, W - T - C - lip_t, T + C + lip_t, D - T - C - lip_t, H - lip_h - 1, H)
    lip = outer.cut(inner)
    for (x0, y0) in [(T, T), (W - T - 10.5, T), (T, D - T - 10.5), (W - T - 10.5, D - T - 10.5)]:
        lip = lip.cut(box(x0 - 1, x0 + 11.5, y0 - 1, y0 + 11.5, H - lip_h - 1, H))
    lid = lid.union(lip)
    for (x, y) in [(T + 5, T + 5), (W - T - 5, T + 5), (T + 5, D - T - 5), (W - T - 5, D - T - 5)]:
        lid = lid.cut(cyl_z(x, y, M3_CLR, H - 5, H + t + 1))
    # Rev 0.2: vent slots above the LED heatsink + light-baffle hood (light must turn 90 deg to get in)
    xs = ST[0]
    for y in (40.0, 46.0, 52.0):
        lid = lid.cut(box(xs - 9, xs + 9, y, y + 2.5, H - 1, H + t + 1))
    hood = box(xs - 15, xs + 15, 35.0, 62.0, H + t, H + t + 5)
    hood = hood.cut(box(xs - 13, xs + 13, 37.0, 60.0, H + t - 0.1, H + t + 3))
    hood = hood.cut(box(xs - 16, xs - 12, 40.0, 57.0, H + t - 0.1, H + t + 3))
    hood = hood.cut(box(xs + 12, xs + 16, 40.0, 57.0, H + t - 0.1, H + t + 3))
    lid = lid.union(hood)
    # Rev 0.2: engraved station labels (0.6 mm deep)
    for xl, txt in zip(ST, LABELS):
        try:
            lbl = (cq.Workplane("XY", origin=(xl, 16.0, H + t)).text(txt, 6.0, -0.6, halign="center", valign="center"))
            lid = lid.cut(lbl)
        except Exception as e:
            print("label skipped:", e)
    return lid


# ---------------- J. RAIL ----------------
def make_rail():
    r = dovetail(RAIL_X[0], RAIL_X[1], RAIL_YC, RAIL_BOT, RAIL_TOP, FLOOR, RAIL_H)
    for xs in ST:  # magnets (detent)
        r = r.cut(cyl_z(xs, RAIL_YC, MAG_D + 0.2, FLOOR + RAIL_H - MAG_H - 0.2, FLOOR + RAIL_H + 1))
    for x in RAIL_SCREW_X:  # M3 pilot from below
        r = r.cut(cyl_z(x, RAIL_YC, M3_PILOT, FLOOR - 1, FLOOR + 4))
    return r


# ---------------- A3. CARRIAGE (modeled at station 2) ----------------
def make_carriage(xs=ST[1]):
    z0 = FLOOR + 0.4
    car = box(xs - 16, xs + 16, 6.0, 30.0, z0, 50.0)
    # handle that exits through the front slot
    car = car.union(box(xs - 8, xs + 8, -12.0, 6.0, SLOT_Z[0] + 1.0, SLOT_Z[0] + 7.0))
    # dovetail groove (with clearance)
    g = dovetail(xs - 17, xs + 17, RAIL_YC, RAIL_BOT + 2 * C, RAIL_TOP + 2 * C, z0 - 1, RAIL_H + 1 - 0.4 + C)
    car = car.cut(g)
    # magnet in the groove ceiling
    top_groove = FLOOR + RAIL_H + C
    car = car.cut(cyl_z(xs, RAIL_YC, MAG_D + 0.2, top_groove - 0.1, top_groove + MAG_H + 0.2))
    # clearance bores for SMA nuts (front and back of the panel)
    car = car.cut(cyl_y(xs, AXIS_Z, 14.0, 6.0 - 1, PANEL_Y[0]))
    car = car.cut(cyl_y(xs, AXIS_Z, 14.0, PANEL_Y[1], 30.0 + 1))
    # bulkhead D-hole in the panel
    hole = cyl_y(xs, AXIS_Z, SMA_D, PANEL_Y[0] - 1, PANEL_Y[1] + 1)
    flat_cut = box(xs - SMA_D, xs + SMA_D, PANEL_Y[0] - 1, PANEL_Y[1] + 1,
                   AXIS_Z + SMA_FLAT - SMA_D / 2, AXIS_Z + SMA_D)
    car = car.cut(hole.cut(flat_cut))
    return car


RIB = 2 * C + 0.15   # crush rib height: pushes each cartridge against its -X and front (datum) pocket walls


def cart_base(xs):
    z0, z1 = FLOOR - POCKET, FLOOR - POCKET + CART_BASE
    b = box(xs - CART_W / 2, xs + CART_W / 2, CART_Y[0], CART_Y[1], z0, z1)
    # Rev 0.2: crush ribs on the +X side and on the back end (datum seating, removes pocket play)
    for y in (55.0, 140.0):
        b = b.union(box(xs + CART_W / 2 - 0.01, xs + CART_W / 2 + RIB, y, y + 6, z0 + 0.5, z1))
    for dx in (-12.0, 6.0):
        b = b.union(box(xs + dx, xs + dx + 6, CART_Y[1] - 0.01, CART_Y[1] + RIB, z0 + 0.5, z1))
    for dx, y in CART_HOLES:
        b = b.cut(cyl_z(xs + dx, y, M3_PILOT, FLOOR - POCKET - 1, FLOOR - POCKET + 4))
    return b


TOP_BASE = FLOOR - POCKET + CART_BASE   # top face of the cartridge base


# ---------------- E1. LED CARTRIDGE ----------------
def make_cart_led(xs=ST[0]):
    c = cart_base(xs)
    y0 = CART_Y[0]
    # front wall with aperture for the LED dome
    c = c.union(box(xs - CART_W / 2, xs + CART_W / 2, y0, y0 + 2.0, TOP_BASE, 50.0))
    c = c.cut(cyl_y(xs, AXIS_Z, 10.0, y0 - 1, y0 + 3))
    # star + heatsink block
    yb0, yb1 = y0 + 2.0, y0 + 2.0 + LED_STAR_T + 0.3 + HS_L + 1.0
    c = c.union(box(xs - 19, xs + 19, yb0, yb1, TOP_BASE, 46.0))
    ys = yb0 + LED_STAR_T + 0.3
    c = c.cut(cyl_y(xs, AXIS_Z, LED_STAR_D + 0.6, yb0, ys))                     # star seat
    c = c.cut(box(xs - (LED_STAR_D + 0.6) / 2, xs + (LED_STAR_D + 0.6) / 2, yb0, ys, AXIS_Z, 47))  # loads from the top
    c = c.cut(box(xs - HS / 2 - C, xs + HS / 2 + C, ys, yb1 + 1, AXIS_Z - HS / 2 - C, 47))         # heatsink
    # wire channel under the block
    c = c.cut(box(xs - 3, xs + 3, yb0, yb1 + 1, TOP_BASE - 1.5, TOP_BASE + 0.01))
    # driver bay (two low rails)
    yd = 85.0
    for sx in (-1, 1):
        x_in = xs + sx * (DRV_W / 2 + C)
        x0, x1 = (x_in, x_in + 2) if sx > 0 else (x_in - 2, x_in)
        c = c.union(box(x0, x1, yd, yd + DRV_L, TOP_BASE, TOP_BASE + 4))
    return c


# ---------------- E2. FLASHLIGHT CARTRIDGE ----------------
def make_cart_flash(xs=ST[1]):
    c = cart_base(xs)
    y_head_front = CART_Y[0] + 0.3
    y_ring = y_head_front + FL_HEAD_L
    # head cradle
    c = c.union(box(xs - 21, xs + 21, y_head_front + 6, y_head_front + 26, TOP_BASE, AXIS_Z + 4))
    c = c.cut(cyl_y(xs, AXIS_Z, FL_HEAD_D + 2 * C, y_head_front, y_head_front + 27))
    # stop ring (head cannot pass, body can)
    c = c.union(box(xs - 22, xs + 22, y_ring, y_ring + 4, TOP_BASE, 50.0))
    c = c.cut(cyl_y(xs, AXIS_Z, FL_BODY_D + 2 * C + 0.4, y_ring - 1, y_ring + 5))
    # rear body cradle
    c = c.union(box(xs - 19, xs + 19, 120.0, 132.0, TOP_BASE, AXIS_Z + 2))
    c = c.cut(cyl_y(xs, AXIS_Z, FL_BODY_D + 2 * C, 119, 133))
    # hook-and-loop strap slots
    for y in (y_head_front + 13, 126.0):
        for sx in (-1, 1):
            c = c.cut(box(xs + sx * 21.5 - 1.5, xs + sx * 21.5 + 1.5, y - 6, y + 6, FLOOR - 3, TOP_BASE + 1))
    # side set screw to lock the zoom (M3 self-tapping)
    c = c.cut(cyl_x(y_head_front + 16, AXIS_Z - 6, 2.5, xs, xs + 22))
    return c


# ---------------- E3. LASER CARTRIDGE ----------------
def make_cart_laser(xs=ST[2]):
    c = cart_base(xs)
    y0 = CART_Y[0]
    # front wall: aperture + EMPTY seat for a future lens
    c = c.union(box(xs - CART_W / 2, xs + CART_W / 2, y0, y0 + 4.0, TOP_BASE, 50.0))
    c = c.cut(cyl_y(xs, AXIS_Z, 8.0, y0 - 1, y0 + 5))
    c = c.cut(cyl_y(xs, AXIS_Z, LENS_CB_D, y0 + 2.0, y0 + 5))
    # two split clamps
    for ya in (52.0, 80.0):
        c = c.union(box(xs - 10, xs + 10, ya, ya + 10, TOP_BASE, AXIS_Z + 12))
        c = c.cut(cyl_y(xs, AXIS_Z, LASER_D + 2 * C, ya - 1, ya + 11))
        c = c.cut(box(xs - 0.8, xs + 0.8, ya - 1, ya + 11, AXIS_Z, AXIS_Z + 13))           # split
        c = c.cut(cyl_x(ya + 5, AXIS_Z + 9, M3_CLR, xs - 11, xs + 11))                     # clamp screw
    return c


# ---------------- P. TOLERANCE COUPON (print FIRST) ----------------
def make_coupon():
    """60x24x8 plate: SMA D-hole, magnet pocket, M3 insert, M3 pilot,
    DC jack hole and Ø12 laser bore. Check fits before printing anything else."""
    p = box(0, 60, 0, 24, 0, 8)
    # bulkhead D-hole (vertical)
    d = cyl_z(8, 12, SMA_D, -1, 9).cut(box(0, 16, 12 + SMA_FLAT - SMA_D / 2, 24, -1, 9))
    p = p.cut(d)
    p = p.cut(cyl_z(19, 12, MAG_D + 0.2, 8 - MAG_H - 0.2, 9))      # 6x2 magnet
    p = p.cut(cyl_z(28, 7, INS_D, 8 - INS_DEPTH, 9))               # M3 insert
    p = p.cut(cyl_z(28, 17, M3_PILOT, 2, 9))                       # M3 pilot
    p = p.cut(cyl_z(38, 12, DC_JACK_D, -1, 9))                     # DC jack
    p = p.cut(cyl_z(51, 12, LASER_D + 2 * C, -1, 9))               # laser bore
    return p


# ---------------- F. SWITCH PLUNGER ----------------
def make_rod():
    tail_y = CART_Y[0] + 0.3 + 133.0            # flashlight tail (PRELIMINARY)
    rod = cyl_y(ST[1], AXIS_Z, ROD_HOLE_D - 0.6, tail_y + 0.5, D + 3)
    rod = rod.union(cyl_y(ST[1], AXIS_Z, 12.0, D + 3, D + 6))
    return rod


if __name__ == "__main__":
    parts = {
        "A1_base": make_base(),
        "A2_lid": make_lid(),
        "A3_carriage": make_carriage(),
        "J_rail": make_rail(),
        "E1_LED_cartridge": make_cart_led(),
        "E2_flashlight_cartridge": make_cart_flash(),
        "E3_laser_cartridge": make_cart_laser(),
        "F_switch_plunger": make_rod(),
        "P_tolerance_coupon": make_coupon(),
    }
    stl_dir = os.path.join(OUT, "stl")
    os.makedirs(stl_dir, exist_ok=True)
    asm = cq.Assembly(name="source_selector_box")
    for name, wp in parts.items():
        cq.exporters.export(wp, os.path.join(stl_dir, f"{name}.stl"), tolerance=0.05, angularTolerance=0.1)
        asm.add(wp, name=name)
        bb = wp.val().BoundingBox()
        print(f"{name:24s} {bb.xlen:6.1f} x {bb.ylen:6.1f} x {bb.zlen:6.1f} mm  vol={wp.val().Volume()/1000:6.1f} cm3")
    asm.save(os.path.join(OUT, "source_selector_box_assembly.step"))
    print("OK")
