"""Generates the A3 drawing set (PDF) for the 3-source selector box."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path
from matplotlib.patches import PathPatch, Rectangle, FancyBboxPatch
from matplotlib.backends.backend_pdf import PdfPages
import cadquery as cq
import source_selector_box as m
import hlr

A3W, A3H = 420.0, 297.0
PT = 72 / 25.4          # points per mm
LW_VIS, LW_HID, LW_THIN = 0.5 * PT, 0.25 * PT, 0.18 * PT
DIMC = '#1a1a1a'
TXT = 7.2               # dim text (pt)
DATE, REV = '2026-12-13', '0.2'
TOTAL_SHEETS = 9


def fmt(v):
    v = round(v, 2)
    return ('%g' % v)


class Sheet:
    def __init__(self, pdf, num, title, partno, scale_txt, material='PETG or ASA, black', mass=''):
        self.pdf = pdf
        self.fig = plt.figure(figsize=(A3W / 25.4, A3H / 25.4))
        ax = self.fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, A3W); ax.set_ylim(0, A3H); ax.axis('off')
        self.ax = ax
        self.num, self.title, self.partno, self.scale_txt, self.material, self.mass = num, title, partno, scale_txt, material, mass
        self._frame()

    # ---------- frame & title block ----------
    def _frame(self):
        a = self.ax
        a.add_patch(Rectangle((10, 10), A3W - 20, A3H - 20, fill=False, lw=0.7 * PT, ec='k'))
        for i in range(8):  # zone marks
            x = 10 + (A3W - 20) * (i + 0.5) / 8
            a.text(x, 6.5, str(i + 1), ha='center', va='center', fontsize=6)
            a.text(x, A3H - 6.5, str(i + 1), ha='center', va='center', fontsize=6)
        for j, L in enumerate('DCBA'):
            y = 10 + (A3H - 20) * (j + 0.5) / 4
            a.text(6.5, y, L, ha='center', va='center', fontsize=6); a.text(A3W - 6.5, y, L, ha='center', va='center', fontsize=6)
        # title block 190 x 46
        x0, y0, w, h = A3W - 10 - 190, 10, 190, 46
        a.add_patch(Rectangle((x0, y0), w, h, fill=True, fc='white', ec='k', lw=0.5 * PT, zorder=5))
        rows = [y0 + 46, y0 + 34, y0 + 24, y0 + 14, y0 + 6, y0]
        for y in rows[1:-1]:
            a.plot([x0, x0 + w], [y, y], 'k', lw=LW_THIN, zorder=6)
        for xx, (ya, yb) in [(x0 + 110, (y0 + 6, y0 + 34)), (x0 + 150, (y0 + 6, y0 + 34)), (x0 + 55, (y0 + 14, y0 + 24)),
                             (x0 + 29, (y0 + 6, y0 + 14)), (x0 + 56, (y0 + 6, y0 + 14)), (x0 + 83, (y0 + 6, y0 + 14))]:
            a.plot([xx, xx], [ya, yb], 'k', lw=LW_THIN, zorder=6)
        T = lambda x, y, s, fs=6.5, w='normal', ha='left': a.text(x, y, s, fontsize=fs, fontweight=w, ha=ha, va='center', zorder=7)
        T(x0 + 3, y0 + 42.5, 'COLORADO SCHOOL OF MINES  ·  STAERZ LAB', 6.5, 'bold')
        T(x0 + 3, y0 + 37.5, 'RoSCOPE CO₂  ·  3-SOURCE SELECTOR BOX FOR AVANTES SMA905 REFLECTION PROBE', 6)
        T(x0 + 3, y0 + 31.5, 'TITLE', 5); T(x0 + 3, y0 + 28, self.title, 9, 'bold')
        T(x0 + 113, y0 + 31.5, 'PART NO.', 5); T(x0 + 113, y0 + 28, self.partno, 9, 'bold')
        T(x0 + 153, y0 + 31.5, 'REV', 5); T(x0 + 153, y0 + 28, REV, 9, 'bold')
        T(x0 + 3, y0 + 21.5, 'MATERIAL', 5); T(x0 + 3, y0 + 17.5, self.material, 6.5)
        T(x0 + 58, y0 + 21.5, 'UNITS / TOLERANCE', 5); T(x0 + 58, y0 + 17.5, 'mm  ·  ±0.2 unless noted', 6.5)
        T(x0 + 113, y0 + 21.5, 'SCALE', 5); T(x0 + 113, y0 + 17.5, self.scale_txt, 8, 'bold')
        T(x0 + 153, y0 + 21.5, 'SHEET', 5); T(x0 + 153, y0 + 17.5, f'{self.num} OF {TOTAL_SHEETS}', 8, 'bold')
        T(x0 + 3, y0 + 11.5, 'DESIGNED / DRAWN', 4.6); T(x0 + 3, y0 + 8, 'A. Garcia', 6)
        T(x0 + 31, y0 + 11.5, 'CHECKED', 4.6); T(x0 + 31, y0 + 8, '—', 6)
        T(x0 + 58, y0 + 11.5, 'APPROVED (PI)', 4.6)
        T(x0 + 85, y0 + 11.5, 'DATE', 4.6); T(x0 + 85, y0 + 8, DATE, 6)
        T(x0 + 113, y0 + 10, 'PROJECTION', 5); self._third_angle(x0 + 133, y0 + 10)
        T(x0 + 153, y0 + 10, self.mass, 6)
        self.ax.text(14, 13.5, '© 2026 Colorado School of Mines — Staerz Lab. All rights reserved. No license granted to copy, modify or manufacture without written permission.', fontsize=5.5, va='center')
        T(x0 + 3, y0 + 3, 'STATUS: PRELIMINARY — dimensions marked * must be verified with calipers before printing', 5.5, 'bold')

    def _third_angle(self, x, y):
        a = self.ax
        a.add_patch(Rectangle((x - 4, y - 2), 0.01, 4, fill=False, lw=LW_THIN, zorder=7))
        a.plot([x - 6, x - 2, x - 2, x - 6, x - 6], [y - 1.2, y - 2, y + 2, y + 1.2, y - 1.2], 'k', lw=LW_THIN, zorder=7)
        circ = plt.Circle((x + 3, y), 2, fill=False, lw=LW_THIN, zorder=7); a.add_patch(circ)
        a.add_patch(plt.Circle((x + 3, y), 0.9, fill=False, lw=LW_THIN, zorder=7))
        a.text(x + 7, y, '3rd', fontsize=5, va='center', zorder=7)

    def save(self):
        self.pdf.savefig(self.fig); plt.close(self.fig)

    # ---------- views ----------
    def view(self, shape, name, ox, oy, s, label=None, hidden=True, lw=None, center=None, lab_off=9):
        vis, hid = hlr.project(shape, name)
        if center is None: center = (name == 'iso')
        if center:
            P = np.array([q for l in vis for q in l])
            ox = ox - s * (P[:, 0].min() + P[:, 0].max()) / 2; oy = oy - s * (P[:, 1].min() + P[:, 1].max()) / 2
        V = View(self, ox, oy, s)
        if hidden:
            for l in hid:
                p = np.array(l); self.ax.plot(ox + s * p[:, 0], oy + s * p[:, 1], color='#555', lw=LW_HID, ls=(0, (3, 1.6)))
        for l in vis:
            p = np.array(l); self.ax.plot(ox + s * p[:, 0], oy + s * p[:, 1], 'k', lw=lw or LW_VIS, solid_capstyle='round')
        if label:
            P = np.array([q for l in vis for q in l])
            cx = ox + s * (P[:, 0].min() + P[:, 0].max()) / 2
            self.ax.text(cx, oy + s * P[:, 1].min() - lab_off, label, ha='center', va='top', fontsize=8, fontweight='bold')
        return V

    def section(self, shape, plane_x, ox, oy, s, label):
        """Section at X = plane_x, material with X <= plane_x kept, viewed from +X (right view)."""
        bb = shape.val().BoundingBox()
        keep = cq.Workplane('XY').box(plane_x - bb.xmin + 1, bb.ylen + 20, bb.zlen + 20, centered=False) \
            .translate((bb.xmin - 1, bb.ymin - 10, bb.zmin - 10))
        half = shape.intersect(keep)
        V = self.view(half, 'right', ox, oy, s, hidden=False)
        for f in half.faces().vals():
            if f.geomType() != 'PLANE': continue
            c = f.Center(); n = f.normalAt()
            if abs(c.x - plane_x) < 1e-3 and n.x > 0.99:
                verts, codes = [], []
                for k, w in enumerate([f.outerWire()] + f.innerWires()):
                    pts = np.array([[w.positionAt(t).y, w.positionAt(t).z] for t in np.linspace(0, 1, 160)])
                    area = 0.5 * np.sum(pts[:-1, 0] * pts[1:, 1] - pts[1:, 0] * pts[:-1, 1])
                    if (k == 0 and area < 0) or (k > 0 and area > 0): pts = pts[::-1]
                    pts = np.c_[ox + s * pts[:, 0], oy + s * pts[:, 1]]
                    verts += list(pts) + [pts[0]]; codes += [Path.MOVETO] + [Path.LINETO] * (len(pts) - 1) + [Path.CLOSEPOLY]
                self.ax.add_patch(PathPatch(Path(verts, codes), fc='#e8e8e8', ec='none', hatch='////', lw=0, zorder=0.5))
        return V

    def text(self, x, y, s, fs=7, **k):
        self.ax.text(x, y, s, fontsize=fs, **k)

    def notes(self, x, y, title, lines, fs=6.6, lh=4.3):
        self.ax.text(x, y, title, fontsize=8, fontweight='bold', va='top')
        for i, l in enumerate(lines):
            self.ax.text(x, y - 6 - i * lh, l, fontsize=fs, va='top')

    def table(self, x, y, cols, widths, rows, rh=5.2, fs=6.3):
        a = self.ax; W = sum(widths)
        a.add_patch(Rectangle((x, y - rh * (len(rows) + 1)), W, rh * (len(rows) + 1), fill=False, lw=LW_THIN * 2))
        cx = x
        for c, w in zip(cols, widths):
            a.text(cx + 1.5, y - rh / 2, c, fontsize=fs, fontweight='bold', va='center'); cx += w
        for i, r in enumerate(rows):
            yy = y - rh * (i + 1)
            a.plot([x, x + W], [yy, yy], 'k', lw=LW_THIN)
            cx = x
            for c, w in zip(r, widths):
                a.text(cx + 1.5, yy - rh / 2, c, fontsize=fs, va='center'); cx += w
        cx = x
        for w in widths[:-1]:
            cx += w; a.plot([cx, cx], [y, y - rh * (len(rows) + 1)], 'k', lw=LW_THIN)


class View:
    def __init__(self, sh, ox, oy, s):
        self.sh, self.ox, self.oy, self.s, self.ax = sh, ox, oy, s, sh.ax

    def P(self, u, v):
        return self.ox + self.s * u, self.oy + self.s * v

    def _arrow(self, a, b):
        self.ax.annotate('', xy=b, xytext=a, arrowprops=dict(arrowstyle='<|-|>,head_length=0.35,head_width=0.12',
                                                             lw=LW_THIN, color=DIMC, shrinkA=0, shrinkB=0))

    def dh(self, u1, u2, v, off, txt=None, star=False):
        """horizontal dimension between u1,u2 measured at feature height v; dim line offset (sheet mm)"""
        x1, y = self.P(u1, v); x2, _ = self.P(u2, v); yd = y + off
        g = 1.2 * np.sign(off)
        for x in (x1, x2):
            self.ax.plot([x, x], [y + g, yd + 1.5 * np.sign(off)], color=DIMC, lw=LW_THIN)
        self._arrow((x1, yd), (x2, yd))
        t = txt or fmt(abs(u2 - u1)); t += '*' if star else ''
        self.ax.text((x1 + x2) / 2, yd + 0.8, t, ha='center', va='bottom', fontsize=TXT, color=DIMC,
                     bbox=dict(fc='white', ec='none', pad=0.3))

    def dv(self, v1, v2, u, off, txt=None, star=False):
        x, y1 = self.P(u, v1); _, y2 = self.P(u, v2); xd = x + off
        g = 1.2 * np.sign(off)
        for y in (y1, y2):
            self.ax.plot([x + g, xd + 1.5 * np.sign(off)], [y, y], color=DIMC, lw=LW_THIN)
        self._arrow((xd, y1), (xd, y2))
        t = txt or fmt(abs(v2 - v1)); t += '*' if star else ''
        self.ax.text(xd - 0.8, (y1 + y2) / 2, t, ha='center', va='bottom', fontsize=TXT, rotation=90, color=DIMC,
                     bbox=dict(fc='white', ec='none', pad=0.3))

    def lead(self, u, v, dx, dy, txt, star=False):
        x, y = self.P(u, v)
        self.ax.annotate(txt + ('*' if star else ''), xy=(x, y), xytext=(x + dx, y + dy), fontsize=TXT, color=DIMC,
                         ha='left' if dx >= 0 else 'right', va='center',
                         arrowprops=dict(arrowstyle='-|>,head_length=0.35,head_width=0.12', lw=LW_THIN, color=DIMC,
                                         shrinkA=1, shrinkB=0),
                         bbox=dict(fc='white', ec='none', pad=0.3))

    def lead_to(self, u, v, X, Y, txt, star=False):
        x, y = self.P(u, v)
        self.ax.annotate(txt + ('*' if star else ''), xy=(x, y), xytext=(X, Y), fontsize=TXT, color=DIMC,
                         ha='left' if X >= x else 'right', va='center',
                         arrowprops=dict(arrowstyle='-|>,head_length=0.35,head_width=0.12', lw=LW_THIN, color=DIMC, shrinkA=1, shrinkB=0),
                         bbox=dict(fc='white', ec='none', pad=0.3))

    def cl_h(self, u1, u2, v, ext=3):
        (x1, y), (x2, _) = self.P(u1, v), self.P(u2, v)
        self.ax.plot([x1 - ext, x2 + ext], [y, y], color='#2a6ebb', lw=LW_THIN, ls=(0, (8, 2, 1.5, 2)))

    def cl_v(self, v1, v2, u, ext=3):
        (x, y1), (_, y2) = self.P(u, v1), self.P(u, v2)
        self.ax.plot([x, x], [y1 - ext, y2 + ext], color='#2a6ebb', lw=LW_THIN, ls=(0, (8, 2, 1.5, 2)))

    def cut_line(self, v1, v2, u, name):
        (x, y1), (_, y2) = self.P(u, v1), self.P(u, v2)
        self.ax.plot([x, x], [y1 - 4, y2 + 4], color='k', lw=LW_THIN, ls=(0, (10, 2, 2, 2)))
        for yy, d in ((y1 - 4, -1), (y2 + 4, 1)):
            self.ax.plot([x, x], [yy, yy + d * 2.5], 'k', lw=LW_VIS)
            self.ax.annotate('', xy=(x + 6, yy), xytext=(x, yy), arrowprops=dict(arrowstyle='-|>', lw=LW_THIN, color='k'))
            self.ax.text(x + 7.5, yy, name, fontsize=8, fontweight='bold', va='center')


def at_origin(wp):
    bb = wp.val().BoundingBox()
    return wp.translate((-bb.xmin, -bb.ymin, -bb.zmin)), (bb.xmin, bb.ymin, bb.zmin)


# ========================= SHEETS =========================
def sheet_ga(pdf):
    sh = Sheet(pdf, 1, 'GENERAL ARRANGEMENT', 'SSB-000', '1:2 / 1:3', material='See BOM', mass='')
    asm = cq.Workplane('XY').newObject([cq.Compound.makeCompound([p.val() for p in [
        m.make_base(), m.make_rail(), m.make_carriage(), m.make_cart_led(), m.make_cart_flash(), m.make_cart_laser(), m.make_rod()]])])
    # top view of assembly (lid removed) 1:2
    V = sh.view(asm, 'top', 30, 125, 0.5, 'TOP VIEW — LID REMOVED (1:2)', hidden=False, lw=0.35 * PT)
    for i, (xs, nm) in enumerate(zip(m.ST, ['1  LED 420–425 nm', '2  UltraFire 502UV', '3  LASER MODULE'])):
        V.cl_v(-8, 185, xs, 0)
        sh.text(*V.P(xs, 190), nm.split('  ')[0], fs=9, fontweight='bold', ha='center',
                bbox=dict(boxstyle='circle,pad=0.25', fc='white', ec='k', lw=0.4))
    V.cl_h(-5, 175, m.REF_Y)
    V.lead(170, m.REF_Y, 6, 20, 'REF. PLANE  Y = 32 (source faces)')
    V.dh(0, m.ST[0], -14, -6, star=False); V.dh(m.ST[0], m.ST[1], -14, -6); V.dh(m.ST[1], m.ST[2], -14, -6)
    V.lead(m.ST[1] + 16, 18, 52, -12, 'A3 carriage at station 2 (slides 1↔2↔3)')
    # front view 1:2
    V2 = sh.view(asm, 'front', 30, 62, 0.5, 'FRONT VIEW (1:2)', hidden=False, lw=0.35 * PT)
    V2.cl_h(-5, 175, m.AXIS_Z); V2.dv(0, m.AXIS_Z, 170, 5, 'OPT. AXIS 30')
    # iso 1:3
    sh.view(asm, 'iso', 318, 90, 0.24, None, hidden=False, lw=0.3 * PT)
    sh.text(318, 64, 'ISOMETRIC — LID REMOVED (ref.)', fs=7, fontweight='bold', ha='center', va='top')
    # BOM
    bom = [('1', 'SSB-A1', 'Base (enclosure)', '1', 'Printed'), ('2', 'SSB-A2', 'Lid', '1', 'Printed'),
           ('3', 'SSB-A3', 'Carriage (SMA bulkhead holder)', '1', 'Printed'), ('4', 'SSB-J', 'Dovetail rail', '1', 'Printed'),
           ('5', 'SSB-E1', 'LED cartridge', '1', 'Printed'), ('6', 'SSB-E2', 'Flashlight cartridge', '1', 'Printed'),
           ('7', 'SSB-E3', 'Laser cartridge (lens seat empty)', '1', 'Printed'), ('8', 'SSB-F', 'Switch plunger', '1', 'Printed'),
           ('9', 'SSB-P', 'Tolerance coupon (print first)', '1', 'Printed'),
           ('10', 'Amphenol 905-120-5000', 'SMA905 bulkhead adapter', '1', 'Buy'),
           ('11', 'Mean Well LDD-700H', '700 mA CC LED driver', '1', 'Buy'),
           ('12', '5.5×2.1 panel jack', 'DC input jack, M8×1', '1', 'Buy'), ('13', '12 V ≥1 A adapter', '5.5×2.1, center +', '1', 'Buy'),
           ('14', 'Heatsink 25×25×20', 'for 20 mm star + thermal pad', '1', 'Buy'),
           ('15', 'Magnet Ø6×2 N52', 'detents (rail ×3, carriage ×1)', '4', 'Buy'),
           ('16', 'Heat-set insert M3×5.7', 'lid fastening', '4', 'Buy'),
           ('17', 'Screw M3×8 / M3×10', 'rail ×4, cartridges ×6 / lid ×4', '14', 'Buy'),
           ('18', 'Black foam tape, strap', 'slot light seal, flashlight strap', '—', 'Buy')]
    sh.table(225, 275, ['ITEM', 'PART / P/N', 'DESCRIPTION', 'QTY', 'SRC'], [10, 44, 82, 10, 39], bom)
    sh.notes(225, 170, 'GENERAL NOTES', [
        '1. Datums: A = floor top face (Z = 6); B = left outer wall (X = 0); C = front outer wall (Y = 0).',
        '2. Optical axis of all three sources at Z = 30 from the bottom face; stations at X = 35 / 85 / 135.',
        '3. Each source face sits on the reference plane Y = 32; SMA ferrule face at Y = 31 (≈1 mm gap).',
        '4. Lateral alignment target ≤ 0.3 mm (≈ ¼ of the 1.2 mm illumination bundle).',
        '5. Print the tolerance coupon (SSB-P) first and adjust clearance C (0.3 mm) if needed.',
        '6. Laser lens seat (Ø12.8) is intentionally empty in this revision.',
        '7. Dimensions marked * depend on purchased parts; verify with calipers.'])
    sh.table(225, 134, ['REV', 'DESCRIPTION', 'DATE'], [14, 140, 30], [
        ('0.1', 'Initial release: enclosure, carriage, rail, 3 cartridges, plunger, coupon', '2026-12-13'),
        ('0.2', 'Crush ribs (cartridge datum seating), LED vent + light-baffle hood, engraved labels', '2026-12-13')], rh=5.0)
    sh.save()


def sheet_base(pdf):
    sh = Sheet(pdf, 2, 'BASE (ENCLOSURE)', 'SSB-A1', '1:2', mass='≈ 410 g solid')
    b = m.make_base(); s = 0.5
    T = sh.view(b, 'top', 110, 140, s, 'TOP VIEW', lab_off=24)
    F = sh.view(b, 'front', 110, 70, s, 'FRONT VIEW', lab_off=12)
    R = sh.view(b, 'right', 215, 70, s, None)
    sh.text(260, 112, 'RIGHT VIEW', fs=8, fontweight='bold', ha='center')
    K = sh.view(b, 'back', 362, 84, s, None, center=True)
    sh.text(362, 140, 'VIEW B — REAR', fs=8, fontweight='bold', ha='center')  # u = -x
    # top dims
    T.dh(0, m.W, m.D, 7); T.dv(0, m.D, 0, -7)
    for xs in m.ST:
        T.cl_v(m.CART_Y[0] - 3, m.CART_Y[1] + 3, xs, 0)
    T.dh(0, m.ST[0], m.D, 14); T.dh(m.ST[0], m.ST[1], m.D, 14); T.dh(m.ST[1], m.ST[2], m.D, 14)
    T.dv(0, m.CART_Y[0] - m.C, m.W, 8, fmt(m.CART_Y[0] - m.C)); T.dv(m.CART_Y[0] - m.C, m.CART_Y[1] + m.C, m.W, 8)
    T.lead_to(m.ST[2] + 20, 130, 222, 205, f'3× POCKET {fmt(m.CART_W + 2*m.C)} × {fmt(m.CART_Y[1]-m.CART_Y[0]+2*m.C)}, {fmt(m.POCKET)} DP')
    T.lead_to(m.RAIL_SCREW_X[0], m.RAIL_YC, 95, 135, f'4× Ø{m.M3_CLR} THRU, CBORE Ø{m.CB_D} × {m.CB_DEPTH} DP (BOTTOM)')
    T.lead_to(m.ST[0] - 15, 45, 95, 160, f'6× Ø{m.M3_CLR} THRU, CBORE Ø{m.CB_D} × {m.CB_DEPTH} DP (BOTTOM)')
    T.lead_to(m.T + 5, m.D - m.T - 5, 95, 238, f'4× Ø{m.INS_D} × {m.INS_DEPTH} DP (M3 HEAT-SET INSERT)')
    T.dh(m.RAIL_SCREW_X[0], m.RAIL_SCREW_X[1], m.RAIL_YC, -22); T.dh(m.RAIL_SCREW_X[1], m.RAIL_SCREW_X[2], m.RAIL_YC, -22)
    T.dh(m.RAIL_SCREW_X[2], m.RAIL_SCREW_X[3], m.RAIL_YC, -22)
    # front dims
    F.dh(m.SLOT_X[0], m.SLOT_X[1], m.SLOT_Z[1], 9, f'SLOT {fmt(m.SLOT_X[1]-m.SLOT_X[0])}')
    F.dh(0, m.SLOT_X[0], m.SLOT_Z[1], 9)
    F.dv(0, m.SLOT_Z[0], 0, -6); F.dv(m.SLOT_Z[0], m.SLOT_Z[1], 0, -6); F.dv(0, m.H, m.W, 7)
    F.dv(0, m.FLOOR, m.W, 14, f'FLOOR {fmt(m.FLOOR)}')
    # right dims
    R.dh(0, m.T, m.H, 6, f'WALL {fmt(m.T)}'); R.dh(0, m.D, 0, -14)
    R.cl_h(0, m.D, m.AXIS_Z)
    # rear view: u = -x
    for xs in m.ST:
        K.cl_v(m.AXIS_Z - 8, m.AXIS_Z + 8, -xs, 0)
    K.lead_to(-m.ST[0], m.AXIS_Z, 384, 128, f'Ø{m.DC_JACK_D}* (5.5×2.1 JACK)')
    K.lead_to(-m.ST[1], m.AXIS_Z, 360, 119, f'Ø{m.ROD_HOLE_D} (PLUNGER)')
    K.lead_to(-m.ST[2], m.AXIS_Z + 6, 336, 110, f'CABLE NOTCH {fmt(m.CABLE_NOTCH_W)} W, TO Z = {fmt(m.AXIS_Z-6)}')
    K.dv(0, m.AXIS_Z, -m.W, -6)
    K.dh(-m.ST[0], 0, 0, -8); K.dh(-m.ST[1], -m.ST[0], 0, -8); K.dh(-m.ST[2], -m.ST[1], 0, -8)
    sh.view(b, 'iso', 340, 215, 0.36, None, hidden=False, lw=0.3 * PT)
    sh.notes(225, 175, 'NOTES', ['1. Print upright, floor on the bed; 4 perimeters, 25 % gyroid infill.',
                                 '2. Pockets locate the cartridges in X and Y (datum for optics).',
                                 '3. Apply black foam tape around the front slot (light seal).',
                                 '4. Back-wall jack hole sized for M8×1 panel jacks (verify).'])
    sh.save()


def sheet_lid(pdf):
    sh = Sheet(pdf, 3, 'LID', 'SSB-A2', '1:2', mass='≈ 120 g solid')
    l, _ = at_origin(m.make_lid()); s = 0.5
    T = sh.view(l, 'top', 50, 130, s, 'TOP VIEW')
    F = sh.view(l, 'front', 50, 95, s, 'FRONT VIEW')
    Bt = sh.view(l, 'bottom', 250, 190, s, 'BOTTOM VIEW (LIP SIDE)', center=True)
    T.dh(0, m.W, m.D, 7); T.dv(0, m.D, 0, -7)
    T.dh(0, m.T + 5, m.D - m.T - 5, -14 + 0, fmt(m.T + 5)); T.dv(m.D - m.T - 5, m.D, m.W, 8, fmt(m.T + 5))
    T.lead(m.T + 5, m.T + 5, -12, -10, f'4× Ø{m.M3_CLR} THRU')
    F.dv(0, 6, m.W, 6, 'TOTAL 6'); F.dv(3, 6, 0, -6, 'PLATE 3')
    F.dv(0, 3, 0, -14, 'LIP 3')
    Bt.lead_to(m.T + m.C + 0.8, -90, 180, 200, 'LIP 1.6 W, 0.3 FROM WALL')
    Bt.lead_to(m.W - m.T - 5, -(m.T + 5), 320, 248, 'LIP NOTCHED AT BOSSES (11.5 × 11.5)')
    sh.view(l, 'iso', 330, 100, 0.38, None, hidden=False, lw=0.3 * PT)
    sh.notes(30, 60, 'NOTES', ['1. Print top face down (hood + labels on the bed, lip up); hood roof bridges ≤ 26 mm.',
                              '2. Fasten with 4× M3×10 into heat-set inserts of SSB-A1.',
                              '3. Rev 0.2: 3 vent slots 18 × 2.5 above the LED heatsink, under a light-baffle hood',
                              '   (side openings only: outside light must turn 90° before reaching the slots).',
                              '4. Rev 0.2: station labels engraved 0.6 mm deep on the top face (1 LED 425 / 2 UV 400 / 3 LASER).'])
    sh.save()


def sheet_carriage(pdf):
    sh = Sheet(pdf, 4, 'CARRIAGE (SMA BULKHEAD HOLDER)', 'SSB-A3', '2:1', mass='≈ 37 g solid')
    c, off = at_origin(m.make_carriage()); s = 2.0
    xs = m.ST[1] - off[0]; zax = m.AXIS_Z - off[2]; y0 = -off[1]
    F = sh.view(c, 'front', 40, 50, s, 'FRONT VIEW (FIBER SIDE)')
    T = sh.view(c, 'top', 40, 175, s, 'TOP VIEW')
    S = sh.section(c, xs, 150, 50, s, 'SECTION A-A')
    sh.text(150 + s * 21, 40, 'SECTION A-A', fs=8, fontweight='bold', ha='center', va='top')
    T.cut_line(-2, 44, xs, 'A')
    F.dh(0, 32, 43.6, 8); F.dv(0, 43.6, 32, 8); F.cl_h(-2, 34, zax); F.cl_v(-2, 45, xs)
    F.dv(0, zax, 0, -8, f'{fmt(zax)} (AXIS)')
    F.lead(xs + 3.3, zax + 2, 22, 16, f'D-HOLE Ø{fmt(m.SMA_D)}*, FLAT {fmt(m.SMA_FLAT)}*')
    T.dh(0, 32, 42, 8); T.dv(0, 42, 32, 8)
    T.dv(0, 6 - off[1], 0, -8, 'HANDLE 18'); T.dh(8, 24, 0, -8, '16')
    S.dh(6 - off[1] + 0, m.PANEL_Y[0] - off[1], zax, 26, None)
    S.dh(m.PANEL_Y[0] - off[1], m.PANEL_Y[1] - off[1], zax, 34, f'PANEL {fmt(m.PANEL_Y[1]-m.PANEL_Y[0])}*')
    S.lead(m.PANEL_Y[1] - off[1] + 2, zax + 7, 22, 22, 'Ø14 NUT CLEARANCE BOTH SIDES')
    S.lead(m.RAIL_YC - off[1], 2.5, 20, -10, f'DOVETAIL GROOVE {fmt(m.RAIL_BOT+2*m.C)}/{fmt(m.RAIL_TOP+2*m.C)} W')
    S.lead(m.RAIL_YC - off[1], 5.4, -18, 14, f'MAGNET POCKET Ø{fmt(m.MAG_D+0.2)}↧{fmt(m.MAG_H+0.2)}')
    sh.view(c, 'iso', 300, 175, 1.2, None, hidden=False, lw=0.3 * PT)
    sh.notes(270, 120, 'NOTES', ['1. Print lying on the back face (source side) so the D-hole is round.',
                                 '2. PANEL_Y sets the ferrule position: ferrule face must land at Y = 31',
                                 '   (≈1 mm in front of the reference plane). Adjust after the bulkhead arrives.',
                                 '3. Magnet polarity must ATTRACT the rail magnets.'])
    sh.save()


def sheet_small(pdf):
    sh = Sheet(pdf, 5, 'RAIL, PLUNGER, TOLERANCE COUPON', 'SSB-J / F / P', '1:1 (F 2:1)', mass='')
    r, off = at_origin(m.make_rail()); s = 1.0
    T = sh.view(r, 'top', 30, 220, s, 'J — RAIL, TOP VIEW')
    F = sh.view(r, 'front', 30, 190, s, None)
    L = sh.view(r, 'right', 190, 190, 3.0, 'J — END VIEW (3:1)')
    T.dh(0, 138, 18, 7)
    stations = [x - off[0] for x in m.ST]; screws = [x - off[0] for x in m.RAIL_SCREW_X]
    T.dh(0, stations[0], 18, 14); T.dh(stations[0], stations[1], 18, 14); T.dh(stations[1], stations[2], 18, 14)
    T.dh(0, screws[0], 0, -8); T.dh(screws[0], screws[1], 0, -8); T.dh(screws[1], screws[2], 0, -8); T.dh(screws[2], screws[3], 0, -8)
    T.lead(stations[2], 9, 18, 10, f'3× Ø{fmt(m.MAG_D+0.2)}↧{fmt(m.MAG_H+0.2)} MAGNET')
    T.lead(screws[3], 9, 10, -12, f'4× Ø{m.M3_PILOT}↧4 PILOT (FROM BOTTOM)')
    L.dh(2, 16, 0, -6, fmt(m.RAIL_BOT)); L.dh(0, 18, 5, 6, fmt(m.RAIL_TOP)); L.dv(0, 5, 18, 6, fmt(m.RAIL_H))
    p, offp = at_origin(m.make_rod())
    P1 = sh.view(p, 'right', 40, 110, 2.0, 'F — SWITCH PLUNGER (2:1)')
    P1.dh(0, 19, 12, 7); P1.dv(3, 9, 0, -7, f'Ø{fmt(m.ROD_HOLE_D-0.6)}'); P1.dv(0, 12, 19, 7, 'Ø12')
    q, _ = at_origin(m.make_coupon())
    Q = sh.view(q, 'top', 140, 95, 2.0, 'P — TOLERANCE COUPON, TOP (2:1)')
    Q.dh(0, 60, 24, 7); Q.dv(0, 24, 60, 7)
    for (u, v, t, dx, dy) in [(8, 12, f'SMA D-HOLE Ø{fmt(m.SMA_D)}', -10, 22), (19, 12, f'MAGNET Ø{fmt(m.MAG_D+0.2)}↧{fmt(m.MAG_H+0.2)}', -4, -26),
                              (28, 7, f'INSERT Ø{m.INS_D}↧{m.INS_DEPTH}', 6, -18), (28, 17, f'PILOT Ø{m.M3_PILOT}', 4, 24),
                              (38, 12, f'DC JACK Ø{m.DC_JACK_D}', 10, -26), (51, 12, f'LASER Ø{fmt(m.LASER_D+2*m.C)}', 12, 22)]:
        Q.lead(u, v, dx, dy, t)
    sh.notes(30, 60, 'NOTES', ['J: print on the narrow (bottom) face, no supports. Slide the carriage on BEFORE screwing the rail down.',
                              'F: print button-down. Length depends on the flashlight tail position*.',
                              'P: print FIRST (≈10 min) with the same material/settings; test every fit; edit clearance C if tight.'])
    sh.save()


def cart_sheet(pdf, num, title, pno, maker, xs, extra):
    sh = Sheet(pdf, num, title, pno, '1:1', mass='')
    c, off = at_origin(maker()); s = 1.0
    xc = xs - off[0]; zax = m.AXIS_Z - off[2]
    T = sh.view(c, 'top', 40, 115, s, 'TOP VIEW')
    F = sh.view(c, 'front', 40, 55, s, 'FRONT VIEW (LIGHT EXIT)')
    R = sh.view(c, 'right', 110, 55, s, 'RIGHT VIEW')
    S = sh.section(c, xc, 110, 135, s, None)
    sh.text(110 + 65, 127, 'SECTION A-A (THROUGH OPTICAL AXIS)', fs=8, fontweight='bold', ha='center', va='top')
    T.cut_line(-2, 132, xc, 'A')
    T.dh(0, 46, 130, 7); T.dv(0, 130, 0, -7); T.cl_v(-3, 133, xc)
    F.dh(0, 46, 0, -8); F.dv(0, 45.5, 46, 7); F.cl_h(-2, 48, zax); F.cl_v(-2, 47, xc)
    F.dv(0, zax, 0, -7, f'{fmt(zax)} AXIS')
    R.dh(0, 130, 0, -8); R.cl_h(-2, 132, zax)
    R.dv(0, m.CART_BASE, 130, 6, f'BASE {fmt(m.CART_BASE)}')
    sh.view(c, 'iso', 315, 190, 0.9, None, hidden=False, lw=0.3 * PT)
    extra(sh, T, F, R, S, xc, zax, off)
    sh.notes(270, 120, 'NOTES', ['1. Datum: base underside (Z=0) and front face (Y=0) of this part.',
                                 '   Optical axis Z = 25.5 here = Z 30 in the assembly.',
                                 '2. Front face of the part sits 1.2 mm behind the reference plane edge;',
                                 '   source face must land on the reference plane (Y = 32 assembly).',
                                 '3. Fix with 2× M3×8 self-tapping from below (Ø2.8 pilots).',
                                 '4. Print base-down; supports only where noted.',
                                 f'5. Rev 0.2: crush ribs {fmt(m.RIB)} high (+X side, back end) push the part',
                                 '   against the -X and FRONT pocket walls (datums), removing pocket play.'])
    sh.save()


def extra_led(sh, T, F, R, S, xc, zax, off):
    yb0 = 2.0; ys = yb0 + m.LED_STAR_T + 0.3; yb1 = yb0 + m.LED_STAR_T + 0.3 + m.HS_L + 1.0
    F.lead(xc + 5, zax, 16, 10, 'Ø10 DOME APERTURE')
    S.lead_to(1, zax + 15, 150, 230, '2 FRONT WALL, Ø10 APERTURE')
    S.lead_to(yb0 + 1, zax + 10, 150, 222, f'STAR SEAT Ø{fmt(m.LED_STAR_D+0.6)} × {fmt(ys-yb0)}* (LOADS FROM TOP)')
    S.lead_to((ys + yb1) / 2, zax + 15, 150, 214, f'HEATSINK BAY {fmt(yb1-ys)} DEEP*')
    T.lead_to(xc + m.HS / 2, (ys + yb1) / 2, 100, 112, f'HEATSINK POCKET {fmt(m.HS+2*m.C)} SQ*, OPEN TOP')
    T.lead_to(xc + m.DRV_W / 2 + 1.5, 85 - off[1] + 15, 100, 215, f'DRIVER BAY {fmt(m.DRV_W+2*m.C)} W × {fmt(m.DRV_L)}*')
    T.dv(0, 85 - off[1], 46, 8)


def extra_flash(sh, T, F, R, S, xc, zax, off):
    yh = 0.3; yr = yh + m.FL_HEAD_L
    F.lead(xc + 17, zax, 14, 14, f'HEAD CRADLE Ø{fmt(m.FL_HEAD_D+2*m.C)}*')
    S.dh(yh, yr, zax + 22, 10, f'{fmt(m.FL_HEAD_L)}* HEAD')
    S.lead(yr + 2, zax + 16, 16, 10, f'STOP RING, BORE Ø{fmt(m.FL_BODY_D+2*m.C+0.4)}*')
    S.lead(120 - off[1] + 6, zax - 15, 10, -12, f'REAR CRADLE Ø{fmt(m.FL_BODY_D+2*m.C)}*')
    T.lead(xc + 21.5, yh + 13, 14, 8, '4× STRAP SLOT 3 × 12')
    R.lead(yh + 16, zax - 6, 20, -12, 'Ø2.5 SIDE HOLE (M3 SET SCREW, ZOOM LOCK)')


def extra_laser(sh, T, F, R, S, xc, zax, off):
    F.lead(xc + 4, zax, 16, 18, 'Ø8 APERTURE')
    S.dh(0, 4, zax + 14, 12, '4 WALL')
    S.lead(3, zax + 6.4, 18, 18, f'LENS SEAT Ø{m.LENS_CB_D}↧2 — EMPTY (REV 0.1)')
    S.lead(52 - off[1] + 5, zax + 6.3, 10, 14, f'2× SPLIT CLAMP Ø{fmt(m.LASER_D+2*m.C)}*')
    T.dh(52 - off[1], 80 - off[1], 20, 16)
    R.lead_to(52 - off[1] + 5, zax + 9, 200, 115, f'M3 CLAMP SCREW, Ø{m.M3_CLR} THRU')


def sheet_alignment(pdf):
    sh = Sheet(pdf, 9, 'OPTICAL ALIGNMENT & WIRING', 'SSB-SYS', 'NTS', material='—')
    a = sh.ax
    # left: coupling schematic
    a.text(30, 270, 'A — COUPLING AT THE REFERENCE PLANE (NOT TO SCALE)', fontsize=9, fontweight='bold')
    for i, (lbl, kind) in enumerate([('1  LED 420–425 nm — butt-coupled, no lens', 'led'),
                                     ('2  UltraFire 502UV — own zoom focuses on the plane', 'fl'),
                                     ('3  Laser module — focusing lens (seat empty in Rev 0.1)', 'las')]):
        y = 245 - i * 38
        a.text(30, y + 12, lbl, fontsize=7.5, fontweight='bold')
        a.plot([170, 170], [y - 12, y + 9], color='#d85a30', lw=0.3 * PT, ls='--')
        a.add_patch(Rectangle((172, y - 4), 30, 8, fc='#cfcaf5', ec='k', lw=0.3 * PT)); a.plot([202, 215], [y, y], color='#534ab7', lw=1.2)
        if kind == 'led':
            a.add_patch(Rectangle((160, y - 9), 3, 18, fc='#ccc', ec='k', lw=0.3 * PT)); a.add_patch(plt.Circle((166.5, y), 3.5, fc='#f0997b', ec='k', lw=0.3 * PT))
            for ang in (-60, -30, 30, 60): a.plot([166.5, 166.5 + 14 * np.cos(np.radians(ang))], [y, y + 14 * np.sin(np.radians(ang))], color='#d85a30', lw=0.4, alpha=.6)
            a.plot([170, 172], [y - 2, y - 2], color='#d85a30'); a.plot([170, 172], [y + 2, y + 2], color='#d85a30')
        elif kind == 'fl':
            a.add_patch(Rectangle((40, y - 8), 70, 16, fc='#ccc', ec='k', lw=0.3 * PT)); a.add_patch(Rectangle((110, y - 10), 18, 20, fc='#ccc', ec='k', lw=0.3 * PT))
            for d in (-8, -3, 3, 8): a.plot([128, 172], [y + d, y], color='#d85a30', lw=0.5)
        else:
            a.add_patch(Rectangle((40, y - 3), 60, 6, fc='#ccc', ec='k', lw=0.3 * PT))
            for d in (-2, 2): a.plot([100, 140], [y + d, y + d], color='#d85a30', lw=0.6)
            a.add_patch(matplotlib.patches.Ellipse((142, y), 3, 14, fc='white', ec='k', ls='--', lw=0.3 * PT))
            for d in (-2, 2): a.plot([143.5, 172], [y + d, y], color='#d85a30', lw=0.6)
    a.text(30, 160, 'Reference plane Y = 32 (dashed). SMA ferrule face Y = 31. Gap ≈ 1 mm.', fontsize=6.8)
    a.text(30, 154, r'Laser lens rule:  NA$_{cone}$ ≈ D$_{beam}$ / (2f) ≤ 0.22   →   f ≥ D$_{beam}$ / 0.44  (≈ 8–10 mm for a 3–4 mm beam)', fontsize=6.8)
    # datums table
    sh.table(30, 140, ['ALIGNMENT DATUM', 'VALUE', 'CONTROLLED BY'], [55, 35, 85], [
        ('Optical axis height Z', '30.0 mm', 'Cartridge clamps + carriage D-hole from base'),
        ('Station X positions', '35 / 85 / 135 mm', 'Floor pockets + rail magnets'),
        ('Source face plane Y', '32.0 mm', 'Cartridge front stops'),
        ('Ferrule face Y', '31.0 mm*', 'PANEL_Y of carriage (adjust)'),
        ('Lateral tolerance', '≤ 0.3 mm', '¼ of 1.2 mm illumination bundle')])
    # right: wiring blocks
    a.text(225, 270, 'B — WIRING', fontsize=9, fontweight='bold')
    def blk(x, y, t1, t2, fc):
        a.add_patch(FancyBboxPatch((x, y), 40, 14, boxstyle='round,pad=0,rounding_size=2', fc=fc, ec='k', lw=0.3 * PT))
        a.text(x + 20, y + 9.5, t1, ha='center', va='center', fontsize=6.8, fontweight='bold'); a.text(x + 20, y + 4, t2, ha='center', va='center', fontsize=5.8)
    def arr(x1, x2, y): a.annotate('', xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle='-|>', lw=0.5, color='k'))
    rows = [('1', [('12 V adapter', '≥1 A, center +', '#eee'), ('Panel jack', '5.5×2.1, M8×1', '#eee'),
                   ('LDD-700H', '700 mA CC driver', '#dcd9fb'), ('LED star', '420–425 nm', '#f8d3c4')]),
            ('2', [('18650 cell', 'or dummy (opt. B)', '#eee'), ('Flashlight', 'tail switch', '#f8d3c4'), ('Plunger F', 'press to toggle', '#dcd9fb')]),
            ('3', [('5 V adapter', 'supplied w/ laser', '#eee'), ('Cable notch', 'rear wall', '#eee'), ('Laser module', 'Ø12, isolated', '#f8d3c4')])]
    for i, (n, bl) in enumerate(rows):
        y = 238 - i * 30
        a.text(222, y + 7, n, fontsize=9, fontweight='bold', ha='center', bbox=dict(boxstyle='circle,pad=0.2', fc='white', ec='k', lw=0.4))
        for j, (t1, t2, fc) in enumerate(bl):
            x = 230 + j * 45; blk(x, y, t1, t2, fc)
            if j: arr(x - 5, x, y + 7) if not (i == 1 and j == 2) else arr(x, x - 5, y + 7)
    sh.table(225, 150, ['LDD-700H PIN', 'FUNCTION', 'CONNECT TO'], [32, 40, 58], [
        ('23, 24', '+Vin', 'Jack center (+12 V)'), ('see datasheet', '−Vin', 'Jack sleeve (GND)'),
        ('11, 12', '+Vout', 'LED star "+" pad'), ('1, 2, 13, 14', '−Vout', 'LED star "−" pad'),
        ('22', 'PWM DIM', 'leave open (full 700 mA)')])
    sh.notes(225, 108, 'WIRING NOTES', ['1. Connect the LED BEFORE applying power to the driver; never hot-plug the output.',
                                       '2. Never run the LED without the heatsink and thermal pad installed.',
                                       '3. 22 AWG wire, heat-shrink on every joint; route in the cartridge wire channel.',
                                       r'4. LED power  P = I·V$_f$ ≈ 0.7 A × 3.4 V ≈ 2.4 W.',
                                       '5. Laser: Class 3B possible at 405 nm — keep lid closed, wear 405 nm eyewear.',
                                       '6. Let sources warm up 10–15 min before taking Dark/Reference in AvaSoft.'])
    sh.save()


if __name__ == '__main__':
    matplotlib.rcParams['hatch.linewidth'] = 0.3
    matplotlib.rcParams['font.family'] = 'DejaVu Sans'
    with PdfPages('Source_Selector_Box_Drawings_Rev0.2.pdf') as pdf:
        sheet_ga(pdf); print('1')
        sheet_base(pdf); print('2')
        sheet_lid(pdf); print('3')
        sheet_carriage(pdf); print('4')
        sheet_small(pdf); print('5')
        cart_sheet(pdf, 6, 'LED CARTRIDGE', 'SSB-E1', m.make_cart_led, m.ST[0], extra_led); print('6')
        cart_sheet(pdf, 7, 'FLASHLIGHT CARTRIDGE', 'SSB-E2', m.make_cart_flash, m.ST[1], extra_flash); print('7')
        cart_sheet(pdf, 8, 'LASER CARTRIDGE', 'SSB-E3', m.make_cart_laser, m.ST[2], extra_laser); print('8')
        sheet_alignment(pdf); print('9')
