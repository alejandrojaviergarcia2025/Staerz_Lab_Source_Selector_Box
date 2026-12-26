"""Export v2 meshes (printed parts + realistic purchased components) for the documentation page.
Writes site/meshes.json. Component sizes are datasheet/nominal values or ESTIMATES where marked."""
import sys, json, base64, math, numpy as np
sys.path.insert(0, '/home/claude/v2')
import cadquery as cq
import source_selector_box_v2 as m

box, cyl_y, cyl_z, cyl_x = m.box, m.cyl_y, m.cyl_z, m.cyl_x
ST, AZ, D, FL = m.ST, m.AXIS_Z, m.D, m.FLOOR


def mesh(wp, tol=0.2, ang=0.3):
    v, f = wp.val().tessellate(tol, ang)
    V = np.array([(p.x, p.y, p.z) for p in v], np.float32)
    F = np.array(f, np.uint32).ravel()
    return base64.b64encode(V.tobytes()).decode(), base64.b64encode(F.tobytes()).decode()


def U(*ws):
    r = ws[0]
    for w in ws[1:]:
        r = r.union(w)
    return r


def sphere(x, y, z, r, cut_y_above=None):
    s = cq.Workplane("XY").sphere(r).translate((x, y, z))
    if cut_y_above is not None:      # keep the half toward -Y (dome facing the fiber)
        s = s.cut(box(x - r - 1, x + r + 1, cut_y_above, cut_y_above + r + 1, z - r - 1, z + r + 1))
    return s


def disc_y(x, z, d, y0, y1):
    return cyl_y(x, z, d, y0, y1)


# ---------------- component builders (CAD coords: X width, Y depth (−Y = toward fiber), Z up) ----------------
def star20(x, z, y0, t=1.5):
    """20 mm hex 'star' MCPCB with 6 notches (vendor drawing: 20.0 mm, 1.5 mm)."""
    d = m.LED_STAR_D                                   # measured 19.25
    s = disc_y(x, z, d, y0, y0 + t)
    for k in range(6):
        a = math.radians(30 + 60 * k)
        s = s.cut(disc_y(x + d / 2 * math.cos(a), z + d / 2 * math.sin(a), 3.2, y0 - 1, y0 + t + 1))
    return s


def board16(x, z, y0, t=1.5):
    """16 mm round aluminium board with two side notches (UVB listing, 'butterfly' outline)."""
    d = m.UV_STAR_D                                    # measured 15.60
    s = disc_y(x, z, d, y0, y0 + t)
    for sx in (-1, 1):
        s = s.cut(disc_y(x + sx * d / 2, z, 4.0, y0 - 1, y0 + t + 1))
    return s


def emitter3w(x, z, yf):
    """3 W emitter on the star front face yf: Ø8 body 2.7 mm + Ø5.5 lens -> 5.45 mm tall (measured stack)."""
    base = disc_y(x, z, 8, yf - 2.7, yf)
    return base, sphere(x, yf - 2.7, z, 2.75, cut_y_above=yf - 2.7)


def pkg3535(x, z, yf):
    """3535 UVB package 3.5 x 3.5 x 1.3 mm with a flat quartz window (as in the photo)."""
    p = box(x - 1.75, x + 1.75, yf - 1.2, yf, z - 1.75, z + 1.75)
    return p, box(x - 1.3, x + 1.3, yf - 1.3, yf - 1.2, z - 1.3, z + 1.3)


def finned_hs(x, z, y0, w, l, fins=6, base_t=3.0, fin_t=1.2):
    """Finned aluminium heatsink: base plate against the star (front), fins running back in +Y."""
    hs = box(x - w / 2, x + w / 2, y0, y0 + base_t, z - w / 2, z + w / 2)
    pitch = (w - fin_t) / (fins - 1)
    for k in range(fins):
        fx = x - w / 2 + k * pitch
        hs = hs.union(box(fx, fx + fin_t, y0 + base_t - 0.01, y0 + l, z - w / 2, z + w / 2))
    return hs


def spring(x, y, z0, h=8.0, d=5.0, wire=0.6, pitch=1.4):
    try:
        path = cq.Wire.makeHelix(pitch, h, d / 2 - wire / 2)
        prof = cq.Workplane("XZ").center(d / 2 - wire / 2, 0).circle(wire / 2)
        sp = prof.sweep(cq.Workplane().add(path), isFrenet=True)
        return sp.translate((x, y, z0))
    except Exception:
        return cyl_z(x, y, d, z0, z0 + h).cut(cyl_z(x, y, d - 2 * wire, z0 - 1, z0 + h + 1))


def socket_m3(x, y, z_head_bottom, L):
    return U(cyl_z(x, y, 5.5, z_head_bottom, z_head_bottom + 3).cut(cyl_z(x, y, 2.5, z_head_bottom + 1.2, z_head_bottom + 3.1)),
             cyl_z(x, y, 3.0, z_head_bottom - L, z_head_bottom))


def to220(x, y, z0):
    body = box(x - 5, x + 5, y, y + 4.5, z0, z0 + 9)
    tab = box(x - 5, x + 5, y + 3.2, y + 4.5, z0 + 9, z0 + 15.5).cut(cyl_y(x, z0 + 12.5, 3.6, y + 3, y + 5))
    pins = U(*[box(x + dx - 0.4, x + dx + 0.4, y + 1.8, y + 2.6, z0 - 4, z0) for dx in (-2.54, 0, 2.54)])
    return U(body, tab, pins)


def sma_receptacle(x, z, yf):
    """Gold square-flange SMA905 receptacle (12.7 sq flange, 4 holes @9.53, 1/4-36 barrel, Ø3.2 bore)."""
    fl = box(x - 6.35, x + 6.35, yf, yf + 2.0, z - 6.35, z + 6.35)
    h = 9.53 / 2
    for dx in (-h, h):
        for dz in (-h, h):
            fl = fl.cut(cyl_y(x + dx, z + dz, 2.3, yf - 1, yf + 3))
    boss = cyl_y(x, z, 7.5, yf - 1.0, yf)                      # short front boss
    barrel = cyl_y(x, z, 6.35, yf + 2.0, yf + 10.0)
    r = U(fl, boss, barrel)
    return r.cut(cyl_y(x, z, 3.2, yf - 2, yf + 11))             # empty precision bore = fiber type


def sma_receptacle_fwd(x, z, yf):
    """Same gold receptacle, barrel pointing toward the fiber (-Y): flange yf..yf+2, barrel yf-8..yf."""
    fl = box(x - 6.35, x + 6.35, yf, yf + 2.0, z - 6.35, z + 6.35)
    h = 9.53 / 2
    for dx in (-h, h):
        for dz in (-h, h):
            fl = fl.cut(cyl_y(x + dx, z + dz, 2.3, yf - 1, yf + 3))
    r = U(fl, cyl_y(x, z, 6.35, yf - m.SMAF_BARREL_L, yf))
    return r.cut(cyl_y(x, z, 3.2, yf - m.SMAF_BARREL_L - 1, yf + 3))


def clamp_pair(xs, y_front, y_insert_end):
    out = []
    for sx in (-1, 1):
        x = xs + sx * m.CLAMP_DX
        out.append(U(cyl_y(x, AZ, 5.5, y_front + 0.2, y_front + 3.2).cut(cyl_y(x, AZ, 2.5, y_front, y_front + 1.4)),
                     cyl_y(x, AZ, 3.0, y_front + 3.2, y_insert_end)))
    return U(*out)


def m2_screws(x, z, yf):
    h = 9.53 / 2
    out = []
    for dx in (-h, h):
        for dz in (-h, h):
            out.append(U(cyl_y(x + dx, z + dz, 3.8, yf - 1.3, yf), cyl_y(x + dx, z + dz, 2.0, yf, yf + 6)))
    return U(*out)


def sma_plug(x, z, y0):
    nut = cyl_y(x, z, 8.5, y0, y0 + 7).cut(cyl_y(x, z, 6.6, y0 - 1, y0 + 4))
    body = cyl_y(x, z, 6.0, y0 + 7, y0 + 13)
    boot = cyl_y(x, z, 4.5, y0 + 13, y0 + 26)
    return U(nut, body, boot)


def fc_apc_sleeve(x, z, yc):
    sleeve = cyl_y(x, z, 9.0, yc - 6, yc + 6)
    return sleeve


def fc_connector(x, z, y0, y1):
    return U(cyl_y(x, z, 8.0, y0, y0 + 9) if y1 > y0 else cyl_y(x, z, 8.0, y0 - 9, y0),
             cyl_y(x, z, 4.5, min(y0, y1), max(y0, y1)))


def butterfly14(x0, y0, z0):
    """14-pin butterfly (datasheet: 29.97 long over the mounting tabs, 12.7 wide, 8.17 tall, 2.54 mm pin pitch).
    x0 = left tab end; body 20.8 long centred; 7 pins out each long side; fiber boot on +X."""
    bx0 = x0 + (29.97 - 20.8) / 2
    body = box(bx0, bx0 + 20.8, y0, y0 + 12.7, z0, z0 + 8.17)
    tabs = box(x0, x0 + 29.97, y0 + 2.5, y0 + 10.2, z0, z0 + 1.0).cut(U(cyl_z(x0 + 2.0, y0 + 6.35, 2.6, z0 - 1, z0 + 2),
                                                                        cyl_z(x0 + 27.97, y0 + 6.35, 2.6, z0 - 1, z0 + 2)))
    pins = U(*[box(bx0 + 2.78 + k * 2.54 - 0.25, bx0 + 2.78 + k * 2.54 + 0.25, yy, yy + 6, z0 + 2.2, z0 + 2.6)
               for k in range(7) for yy in (y0 - 6, y0 + 12.7)])
    nose = cq.Workplane("YZ", origin=(bx0 + 20.8, 0, 0)).center(y0 + 6.35, z0 + 4.5).circle(2.9).extrude(5)
    boot = cq.Workplane("YZ", origin=(bx0 + 25.8, 0, 0)).center(y0 + 6.35, z0 + 4.5).circle(1.6).extrude(14)
    return U(body, tabs, pins, nose, boot)


def dc_jack(x, z, y_wall_out):
    return U(cyl_y(x, z, 11.0, y_wall_out, y_wall_out + 2.5),                    # hex nut (round approx.)
             cyl_y(x, z, 7.8, y_wall_out - 14, y_wall_out + 3),
             box(x - 2, x + 2, y_wall_out - 20, y_wall_out - 14, z - 4, z + 4))


# ---------------- positions (Rev 1.1 screw-in ports) ----------------
FB = m.FLANGE_BACK_Y                                         # 5.0 = wall inside face = gold flange back
PW = m.PORT_WALL
P = []


def add(i, n, g, c, s, carriage=False):
    P.append(dict(id=i, name=n, group=g, color=c, shape=s, carriage=carriage))


S_UVB = m.board_s(m.UVB_STACK_M, m.UV_STAR_T, 'uvb')
S_425 = m.board_s(m.LED425_STACK_M, m.LED_STAR_T, '425')
s1 = m.led_module_span(m.UV_STAR_T, m.UV_HS_L, m.FACE_POCKET + S_UVB)
s2 = m.led_module_span(m.LED_STAR_T, m.HS_L, m.FACE_POCKET + S_425)
yuvb, y425 = FB + S_UVB, FB + S_425                                   # board front faces
yd1, yd2 = s1[1] + 4, s2[1] + 4
ox, oy = m.drv_origin(); xc, yc = m.coil_center(); zt = m.COIL_TRAY_Z
sx, sy = m.W - m.T - 40, m.Y_A0 + 35
FL = m.FLOOR


def gold_port(x):
    """gold receptacle (measured): 12.8 flange in the wall pocket (y PW..FB), 7 mm thread out through the wall,
    Ø4.58 rear neck into the LED module socket, through-bore"""
    hs = m.SMAF_SQ / 2
    fl = box(x - hs, x + hs, PW, FB, AZ - hs, AZ + hs).union(cyl_y(x, AZ, m.SMAF_NECK_D, FB, FB + m.SMAF_NECK_L))
    h = 9.0 / 2
    for dx in (-h, h):
        for dz in (-h, h):
            fl = fl.cut(cyl_y(x + dx, AZ + dz, 2.3, PW - 1, FB + 1))
    return U(fl, cyl_y(x, AZ, 6.35, PW - m.SMAF_BARREL_L, PW)).cut(cyl_y(x, AZ, 3.2, PW - m.SMAF_BARREL_L - 1, FB + m.SMAF_NECK_L + 1))


def m2_front(x, L):
    """4 x M2 x L self-tapping screws from the front, through the flange into the module face"""
    h = 9.0 / 2
    return U(*[U(cyl_y(x + dx, AZ + dz, 3.8, PW - 1.4, PW), cyl_y(x + dx, AZ + dz, 2.0, PW, PW + L))
               for dx in (-h, h) for dz in (-h, h)])


def m2_inside(x):
    h = 9.53 / 2
    return U(*[U(cyl_y(x + dx, AZ + dz, 3.8, FB, FB + 1.3), cyl_y(x + dx, AZ + dz, 2.0, FB - 4.4, FB))
               for dx in (-h, h) for dz in (-h, h)])


def bulkhead(x):
    """SMA905 female-female bulkhead adapter: hex flange outside, threaded body through the D-hole, nut inside."""
    hexf = cq.Workplane("XZ", origin=(0, 0, 0)).center(x, AZ).polygon(6, 11.0).extrude(2.5)      # y 0 .. -2.5
    body = cyl_y(x, AZ, 6.35, -9.0, m.T + 7.5).cut(box(x - 5, x + 5, -10, m.T + 8, AZ + 5.97 - 6.35 / 2, AZ + 5))
    nut = cq.Workplane("XZ", origin=(0, -m.T, 0)).center(x, AZ).polygon(6, 9.5).extrude(-2.4)    # y 5 .. 7.4
    return U(hexf, body, nut).cut(cyl_y(x, AZ, 3.2, -10, m.T + 9))


def sma_fc_adapter(x):
    """generic SMA905-to-FC hybrid adapter (silver): SMA thread out (tip at the same plane as ports 1/2),
    Ø11 body through the wall, M8 FC thread inside"""
    y0 = PW - m.SMAF_BARREL_L                                   # -3.5, same probe plane as ports 1 and 2
    r = U(cyl_y(x, AZ, 6.35, y0, 3.0), cyl_y(x, AZ, 11.0, 3.0, 15.0), cyl_y(x, AZ, 8.0, 15.0, 21.5))
    r = r.cut(box(x - 0.6, x + 0.6, 17.0, 22, AZ + 2.5, AZ + 5))  # FC key slot
    return r.cut(cyl_y(x, AZ, 3.2, y0 - 1, 21))


def fc_apc_plug(x):
    """laser pigtail FC/APC connector screwed onto the adapter, then boot and Ø0.9 pigtail to the partition"""
    return U(cyl_y(x, AZ, 9.6, 16.0, 26.0), cyl_y(x, AZ, 6.0, 26.0, 36.0), cyl_y(x, AZ, 3.4, 36.0, 52.0))


def wire_path(xs, yb, star_d, y_out, y_drv, side, dx):
    """Visual LED wire (Rev 1.15): pad in front of the board -> sideways past the board edge -> out the LEFT side
    slot (behind the box front wall) -> back along the outside of the module -> down to the driver."""
    r = 0.8                                               # Rev 1.28: 22-24 AWG silicone, Ø1.6 (review)
    red = side > 0
    xp = xs + side * (star_d / 2 - 1.8)
    yp = yb - 1.6                                         # in front of the board, in the solder pocket
    ye = max(yp, m.T + 1.9)                               # behind the front wall (slot starts at T + 0.5)
    xb = xs - star_d / 2 - 1.5                            # past the board edge
    zw = AZ + (6.5 if red else 1.5)                       # red runs above black (and over the LED)
    xo = xs - m.MOD_W / 2 - (2.5 if red else 5.6)
    yr = y_drv + 4
    zd = m.TOP_BASE + (9.8 if red else 6.8)          # clear the 5 mm guide rail
    xe = xs - 12.0
    return U(box(xp - r, xp + r, yp - r, yp + r, AZ - r, zw + r),
             box(min(xp, xb) - r, max(xp, xb) + r, yp - r, yp + r, zw - r, zw + r),
             box(xb - r, xb + r, min(yp, ye) - r, max(yp, ye) + r, zw - r, zw + r),
             box(xo - r, xb + r, ye - r, ye + r, zw - r, zw + r),
             box(xo - r, xo + r, ye - r, yr + r, zw - r, zw + r),
             box(xo - r, xo + r, yr - r, yr + r, zd - r, zw + r),
             box(xo - r, xe + r, yr - r, yr + r, zd - r, zd + r))


def zip_tie(xs, y_out):
    """tie loop around the bridge bar and the wire pair"""
    t, y0, y1 = 0.8, y_out + 1.6, y_out + 2.9
    zb, zt = m.TOP_BASE + 0.25, m.TOP_BASE + m.TIE_BAR_Z1 + 0.1
    return U(box(xs - 4.0, xs + 4.0, y0, y1, zb, zb + t), box(xs - 4.0, xs + 4.0, y0, y1, zt, zt + t),
             box(xs - 4.0, xs - 4.0 + t, y0, y1, zb, zt + t), box(xs + 4.0 - t, xs + 4.0, y0, y1, zb, zt + t))

def probe_at(x):
    """Avantes probe SMA905 plug screwed on the port: nut over the barrel, body, boot, cable out to the front."""
    tip = PW - m.SMAF_BARREL_L                                  # outer end of the barrel
    nut = cyl_y(x, AZ, 8.5, tip - 1.0, PW - 0.4).cut(cyl_y(x, AZ, 6.45, tip - 2, PW))       # threaded onto the barrel
    ferrule = cyl_y(x, AZ, 3.1, tip - 1.0, m.FLANGE_BACK_Y - 0.02)                    # tip at the flange back plane
    return U(nut, ferrule, cyl_y(x, AZ, 6.0, -18, tip - 1.0), cyl_y(x, AZ, 4.5, -32, -18), cyl_y(x, AZ, 5.0, -75, -32))


add('A1', 'Enclosure (one piece, 3 screw-in ports)', 'enclosure', '#c9ccd3', m.make_box())
add('A2', 'Lid (one piece)', 'lid', '#d7dae0', m.make_full_lid())
add('PRB', 'Avantes reflection probe, screwed onto a port', 'probe', '#3a6ea5', probe_at(ST[1]), carriage=True)
import make_print_plates as _pp
# port 1 — UVB
add('SMA1', 'Gold SMA905 receptacle, UVB port', 'st1', '#d4a017', gold_port(ST[0]))
add('M2F1', 'M2 × 4 self-tapping screws (×4)', 'st1', '#5a5a5a', m2_front(ST[0], 4.0))
add('M1', 'UVB LED module', 'st1', '#6a3fb5', m.make_module_uvb())
add('UVBB', 'UVB aluminium board, Ø15.6 (measured)', 'st1', '#f1f1f1', board16(ST[0], AZ, yuvb))
pk, dm = pkg3535(ST[0], AZ, yuvb)
add('UVBL', 'UVB LED 3535 + quartz dome (290–300 nm)', 'st1', '#e9e2c9', pk.union(dm))
add('TP1', 'Thermal tape 16 mm', 'st1', '#9ad0c2', disc_y(ST[0], AZ, 15, yuvb + 1.5, yuvb + 1.8))
add('HS1', 'Aluminium heatsink 20 × 20 × 6', 'st1', '#b8c0ca', finned_hs(ST[0], AZ, yuvb + 1.8, m.UV_HS, m.UV_HS_L, fins=5, base_t=2.0))
add('PP1', 'Printed push plate 20 × 20 × 2 (the grub presses here)', 'st1', '#3d3d3d', box(ST[0] - m.UV_HS / 2, ST[0] + m.UV_HS / 2, yuvb + 1.8 + m.UV_HS_L, yuvb + 1.8 + m.UV_HS_L + m.PUSH_PLATE_T, AZ - m.UV_HS / 2, AZ + m.UV_HS / 2))
add('GRB1', 'M3 grub screw (clamps stack forward)', 'st1', '#555555', cyl_y(ST[0], AZ, 3, s1[1] - m.MOD_TAB + 0.1, s1[1] - 0.2))
add('DRV1', 'LM317 constant-current board (24 Ω)', 'st1', '#2e7d32',
    U(box(ST[0] - 12, ST[0] + 12, yd1 + 1, yd1 + 39, m.TOP_BASE + 0.2, m.TOP_BASE + 1.8),
      to220(ST[0] - 4, yd1 + 14, m.TOP_BASE + 1.8 + 4), cyl_x(yd1 + 28, m.TOP_BASE + 3.2, 2.4, ST[0] + 1, ST[0] + 8)))
# port 2 — 425 nm
add('SMA2', 'Gold SMA905 receptacle, 425 nm port', 'st2', '#d4a017', gold_port(ST[1]))
add('M2F2', 'M2 × 6 self-tapping screws (×4)', 'st2', '#5a5a5a', m2_front(ST[1], 6.0))
add('M2M', '425 nm LED module', 'st2', '#2a6fdb', m.make_module_425())
add('STAR', 'Hex star MCPCB, Ø19.25 × 1.5 (measured)', 'st2', '#1d1d1f', star20(ST[1], AZ, y425))
eb, ed = emitter3w(ST[1], AZ, y425)
add('LED2', 'JH-3V14G45-T2B-M425 emitter + dome', 'st2', '#efe9da', eb.union(ed))

for _xs, _yb, _d, _span, _yd, _st in ((ST[0], yuvb, m.UV_STAR_D, s1, yd1, 'st1'), (ST[1], y425, m.LED_STAR_D, s2, yd2, 'st2')):
    add('WR' + _st[-1], 'LED wire + (red)', _st, '#d62828',
        wire_path(_xs, _yb, _d, _span[1], _yd, +1, +1.8))
    add('WK' + _st[-1], 'LED wire − (black)', _st, '#1b1b1b', wire_path(_xs, _yb, _d, _span[1], _yd, -1, -1.8))
add('TP2', 'Thermal tape 20 mm', 'st2', '#9ad0c2', disc_y(ST[1], AZ, 19, y425 + 1.5, y425 + 1.8))
add('HS2', 'Aluminium heatsink 25 × 25 × 10', 'st2', '#b8c0ca', finned_hs(ST[1], AZ, y425 + 1.8, m.HS, m.HS_L, fins=7, base_t=2.5))
add('PP2', 'Printed push plate 25 × 25 × 2 (the grub presses here)', 'st2', '#3d3d3d', box(ST[1] - m.HS / 2, ST[1] + m.HS / 2, y425 + 1.8 + m.HS_L, y425 + 1.8 + m.HS_L + m.PUSH_PLATE_T, AZ - m.HS / 2, AZ + m.HS / 2))
add('GRB2', 'M3 grub screw (clamps stack forward)', 'st2', '#555555', cyl_y(ST[1], AZ, 3, s2[1] - m.MOD_TAB + 0.1, s2[1] - 0.2))
add('DRV2', 'Mean Well LDD-700H (31.8 × 20.3 × 12.2)', 'st2', '#202020',
    U(box(ST[1] - 10.15, ST[1] + 10.15, yd2 + 0.6, yd2 + 32.4, m.TOP_BASE + 2, m.TOP_BASE + 14.2),
      *[box(ST[1] + sx_ * 8.9 - 0.3, ST[1] + sx_ * 8.9 + 0.3, yd2 + 4 + k * 8, yd2 + 4.6 + k * 8, m.TOP_BASE, m.TOP_BASE + 2.1)
        for sx_ in (-1, 1) for k in range(3)]))
# port 3 — laser
add('BH3', 'SMA905 → FC hybrid adapter (silver)', 'st3', '#c8ccd2', sma_fc_adapter(ST[2]))
add('PLG', 'Laser pigtail FC/APC connector (inside)', 'st3', '#3b82f6', fc_apc_plug(ST[2]))
add('M3G', 'Laser port: adapter clamp + fiber guide', 'st3', '#c0392b', m.make_cord_guide())
_tg = m.AXIS_Z + m.P3_BORE / 2 + 2.0 + m.INS_DEPTH
add('GRB3', 'M3 × 12 grub screws (×2) in inserts, clamp the adapter', 'st3', '#555555',
    U(*[cyl_z(ST[2], yg, 3.0, m.AXIS_Z + m.P3_BORE / 2 - 1.2, _tg - 0.5) for yg in m.P3_GRUB_Y]))
add('CRD', 'Laser SM pigtail Ø0.9, white jacket (straight run to the partition)', 'st3', '#f1f1f1', cyl_y(ST[2], AZ, 0.9, 52.0, m.D + 2))

# rear bay — laser
add('A6', 'Fiber coil tray', 'rear', '#e8833a', m.make_coil_tray())
coil = []
for r, zz in ((43.7, zt + 2.2), (46.9, zt + 2.2), (43.7, zt + 5.4), (46.9, zt + 5.4)):
    coil.append(cq.Workplane("XY", origin=(0, 0, zz)).center(xc, yc).circle(r + 1.5).circle(r - 1.5).extrude(3))
add('COIL', 'Laser SM pigtail, coiled (R ≈ 45 mm, needs ≥ 20)', 'rear', '#f1f1f1', U(*coil))
# Rev 1.16: USB-RS485 adapter as in Alejandro's photo (grey/yellow body, DB9 shell, black hood, green 5-screw
# terminal block). Total ~92 x 33 x 20 (tape) — split per the ATEN-style DB9 + terminal adapter layout.
_rx, _r0, _r1, _rz = m.RS485_X, m.RS485_Y0 + 2, m.RS485_Y0 + 94, m.FLOOR
_rb0 = _r1 - 56
add('RS485', 'USB–RS485 adapter body (grey), USB end toward the back', 'rear', '#5b6270',
    box(_rx - 16.5, _rx + 16.5, _rb0, _r1, _rz, _rz + 18).edges("|Y").fillet(4.0))
add('RSY', 'USB–RS485 adapter, yellow grip', 'rear', '#f2c200', box(_rx - 7, _rx + 7, _rb0 + 10, _rb0 + 46, _rz + 18, _rz + 18.8))
add('RSD', 'DB9 connector shell (metal)', 'rear', '#c8ccd2', box(_rx - 15.5, _rx + 15.5, _rb0 - 8, _rb0, _rz + 3, _rz + 15))
add('RSG', 'Green 5-screw terminal block (RS-485 wires to the driver)', 'rear', '#2e9e5b',
    box(_rx - 16.5, _rx + 16.5, _r0, _rb0 - 8, _rz + 1, _rz + 15).cut(U(*[cyl_z(_rx - 14 + k * 7, _r0 + 9, 4.0, _rz + 12, _rz + 16) for k in range(5)])))
add('USB', 'USB cable (out the back notch)', 'rear', '#d9dde3', cyl_y(_rx, _rz + 9, 5.0, _r1, m.Y_A1 + 6))
# Rev 1.16: laser driver as in the photos: red aluminium base plate, green PCB, 2 black ZIF strips with the gold
# butterfly laser between them, a few ICs, white RS-485 lead, 5 V power lead.
add('LDF', 'Laser driver red base plate (118 × 86, tape)', 'rear', '#c0392b',
    box(ox, ox + m.DRV_BOARD[0], oy, oy + m.DRV_BOARD[1], FL + 5, FL + 8))
# Rev 1.17: driver layout read from Alejandro's top photo of the board, scaled to the 118 x 86 frame (tape).
# Photo is portrait: px = mm from the photo's left edge (0..86), py = mm from the photo's top (0..118).
# In the box the board is turned 90 deg clockwise (ZIF end on the left, as in the tape photo):
#   box x = ox + 118 - py,  box y = oy + 86 - px.
_BL, _BW = m.DRV_BOARD
def _pr(px0, px1, py0, py1, z0, z1):
    return box(ox + _BL - py1, ox + _BL - py0, oy + _BW - px1, oy + _BW - px0, z0, z1)
_zp = FL + 10.1                                                       # top of the green PCB
add('LDB', 'LD-DRV-2601 driver PCB (green)', 'rear', '#1f7a3a',
    box(ox + 2.5, ox + _BL - 2.5, oy + 2.5, oy + _BW - 2.5, FL + 8.5, _zp).cut(_pr(26, 46, 78, 119, FL + 8, _zp + 1)).cut(_pr(34, 42, 60, 80, FL + 8, _zp + 1)).cut(U(*[cyl_z(x_, y_, 4.6, FL + 8, _zp + 1) for x_ in (ox + 4, ox + _BL - 4) for y_ in (oy + 4, oy + _BW - 4)])))
add('LTP', 'Red thermal pad under the laser (with the fiber channel)', 'rear', '#c8503c',
    U(_pr(27, 45, 80, 117, FL + 8, FL + 9.6), _pr(35, 41, 62, 80, FL + 8, FL + 9.6)))
add('ZIF', 'Butterfly ZIF sockets (2 black strips, 7 pins each)', 'rear', '#1b1b1b',
    U(_pr(9, 24, 75, 120, _zp, _zp + 9), _pr(46, 63, 75, 120, _zp, _zp + 9)))
_lcx, _lcy = ox + _BL - 98.5, oy + _BW - 36.0                       # laser centre over the red pad
add('LAS', 'BFLD-1392-10SM-FA butterfly laser (14-pin, 29.97 × 12.7 × 8.17)', 'rear', '#d9b44a',
    butterfly14(_lcx - 29.97 / 2, _lcy - 6.35, FL + 9.6))
add('LLB', 'Laser label', 'rear', '#f4f1e8', box(_lcx - 8, _lcx + 6, _lcy - 4.5, _lcy + 4.5, FL + 9.6 + 8.17, FL + 9.6 + 8.37))
add('LDC', 'Driver chips, inductors and connectors (from the photo)', 'rear', '#111111',
    U(_pr(47, 56, 17, 26, _zp, _zp + 1.6), _pr(49, 57, 40, 50, _zp, _zp + 1.6),          # 2 QFP chips
      _pr(27, 36, 33, 39, _zp, _zp + 1.6), _pr(19, 27, 56, 62, _zp, _zp + 1.6),          # SOIC chips
      _pr(39, 46, 33, 42, _zp, _zp + 4.5), _pr(59, 66, 52, 60, _zp, _zp + 4.5),          # "100" inductors
      _pr(4, 12, 41, 52, _zp, _zp + 3.0)))                                               # regulator
add('LDT', 'Tantalum capacitors (yellow)', 'rear', '#e8b923', U(_pr(72, 80, 39, 45, _zp, _zp + 2.2), _pr(72, 80, 69, 75, _zp, _zp + 2.2)))
add('LDW', 'White connectors (RS-485 / I/O)', 'rear', '#f2f2f2', U(_pr(30, 37, 3, 7.5, _zp, _zp + 5), _pr(42, 52, 3, 7.5, _zp, _zp + 5)))
add('LDP', '5 V power terminal (green, 2 screws)', 'rear', '#2e9e5b', _pr(69, 77.5, -3, 5, _zp, _zp + 9))
add('LDS', 'Board corner screws (×4)', 'rear', '#c8ccd2',
    U(*[cyl_z(x_, y_, 4.5, FL + 8, _zp + 2.0) for x_ in (ox + 4, ox + _BL - 4) for y_ in (oy + 4, oy + _BW - 4)]))
PZ = AZ; YO = m.Y_A1; YI = m.Y_A1 - m.T
pn = m.PANEL
# internal wiring (visual): switch -> partition pass-throughs -> drivers ; fuse/posts chain
def wire(pts, d=1.6):
    w = None
    for a_, b_ in zip(pts[:-1], pts[1:]):
        a_ = np.array(a_, float); b_ = np.array(b_, float); L = np.linalg.norm(b_ - a_)
        if L < 0.1: continue
        seg = cq.Workplane().add(cq.Solid.makeCylinder(d / 2, L, cq.Vector(*a_), cq.Vector(*((b_ - a_) / L))))
        w = seg if w is None else w.union(seg)
    return w
zw = FL + 3
# Rev 1.14: LED cables leave through the back slots (visual)
add('CB1', 'UVB LED cable to the bench supply (out the back slot)', 'st1', '#a855f7',
    wire([(ST[0], D - m.T - 3, PZ), (ST[0], m.Y_A0 + 8, PZ), (pn['uvb'], m.Y_A0 + 8, PZ), (pn['uvb'], YO + 15, PZ)], 3.0))
add('CB2', '425 nm LED cable to the bench supply (out the back slot)', 'st2', '#5b4bff',
    wire([(ST[1], D - m.T - 3, PZ + 6), (ST[1], m.Y_A0 + 3, PZ + 6), (pn['led425'], m.Y_A0 + 3, PZ + 6), (pn['led425'], YI - 8, PZ + 6), (pn['led425'], YI - 3, PZ), (pn['led425'], YO + 15, PZ)], 3.0))

meta = dict(ST=ST, AZ=AZ, D=D, W=m.W, H=m.H, Y_A0=m.Y_A0, Y_A1=m.Y_A1, PW=PW, FB=FB, BL=m.SMAF_BARREL_L,
            u0=yuvb, l0=y425, ox=ox, oy=oy, xc=xc, yc=yc, zt=zt, sx=sx, sy=sy, FLOOR=FL, coilR=46.8,
            laser=[ox + 65 + 12, oy + 15.65 + 6.35, FL + 15.1])
out = dict(parts=[], meta=meta)
for p in P:
    v, i = mesh(p['shape'], *({'SPR': (0.4, 1.2), 'A2': (0.5, 0.6), 'A1': (0.4, 0.5)}.get(p['id'], (0.12, 0.3))))
    d = {k: p[k] for k in ('id', 'name', 'group', 'color', 'carriage')}
    bb = p['shape'].val().BoundingBox()
    d['size'] = [round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1)]
    d['c'] = [round(bb.center.x, 2), round(bb.center.y, 2), round(bb.center.z, 2)]
    d['v'] = v; d['i'] = i
    out['parts'].append(d)
json.dump(out, open('/home/claude/site/meshes.json', 'w'))
print('parts', len(P))
