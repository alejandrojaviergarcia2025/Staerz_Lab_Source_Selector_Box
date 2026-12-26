"""
SCOPE CO2 — Source Selector Box v2, Rev 1.1 "screw-in ports"  (PRELIMINARY dimensions: verify with calipers)

NEW CONCEPT (2026-12-15, Alejandro): the Avantes probe SCREWS onto the port of the station you want.
The SMA905 thread itself centres the fiber, so there is NO carriage, NO rail, NO alignment adjusters.

Front panel, 3 ports (X = 35 / 85 / 135 mm, Z = 30 mm), all with the thread pointing OUT of the box:
  1  SO2 : gold square-flange SMA905 receptacle #1 (flange inside the wall, barrel out), UVB LED 290-300 nm
           (1 W 3535 + quartz dome, 16 mm board) pressed right behind the bore by LED module M1. Driver LM317 (~52 mA).
  2  NO2 : gold receptacle #2 + LEDGUHON JH-3V14G45-T2B-M425 (420-425 nm, 700 mA max) in module M2. Driver LDD-700H.
  3  H2O : SMA905 bulkhead adapter (female-female, D-hole panel mount). The hybrid FC/APC->SMA905 patch cord from
           the 1392 nm laser screws on from INSIDE, the probe screws on from OUTSIDE: ferrules meet in the sleeve.
Rear bay (same as Rev 1.0-draft8): LD-DRV-2601-V1-TYPE1 + BFLD-1392-10SM-FA laser, fiber coil tray A6,
back panel (KIPRIM 12 V binding posts, fuse, selector 1-0-2, indicators, laser 5 V jack, RS-485 notch).
Axes: X width, Y depth (0 = front panel outer face, +Y into the box), Z up.
Run: python3 source_selector_box_v2.py  -> stl/*.stl + source_selector_box_v2.step
"""
import cadquery as cq
import os

# ---------------- GLOBAL ----------------
W, H = 210.0, 79.0                       # Rev 1.8: +40 wide for the RS-485 adapter inside, +8 tall for the coil tray; Rev 1.29: +10 for a taller laser driver
T = 5.0
FLOOR = 6.0
AXIS_Z = 30.0
ST = [55.0, 105.0, 155.0]                # Rev 1.13: centred across the 210 mm box (middle port at W/2)
C = 0.3
PART_WIN_W = 40.0                        # partition windows (Rev 1.9)
D = 92.0                                 # front bay depth (partition outer face)
INS_D, INS_DEPTH = 4.0, 6.7
M3_CLR, M3_PILOT = 3.4, 2.8
CB_D, CB_DEPTH = 6.5, 3.2                 # Rev 1.26: deep enough for an M3 socket head (3 mm)
DC_JACK_D = 8.2

# ---------------- PORTS ----------------
# measured 2026-12-15 (calipers): flange 12.61 / 12.81, total length 14.36, rear neck OD 4.58
SMAF_SQ = 12.8                           # gold flange side (max of the two readings)
SMAF_T = 1.75                             # flange thickness, nominal (photo est. 1.6-2.5) -> absorbed by sliding modules
SMAF_TOTAL_L = 14.36                     # thread tip -> neck tip (measured)
SMAF_BARREL_L = 8.66                     # front thread length (from the stack readings)
SMAF_NECK_D = 4.58                       # rear neck OD (measured)
SMAF_NECK_L = SMAF_TOTAL_L - SMAF_BARREL_L - SMAF_T     # ~5.4
NECK_SOCKET_D = 5.2                      # socket in the LED module for the rear neck
NECK_DESIGN = 6.0                        # dome is placed for a neck up to 6.0 mm (gap <= ~1 mm if shorter)
SMAF_BARREL_D = 6.35 + 0.4
# Rev 1.3 "drop-in modules": the square flange pocket is in the FRONT of each LED module (like the coupon),
# the box front wall only has a round hole + an outside counterbore, and guide rails locate the modules.
POCKET_D = 1.5                           # pocket depth in the module face: always < flange thickness, so the
                                         # flange stands proud and the wall clamps it when the module is pushed forward
# Rev 1.4 "own windows": no wall in front of the modules. Each module's nose comes through its own window in the
# box front wall and is flush with the outside. The gold piece drops in FROM THE TOP into a slot in the nose,
# behind a 1.5 mm front lip; the probe nut pulls the flange against the lip, so the flange thickness doesn't matter.
ALIGN_C = 0.25                           # the two fits that set LED-to-gold-bore alignment (both rest on the bottom)
GRACE = 0.5                              # 'millimetres of grace': every drop-in fit in the modules is 0.5 mm per side
LIP_T = 1.5                              # front lip of the module (U-slot for the thread, open to the top)
FL_SLOT_W = 3.0                          # flange slot (any flange <= 2.4 mm); the LED itself is the rear stop
U_SLOT_D = 7.4                           # thread clearance through the lip (1/4-36 = 6.35)
WIN_C = 1.0                              # Rev 1.12: 1 mm per side around each module nose (loose, not tight)
BAY_C = 1.0                              # Rev 1.12: 1 mm per side between each module base and its guide rails
MOD_HALF = 22.5                          # module base half-width (45 wide)
FACE_POCKET = 1.0                        # Rev 1.8: square pocket depth on the module face (flange stands proud)
PITCH_MIN, PITCH_MAX = 8.4, 9.8           # flange screw pitch range covered by the slotted pilots
M2_PILOT = 1.6
PORT_WALL = FACE_POCKET - SMAF_T          # flange FRONT face (outside the module face)
NUT_CB_D, NUT_CB_DEPTH = 14.0, 0.0       # (no counterbore now; the nut seats on the lip front face at y = 0)
PORT_HOLE_D = 8.0
RAIL_X = ((ST[0] + ST[1]) / 2, (ST[1] + ST[2]) / 2)   # guide rails between the module bays
RAIL_T, RAIL_L, RAIL_H = 50.0 - 2 * 22.5 - 2 * 1.0, 40.0, 5.0   # 3.0 thick -> exactly BAY_C each side
MOD_SLIDE = 1.5                          # LED modules slide +/-1.5 mm (slotted floor holes) to clamp the flange
BH_D, BH_FLAT = 6.35 + 0.25, 5.97 + 0.2  # (old Rev 1.1 bulkhead D-hole, kept for the coupon only)
# port 3 (Rev 1.2b): any SMA905-to-FC hybrid adapter (body up to Ø14). The probe screws onto the adapter's
# SMA end and the laser pigtail's FC/APC onto its FC end, so the fiber alignment is inside the adapter: the box
# only has to hold it. Through-hole in the wall + printed clamp block with 2 radial M3 grub screws.
P3_BORE = 14.6                           # accepts adapter bodies Ø8-14
P3_GRUB_Y = (9.0, 17.0)                  # two grubs, so a short body is still caught
P3_BLK_Y1 = T + 18.0
P3_TOP = AXIS_Z + P3_BORE / 2 + 2.0 + INS_DEPTH
FLANGE_BACK_Y = PORT_WALL + SMAF_T       # = 5.5 nominal (5.0-6.0 with the real flange)

# ---------------- LED MODULES ----------------
UV_STAR_D, UV_STAR_T = 15.6, 1.5      # measured 15.60 (15.35 across the notches)
UV_HS, UV_HS_L = 20.0, 6.0                # Rev 1.22: pusher 6 mm thick (was 10)
UVB_DOME_H = 1.3                         # visual only (3535 flat quartz window)
# 2026-12-16 calipers, gold neck resting on the LED: board bottom -> flange front face
UVB_STACK_M, LED425_STACK_M = 8.59, 12.66  # (UVB 0.338 in re-read, 425: 0.4985 in)
LED_PRESS_GAP = {'uvb': 0.0, '425': 0.0}  # Rev 1.6: DIRECT CONTACT (grub -> heatsink -> board -> LED -> gold neck)  # board this far behind 'touching' (flange thickness no longer matters)
def board_s(stack_m, board_t, kind):     # flange BACK face -> board FRONT face
    return stack_m - board_t - SMAF_T + LED_PRESS_GAP[kind]
COMB_GAP, COMB_H = 3.4, 6.0              # wire comb behind each LED module (pair of 1.6 mm wires, stacked)
NECK_DROP_W = 4.58 + 2 * 0.5              # (legacy name)
NECK_HOLE_D = 5.0                        # Rev 1.28: neck hole Ø5.0 (Ø4.58 neck) so it centres the flange; ream with a 5 mm drill if tight
CHAMBER_D = 6.4                          # Rev 1.28: small chamber in the front wall (neck + 425 dome Ø5.5); keeps >= 1 mm to the M2 pilots
PUSH_PLATE_T = 2.0                       # Rev 1.28: printed push plate behind the aluminium heatsink, so the grub never lands in a fin gap
BOARD_TRAVEL = 0.8                       # board/heatsink can slide this far either way to reach contact
WIRE_CH_W, WIRE_CH_H = 12.0, 5.0         # floor wire channel through each LED module
WIRE_SIDE_DZ = 6.0                       # Rev 1.21: side wire slot starts 6 mm below the LED axis
WIRE_SIDE_W = 9.0                        # Rev 1.21: slot 9 mm wide (2 thick silicone wires, ~3 mm each, side by side)
SOLDER_RELIEF = 3.0                      # (pre-1.25) depth of the solder/wire pocket in front of the board
SOLDER_RELIEF_MAX = 5.0                  # Rev 1.25: deeper solder room (less where the UVB front wall needs >= 1.5 mm)
BOARD_PLAY = 1.5                         # Rev 1.25: free space around the LED board, per side (adjust by hand)
PUSH_PLAY = 1.0                          # Rev 1.25: free space around the pusher / heatsink, per side
DOME_GAP = 0.25                          # dome tip 0.25 mm behind the neck tip (for NECK_DESIGN)
LED_STAR_D, LED_STAR_T = 19.25, 1.5   # measured 19.25
HS, HS_L = 25.0, 10.0                     # Rev 1.22: pusher 10 mm thick (was 20); alu 25x25x10 heatsink fits
LED425_DOME_H = 5.46                     # visual only (lens top above board, from the stack readings)
MOD_W, MOD_H = 36.0, 34.0
MOD_TOP_EXTRA = 4.0                      # Rev 1.16: LED modules 4 mm taller (top only; the optical axis does not move)
MOD_TAB = 6.0
DRV_W, DRV_L = 21.0, 33.0                # LDD-700H bay
UV_DRV_W, UV_DRV_L = 26.0, 40.0          # LM317 board bay
TOP_BASE = FLOOR + 3.0                   # module base plate top

# ---------------- helpers ----------------
def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def cyl_y(x, z, d, y0, y1):
    return (cq.Workplane("XZ", origin=(0, y0, 0)).center(x, z).circle(d / 2).extrude(-(y1 - y0)))


def cyl_z(x, y, d, z0, z1):
    return cq.Workplane("XY", origin=(0, 0, z0)).center(x, y).circle(d / 2).extrude(z1 - z0)


def slot_z(x, y, d, z0, z1, half=MOD_SLIDE):
    return cyl_z(x, y - half, d, z0, z1).union(cyl_z(x, y + half, d, z0, z1)).union(box(x - d / 2, x + d / 2, y - half, y + half, z0, z1))


def cyl_x(y, z, d, x0, x1):
    return cq.Workplane("YZ", origin=(x0, 0, 0)).center(y, z).circle(d / 2).extrude(x1 - x0)


def dovetail(x0, x1, yc, bot, top, z0, h):
    pts = [(yc - bot / 2, z0), (yc + bot / 2, z0), (yc + top / 2, z0 + h), (yc - top / 2, z0 + h)]
    return cq.Workplane("YZ", origin=(x0, 0, 0)).polyline(pts).close().extrude(x1 - x0)




# ---------------- A1. FRONT BAY ----------------
def make_front_bay():
    b = box(0, W, 0, D, 0, H)
    b = b.cut(box(T, W - T, T, D - T, FLOOR, H + 1))
    for (x0, y0) in [(T, T), (W - T - 10, T), (T, D - T - 10), (W - T - 10, D - T - 10)]:
        b = b.union(box(x0, x0 + 10, y0, y0 + 10, FLOOR, H))
        b = b.cut(cyl_z(x0 + 5, y0 + 5, INS_D, H - INS_DEPTH, H + 1))
    # ports 1 and 2: a window per bay; the module nose comes through it, flush with the outside
    for xs in ST[:2]:
        b = b.cut(box(xs - MOD_W / 2 - WIN_C, xs + MOD_W / 2 + WIN_C, -1, T + 1,
                      TOP_BASE - WIN_C, AXIS_Z + MOD_H / 2 + MOD_TOP_EXTRA + WIN_C + 1.0))   # Rev 1.28: +1 mm for bridge sag
    # guide rails between the 3 bays (each module drops in between them)
    for xr in RAIL_X:
        b = b.union(box(xr - RAIL_T / 2, xr + RAIL_T / 2, T - 0.01, T + RAIL_L, FLOOR - 0.01, TOP_BASE + RAIL_H))
    # port 3: window for the M3 clamp nose
    b = b.cut(box(ST[2] - 11 - WIN_C, ST[2] + 11 + WIN_C, -1, T + 1, TOP_BASE - WIN_C, P3_TOP + WIN_C + 1.0))
    # module floor screws (M3 from below, counterbored), slotted +/-MOD_SLIDE in y so the modules can slide to clamp
    for xs in ST:
        for dx, y in ((-14, 12.0), (14, 12.0), (0, 40.0)):
            b = b.cut(slot_z(xs + dx, y, M3_CLR, -1, FLOOR + 1)).cut(slot_z(xs + dx, y, CB_D, -1, CB_DEPTH))
    # Rev 1.19/1.21: 4 horizontal vent slots on BOTH side walls of the front bay
    for xw_ in ((-1, T + 1), (W - T - 1, W + 1)):
        for k in range(4):
            z_ = FLOOR + 14.0 + k * 7.0
            for ya_, yb_ in ((T + 18.0, T + 42.0), (T + 44.0, T + 68.0)):   # Rev 1.28: 2 mm centre rib -> two 24 mm bridges
                b = b.cut(box(xw_[0], xw_[1], ya_, yb_, z_, z_ + 3.5))
    # partition (back wall of the front bay): wire pass-throughs + patch-cord notch
    # Rev 1.9: the partition is OPEN: one big window per station, centred on each port (wires, pigtail, air)
    for x in ST:
        b = b.cut(box(x - PART_WIN_W / 2, x + PART_WIN_W / 2, D - T - 1, D + 1, FLOOR + 4, H - 8))
    # engraved port labels on the front face
    for xs, txt in zip(ST, ("SO2", "NO2", "H2O")):          # Rev 1.18: gas only, no numbers, no wavelengths
        try:
            lab = cq.Workplane("XZ", origin=(0, 0, 0)).center(xs, H - 4.0).text(txt, 4.0, -0.6, halign="center", valign="center")
            b = b.cut(lab.translate((0, 0.0, 0)))
        except Exception as e:
            print("label skipped:", e)
    return b


# ---------------- LED MODULES (M1 UVB, M2 425 nm) ----------------
def nose_chamfer(xs, half):
    """Rev 1.28: 45° wedge removed under a module nose (y < T), so the nose doesn't overhang 5 mm at 3 mm above the bed."""
    return cq.Workplane("YZ", origin=(xs - half, 0, 0)).polyline([(T + 0.01, TOP_BASE - 1.0), (T + 0.01, TOP_BASE),
         (-1.0, TOP_BASE + T + 1.01), (-1.0, TOP_BASE - 1.0)]).close().extrude(2 * half)


def led_module_span(star_t, hs_l, S):
    y0 = 0.0                                 # module nose flush with the box outside face
    return y0, y0 + S + star_t + 0.3 + hs_l + PUSH_PLATE_T + 1.0 + MOD_TAB   # Rev 1.28: + push plate


def make_led_module(xs, star_d, star_t, hs, hs_l, S, chamber_d, drv_w, drv_l):
    """Front face presses on the back of the gold flange (and the wall). Dome chamber right behind the
    bore, board on a ledge, heatsink behind (loads from the top), rear grub screw clamps the stack.
    Base plate with 3 M3 floor screws and the driver bay."""
    y0, y1 = led_module_span(star_t, hs_l, S)
    zc = AXIS_Z
    z0, z1 = zc - MOD_H / 2, zc + MOD_H / 2 + MOD_TOP_EXTRA
    base = box(xs - MOD_HALF, xs + MOD_HALF, T, y1 + drv_l + 5, FLOOR, TOP_BASE)     # base front edge stops on the wall
    for dx, y in ((-14, 12.0), (14, 12.0), (0, 40.0)):
        base = base.cut(cyl_z(xs + dx, y, M3_PILOT, FLOOR - 1, TOP_BASE + 1))
    blk = box(xs - MOD_W / 2, xs + MOD_W / 2, y0, y1, TOP_BASE - 0.01, z1)
    # Rev 1.8: the gold piece is SCREWED onto the module FACE (like the coupon): shallow square pocket on the outside
    # face + Ø5.6 hole for the neck + 4 M2 self-tap pilots, slotted along the diagonals (flange hole pitch 8.4-9.8).
    s_ = SMAF_SQ + 2 * ALIGN_C
    blk = blk.cut(box(xs - s_ / 2, xs + s_ / 2, y0 - 1, y0 + FACE_POCKET, zc - s_ / 2, zc + s_ / 2))
    for dx in (-1, 1):
        for dz in (-1, 1):
            a_, b_ = PITCH_MIN / 2, PITCH_MAX / 2
            pil = cyl_y(xs + dx * a_, zc + dz * a_, M2_PILOT, y0 - 1, y0 + 7)
            for k in range(1, 8):
                f = a_ + (b_ - a_) * k / 7
                pil = pil.union(cyl_y(xs + dx * f, zc + dz * f, M2_PILOT, y0 - 1, y0 + 7))
            blk = blk.cut(pil)
    yb = y0 + S                                                                            # board front (measured)
    # Rev 1.7: drop path for the gold piece's rear neck (Ø4.58 x ~3.7). Without it the neck hits the block and the
    # piece can't go down into the slot. Open from the flange slot back to the board bore, Ø4.58 + 2 x GRACE wide.

    relief = min(SOLDER_RELIEF_MAX, yb - (y0 + FACE_POCKET) - 2.3)   # Rev 1.26: >= 2.3 mm wall for the M2 screws
    blk = blk.cut(cyl_y(xs, zc, NECK_HOLE_D, y0 - 1, y0 + FACE_POCKET + 1))                 # neck hole through the face
    # Rev 1.28: only a small chamber through the rest of the front wall (neck end + 425 dome); the big cavity starts behind
    blk = blk.cut(cyl_y(xs, zc, CHAMBER_D, y0 + FACE_POCKET + 1, yb - relief + 0.01))
    # Rev 1.6: no fixed ledge in front of the board. The board slides in a centring bore (+/-BOARD_TRAVEL) and is
    # pushed forward by the heatsink + rear grub screw until the LED touches the gold neck (direct contact).
    yh = yb + star_t - BOARD_TRAVEL                                                        # heatsink pocket start
    # Rev 1.25 (Alejandro): no LED-shaped bore. A plain square space, BOARD_PLAY bigger per side, open to the top, so the
    # board can be placed and adjusted by hand; deeper room in front for solder blobs and wire bends.
    # Rev 1.27 (Alejandro): ONE even space from the solder room to the back wall — no steps or narrowing.
    # As wide as the pusher + PUSH_PLAY per side, open to the top. Its floor is at the pusher's bottom (zc - hs/2), so the
    # pusher (with the LED board taped to it) rests on it and sits centred on the gold neck without any adjusting.
    cav_w = hs + 2 * PUSH_PLAY
    blk = blk.cut(box(xs - cav_w / 2, xs + cav_w / 2, yb - relief, y1 - MOD_TAB, zc - hs / 2, z1 + 1))
    # Rev 1.2d: solder/wire relief. The board front rests only on a narrow ring around the LED body;
    # from that ring out to the board edge there is a 3 mm deep pocket for solder blobs and wire bends,
    # open to the top (wires go up and out), plus side slots down to the floor channel.

    # Rev 1.15: wires leave from the SIDE (Alejandro). One slot through the left wall at LED height, open to the top:
    # both wires are laid in from above through the solder pocket and come straight out the side. No floor drops.
    # Rev 1.24: drop slot for the LED dome — the 425 nm lens sits inside the neck hole, so the stack could not be
    # lowered straight in. A slot as wide as the neck hole runs from the hole up to the top, behind the face skin.
    # (Rev 1.26: dome drop slot removed — the stack is lowered held 1 mm back, then the grub pushes it forward)
    for sx_ in (-1, 1):                                        # Rev 1.21: one slot on EACH side (Alejandro)
        xa_, xb_ = (xs - MOD_W / 2 - 1, xs) if sx_ < 0 else (xs, xs + MOD_W / 2 + 1)
        ys0_ = max(yb - relief - 1.0, T + 0.5)            # Rev 1.28: never in front of the box wall (keeps the face tied in)
        blk = blk.cut(box(xa_, xb_, ys0_, ys0_ + WIRE_SIDE_W, zc - WIRE_SIDE_DZ, z1 + 1))

    blk = blk.cut(cyl_y(xs, zc, INS_D, y1 - MOD_TAB - 0.1, y1 + 1))                      # grub insert
    m_ = base.union(blk)
    m_ = m_.cut(nose_chamfer(xs, MOD_W / 2 + 1))                                    # Rev 1.28
    for dx, y in ((-14, 12.0), (14, 12.0), (0, 40.0)):                                    # Rev 1.26: pilots into the block
        m_ = m_.cut(cyl_z(xs + dx, y, M3_PILOT, FLOOR - 1, TOP_BASE + 3.5))
    for x0 in (T - 1, W - T - 10 - 1.0):                        # clear the lid-insert corner bosses (+1 mm)
        m_ = m_.cut(box(x0, x0 + 12.0, 0, T + 11.0, 0, H + 1))
        m_ = m_.cut(box(x0, x0 + 12.0, D - T - 11.0 - MOD_SLIDE, D, 0, H + 1))   # rear bosses too
    yd = y1 + 4
    for sx in (-1, 1):                                                                    # driver bay rails
        x_in = xs + sx * (drv_w / 2 + C)
        x0, x1 = (x_in, x_in + 2) if sx > 0 else (x_in - 2, x_in)
        m_ = m_.union(box(x0, x1, yd, yd + drv_l, TOP_BASE, TOP_BASE + 4))
    return m_


def make_module_uvb():
    return make_led_module(ST[0], UV_STAR_D, UV_STAR_T, UV_HS, UV_HS_L, FACE_POCKET + board_s(UVB_STACK_M, UV_STAR_T, 'uvb'), 6.0, UV_DRV_W, UV_DRV_L)


def make_module_425():
    return make_led_module(ST[1], LED_STAR_D, LED_STAR_T, HS, HS_L, FACE_POCKET + board_s(LED425_STACK_M, LED_STAR_T, '425'), 9.0, DRV_W, DRV_L)


# ---------------- M3. LASER-PORT CORD GUIDE ----------------
def make_cord_guide(xs=ST[2]):
    """Port-3 clamp + pigtail guide: a block with an Ø14.6 bore in line with the wall hole holds the SMA-FC adapter
    (2 radial M3 grub screws in heat-set inserts from the top), then two snap-in cradles keep the laser pigtail
    straight to the partition notch. 3 M3 floor screws (slotted floor holes)."""
    g = box(xs - MOD_HALF, xs + MOD_HALF, T, 80.0, FLOOR, TOP_BASE)
    for dx, y in ((-14, 12.0), (14, 12.0), (0, 40.0)):
        g = g.cut(cyl_z(xs + dx, y, M3_PILOT, FLOOR - 1, TOP_BASE + 1))
    top = P3_TOP
    blk = box(xs - 11, xs + 11, 0.0, P3_BLK_Y1, TOP_BASE - 0.01, top)                 # nose through the wall window
    blk = blk.cut(cyl_y(xs, AXIS_Z, P3_BORE, -1, P3_BLK_Y1 + 1))
    for yg in P3_GRUB_Y:
        blk = blk.cut(cyl_z(xs, yg, INS_D, top - INS_DEPTH, top + 1)).cut(cyl_z(xs, yg, M3_CLR, AXIS_Z, top + 1))
    g = g.union(blk)
    g = g.cut(nose_chamfer(xs, 12.0))                                               # Rev 1.28
    for ya in (44.0, 70.0):
        c = box(xs - 8, xs + 8, ya, ya + 6, TOP_BASE - 0.01, AXIS_Z + 3)
        c = c.cut(cyl_y(xs, AXIS_Z, 3.6, ya - 1, ya + 7))
        c = c.cut(box(xs - 1.5, xs + 1.5, ya - 1, ya + 7, AXIS_Z, AXIS_Z + 4))
        c = c.cut(box(xs - 9, xs + 9, ya + 1.5, ya + 4.5, TOP_BASE + 2, TOP_BASE + 4))
        g = g.union(c)
    for x0 in (W - T - 10 - 1.0,):
        g = g.cut(box(x0, x0 + 12.0, 0, T + 11.0, 0, H + 1))
        g = g.cut(box(x0, x0 + 12.0, D - T - 11.0 - MOD_SLIDE, D, 0, H + 1))   # rear boss too
    return g


# ---------------- A2. LID (front part) ----------------
def make_front_lid():
    t = 3.0
    top = H + t
    lid = box(0, W, 0, D, H, top)
    lip = box(T + C, W - T - C, T + C, D - T - C, H - 3, H).cut(box(T + C + 1.6, W - T - C - 1.6, T + C + 1.6, D - T - C - 1.6, H - 4, H))
    for (x0, y0) in [(T, T), (W - T - 10.5, T), (T, D - T - 10.5), (W - T - 10.5, D - T - 10.5)]:
        lip = lip.cut(box(x0 - 1, x0 + 11.5, y0 - 1, y0 + 11.5, H - 4, H))
    lid = lid.union(lip)
    for (x, y) in [(T + 5, T + 5), (W - T - 5, T + 5), (T + 5, D - T - 5), (W - T - 5, D - T - 5)]:
        lid = lid.cut(cyl_z(x, y, M3_CLR, H - 5, top + 1))
    xs = ST[1]                                                  # vents + light baffle over the 425 nm heatsink
    for y in (17.0, 26.0):                                      # Rev 1.13: 2 big slots (were 3 small)
        lid = lid.cut(box(xs - 10, xs + 10, y, y + 5.0, H - 1, top + 1))
    # Rev 1.26: the light baffle hangs INSIDE (under the vents) instead of sitting on top, so the lid's outside face is
    # flat and it prints face-down with no supports. Air goes out sideways under the baffle roof, then up the vents.
    hood = box(xs - 15, xs + 15, 11.0, 38.0, H - 5, H)
    hood = hood.cut(box(xs - 13, xs + 13, 13.0, 36.0, H - 3, H + 0.1))
    hood = hood.cut(box(xs - 16, xs - 12, 16.0, 33.0, H - 3, H + 0.1)).cut(box(xs + 12, xs + 16, 16.0, 33.0, H - 3, H + 0.1))
    lid = lid.union(hood)
    for xl, yl, txt, size in []:                                  # Rev 1.17: no text on the lid (Alejandro)
        try:
            lid = lid.cut(cq.Workplane("XY", origin=(xl, yl, top)).text(txt, size, -0.6, halign="center", valign="center"))
        except Exception as e:
            print("label skipped:", e)
    return lid


# ---------------- REAR BAY (laser driver, coil, back panel) — from Rev 1.0-draft8 ----------------
AL = 115.0
DRV_BOARD = (118.0, 86.0)                # LD-DRV-2601 red frame, X x Y (tape, +/-3 mm)
DRV_HOLES = (111.0, 76.0)                # corner screws (tape, +/-3 mm) -> 16 x 16 pads, drill on assembly
DRV_PAD = 16.0
DRV_STANDOFF_H = 5.0
DRV_BOARD_STACK_H = 48.0                 # frame + ZIF height allowance under the coil tray (Rev 1.29: 38 -> 48, driver not measured)
COIL_ID, COIL_OD = 84.0, 100.0
COIL_TRAY_Z = FLOOR + DRV_STANDOFF_H + DRV_BOARD_STACK_H + 2.0
LASER_JACK_D = 8.2
RS485_NOTCH_W = 14.0   # Rev 1.18: wider USB cable exit (was narrower)
RS485_W = 34.0                           # cradle inner width (adapter 33 wide)
RS485_X = 177.5
RS485_Y0, RS485_Y1 = D + 10.0, D + 95.0
JOIN_INS = []
PANEL = dict(uvb=27.0, led425=50.0, laser=124.0)   # Rev 1.19: LED exits 20 wide x 18 tall   # Rev 1.14: 3 small cable slots (x), no panel parts
CABLE_SLOT_W, CABLE_SLOT_H = 6.0, 6.0
LED_SLOT_W, LED_SLOT_H = 20.0, 18.0                # Rev 1.19: purple/pink LED cable exits, much bigger             # cable exits only; the KIPRIM / 5 V adapter connect outside

FAN = 40.0                               # Rev 1.13: 40 x 40 x 10 mm fan on top of the rear lid, blowing out
FAN_X, FAN_Y = 150.0, D + 80.0           # over the coil tray's rear window, right above the laser driver
FAN_HOLE, FAN_PITCH = 38.0, 32.0

# ---------------- A4. REAR ANNEX ----------------
Y_A0, Y_A1 = D, D + AL


def drv_origin():
    """board lower-left corner (x, y): pushed to the back-right so the coil sits over the front-left"""
    return 35.0, Y_A1 - T - 1.5 - DRV_BOARD[1]                 # fixed x (box got wider on the right for RS-485)


def make_annex():
    a = box(0, W, Y_A0, Y_A1, 0, H)
    a = a.cut(box(T, W - T, Y_A0 - 1, Y_A1 - T, FLOOR, H + 1))        # open toward A1, closed back
    # front flange (bolts to A1 back wall) — inner rim
    rim = box(T, W - T, Y_A0, Y_A0 + 4, FLOOR, H).cut(box(T + 8, W - T - 8, Y_A0 - 1, Y_A0 + 5, FLOOR + 8, H + 1))   # Rev 1.28: no top band (it printed in mid-air)
    a = a.union(rim)
    for x, z in JOIN_INS:
        a = a.cut(cyl_y(x, z, M3_CLR, Y_A0 - 1, Y_A0 + 5))
        a = a.cut(cyl_y(x, z, CB_D, Y_A0 + 4 - CB_DEPTH, Y_A0 + 5))
    # corner bosses for the annex lid
    for (x0, y0) in [(T, Y_A1 - T - 10), (W - T - 10, Y_A1 - T - 10)]:
        a = a.union(box(x0, x0 + 10, y0, y0 + 10, FLOOR, H))
        a = a.cut(cyl_z(x0 + 5, y0 + 5, INS_D, H - INS_DEPTH, H + 1))
    # driver standoffs
    ox, oy = drv_origin()
    cx, cy = ox + DRV_BOARD[0] / 2, oy + DRV_BOARD[1] / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            px, py = cx + sx * DRV_HOLES[0] / 2, cy + sy * DRV_HOLES[1] / 2
            a = a.union(box(px - DRV_PAD / 2, px + DRV_PAD / 2, py - DRV_PAD / 2, min(py + DRV_PAD / 2, Y_A1 - T),
                            FLOOR, FLOOR + DRV_STANDOFF_H))      # flat pad: VHB tape, or mark + drill 2.5 + M3 self-tap
    # coil-tray posts (outside board footprint)
    for px, py in COIL_POSTS():
        a = a.union(cyl_z(px, py, 10.0, FLOOR, COIL_TRAY_Z))                  # Rev 1.29: Ø10 (was 8), the posts are 10 mm taller
        a = a.cut(cyl_z(px, py, M3_PILOT, COIL_TRAY_Z - 8, COIL_TRAY_Z + 1))
    # back-wall ports: 12 V for st.1 and st.2 LED drivers, 5 V for the laser driver, RS-485 cable notch
    for k, x in PANEL.items():                                 # Rev 1.14: 3 rectangular cable slots
        w_, h_ = (LED_SLOT_W, LED_SLOT_H)                          # Rev 1.21: laser power exit as big as the LED ones   # Rev 1.18: LED ones bigger
        a = a.cut(box(x - w_ / 2, x + w_ / 2, Y_A1 - T - 1, Y_A1 + 1, AXIS_Z - h_ / 2, AXIS_Z + h_ / 2))
    # Rev 1.17: side vents on BOTH side walls of the rear bay (no fan): warm air rises out the lid slots
    for xw in ((-1, T + 1), (W - T - 1, W + 1)):
        for k in range(8):                                     # Rev 1.20: thinner stripes (4 mm), more of them
            y0 = Y_A0 + 22.0 + k * 10.0
            a = a.cut(box(xw[0], xw[1], y0, y0 + 4.0, FLOOR + 8, FLOOR + 32))
    # USB-RS485 adapter (LINGFEI, ~92 x 33 x 20 + USB boot) lies along Y on the right, USB end to the back wall
    rx0, rx1 = RS485_X - RS485_W / 2, RS485_X + RS485_W / 2
    for xr in (rx0 - 2.0, rx1):
        a = a.union(box(xr, xr + 2.0, RS485_Y0, RS485_Y1, FLOOR - 0.01, FLOOR + 6.0))       # side rails (VHB on the floor)
    a = a.cut(box(RS485_X - RS485_NOTCH_W / 2, RS485_X + RS485_NOTCH_W / 2, Y_A1 - T - 1, Y_A1 + 1, FLOOR + 6, H + 1))  # USB cable exit
    return a


def COIL_POSTS():
    xc, yc = coil_center()
    r = COIL_OD / 2 + 9                      # Rev 1.28: screw heads and hex key clear the coil rim
    return [(xc - r * 0.7, yc - r * 0.7), (xc + r * 0.7, Y_A0 + 12.0), (xc - r * 0.7, yc + r * 0.7)]   # all off the board


def coil_center():
    return T + 4 + COIL_OD / 2, Y_A0 + 6 + COIL_OD / 2


# ---------------- A6. FIBER COIL TRAY (sits above the driver board) ----------------
def make_coil_tray():
    xc, yc = coil_center()
    z0 = COIL_TRAY_Z
    t = box(T + 2, W - T - 2, Y_A0 + 5, Y_A1 - T - 2, z0, z0 + 2)
    t = t.cut(box(T + 30, W - T - 30, Y_A1 - T - 50, Y_A1 - T - 1, z0 - 1, z0 + 3))   # bigger window over laser/JST (Rev 1.9)
    t = t.cut(cyl_z(xc, yc, COIL_ID - 6, z0 - 1, z0 + 3))                               # open hub centre: the laser is visible
    # Rev 1.10: fiber pass-through (Alejandro's red dot): the laser pigtail comes from port 3 UNDER the tray and rises
    # through this rounded slot (12 x 30, long so the SM fiber climbs gently, R >= 20) to the coil rim gap.
    px, py0, py1, pw = ST[2], Y_A0 + 8.0, Y_A0 + 38.0, 12.0
    t = t.cut(box(px - pw / 2, px + pw / 2, py0 + pw / 2, py1 - pw / 2, z0 - 1, z0 + 3)
              .union(cyl_z(px, py0 + pw / 2, pw, z0 - 1, z0 + 3)).union(cyl_z(px, py1 - pw / 2, pw, z0 - 1, z0 + 3)))
    for x0 in (T - 1, W - T - 11):                                                    # clear lid-insert bosses
        t = t.cut(box(x0, x0 + 12, Y_A1 - T - 11, Y_A1, z0 - 1, z0 + 3))
    hub = cyl_z(xc, yc, COIL_ID, z0 + 2, z0 + 12).cut(cyl_z(xc, yc, COIL_ID - 6, z0 + 1, z0 + 13))   # 3 mm walls (were 2, warped)
    rim = cyl_z(xc, yc, COIL_OD + 6, z0 + 2, z0 + 12).cut(cyl_z(xc, yc, COIL_OD, z0 + 1, z0 + 13))
    rim = rim.cut(box(xc + 10, xc + COIL_OD, yc - 4, yc + 4.6, z0 + 2, z0 + 13))        # cord exit gap (Rev 1.24: no groove, edge off the window line)
    rim = rim.cut(box(xc - 4, xc + 4, yc - COIL_OD, yc - 10, z0 + 2, z0 + 13))          # cord entry gap (toward E3)
    t = t.union(hub).union(rim)
    # Rev 1.28: keep a plate ring under the hub, the channel and the rim, so no wall prints in mid-air and the coil has a floor
    t = t.union(cyl_z(xc, yc, COIL_OD + 6, z0, z0 + 2).cut(cyl_z(xc, yc, COIL_ID - 6, z0 - 1, z0 + 3)))
    for x0 in (T - 1, W - T - 11):
        t = t.cut(box(x0, x0 + 12, Y_A1 - T - 11, Y_A1, z0 - 1, z0 + 3))
    # (Rev 1.11: FC/APC sleeve clip removed: the pigtail goes straight to the SMA-FC adapter at port 3)
    for px, py in COIL_POSTS():
        t = t.cut(cyl_z(px, py, M3_CLR, z0 - 1, z0 + 3))
    return t


# ---------------- A5. ANNEX LID (vents over the laser driver / TEC) ----------------
def make_annex_lid():
    t = 3.0
    top = H + t
    lid = box(0, W, Y_A0, Y_A1, H, top)
    lip = box(T + C, W - T - C, Y_A0 + 4 + C, Y_A1 - T - C, H - 3, H).cut(
        box(T + C + 1.6, W - T - C - 1.6, Y_A0 + 5.6, Y_A1 - T - C - 1.6, H - 4, H))
    for (x0, y0) in [(T, Y_A1 - T - 10.5), (W - T - 10.5, Y_A1 - T - 10.5)]:
        lip = lip.cut(box(x0 - 1, x0 + 11.5, y0 - 1, y0 + 11.5, H - 4, H))
    lid = lid.union(lip)
    for (x, y) in [(T + 5, Y_A1 - T - 5), (W - T - 5, Y_A1 - T - 5)]:
        lid = lid.cut(cyl_z(x, y, M3_CLR, H - 5, top + 1))
    # Rev 1.17: no fan. 6 vent slots over the laser driver, where the coil tray is open underneath (as printed)
    for k in range(6):
        y = Y_A1 - T - 48.0 + k * 8.0
        lid = lid.cut(box(W / 2 - 55.0, W / 2 + 55.0, y, y + 3.0, H - 5, top + 1))
    for xl, yl, txt, size in []:                                  # Rev 1.17: '1392' text removed
        try:
            lid = lid.cut(cq.Workplane("XY", origin=(xl, yl, top)).text(txt, size, -0.6, halign="center", valign="center"))
        except Exception as e:
            print("label skipped:", e)
    return lid



def make_box():
    """ONE printed enclosure: front bay (3 screw-in ports + LED modules) + rear bay (laser driver)."""
    b = make_front_bay().union(make_annex())
    # Rev 1.24: trim the lid ledge behind the partition where the coil-tray rim passes, so the tray drops straight in
    xc_, yc_ = coil_center()
    return b.cut(box(xc_ - 30, xc_ + 30, D + 2.5, D + 6, H - 6, H + 1))


def make_full_lid():
    return make_front_lid().union(make_annex_lid())


def make_coupon():
    """Rev 1.28: face test coupon = the real front 6 mm of M1 (UVB) and M2 (425), cut from the module models,
    z = AXIS_Z +- 13, same print orientation as the modules (base down). Screw the gold piece on with the real M2
    screws, check the barrel, the neck hole and that the probe seats. Then print the modules."""
    out = None
    for i, mod in enumerate((make_module_uvb(), make_module_425())):
        xs = ST[i]
        sl = mod.intersect(box(xs - MOD_W / 2 - 1, xs + MOD_W / 2 + 1, -1.0, 6.0, AXIS_Z - 13, AXIS_Z + 13))
        sl = sl.translate((-xs + i * 45.0, 0, -(AXIS_Z - 13)))
        out = sl if out is None else out.union(sl)
    return out


def parts_for(variant='A'):
    return {
        "A1_box": make_box(), "A2_lid": make_full_lid(),
        "M1_UVB_module": make_module_uvb(), "M2_LED425_module": make_module_425(),
        "M3_laser_cord_guide": make_cord_guide(),
        "A6_fiber_coil_tray": make_coil_tray(),
    }


OUT = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    stl_dir = os.path.join(OUT, "stl")
    os.makedirs(stl_dir, exist_ok=True)
    for f in os.listdir(stl_dir):
        os.remove(os.path.join(stl_dir, f))
    asm = cq.Assembly(name="source_selector_box_v2_1")
    for name, wp in parts_for().items():
        cq.exporters.export(wp, os.path.join(stl_dir, f"{name}.stl"), tolerance=0.05, angularTolerance=0.1)
        bb = wp.val().BoundingBox()
        print(f"{name:26s} {bb.xlen:6.1f} x {bb.ylen:6.1f} x {bb.zlen:6.1f} mm  vol={wp.val().Volume()/1000:6.1f} cm3")
        asm.add(wp, name=name)
    asm.save(os.path.join(OUT, "source_selector_box_v2.step"))
    # Rev 1.28b: no coupon in the print package (make_coupon() kept for reference)
    print("OK")
