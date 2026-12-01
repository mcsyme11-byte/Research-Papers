"""
Winglet Comparison Display Model
Swappable 1:25-scale wingtip devices on a common airliner outer-wing section.

Author: Malcolm Syme (mcsyme11@gmail.com)

Generates STEP (for Autodesk Fusion) and STL (for Bambu Studio) files.
Units: millimetres. Coordinate system:
  X = chordwise (leading edge -> trailing edge)
  Y = spanwise (wing root -> tip, outboard)
  Z = up
"""
import math
import os
import sys

import cadquery as cq
import numpy as np

# ---------------------------------------------------------------- parameters
SCALE = 25.0                 # model is 1:SCALE
SPAN = 150.0                 # wing section span (3.75 m full size)
ROOT_CHORD = 100.0           # 2.5 m full size
TIP_CHORD = 64.0             # 1.6 m full size
LE_SWEEP_DEG = 25.0          # leading-edge sweep, similar to the A320
ROOT_T = 0.13                # thickness / chord at root
TIP_T = 0.12                 # thickness / chord at tip
CAMBER = 0.02                # NACA 2-series camber
CAMBER_POS = 0.4
TE_HALF = 0.35               # minimum trailing-edge half-thickness (printable)
N_PTS = 40                   # points per airfoil surface

# Tip joint (tongue on each tip slides into a slot in the wing tip)
TONGUE_T = 3.0               # thickness
TONGUE_W = 22.0              # chordwise width
TONGUE_D = 16.0              # depth into the wing
TONGUE_X0 = 0.16             # start, as a fraction of tip chord
CLEAR = 0.2                  # fit clearance per side

# Root joint (wing root plugs into the stand)
ROOT_TONGUE_T = 6.0
ROOT_TONGUE_W = 40.0
ROOT_TONGUE_D = 20.0

TIP_LE_X = SPAN * math.tan(math.radians(LE_SWEEP_DEG))
TIP_Y = SPAN


# ------------------------------------------------------------ airfoil maths
def naca_coords(t, n=N_PTS):
    """Return (x, z) arrays for a closed NACA 4-digit airfoil of unit chord,
    ordered upper TE -> LE -> lower TE, with a printable trailing edge."""
    beta = np.linspace(0.0, math.pi, n)
    x = 0.5 * (1 - np.cos(beta))                       # cosine spacing
    yt = 5 * t * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x**2
                  + 0.2843 * x**3 - 0.1015 * x**4)
    m, p = CAMBER, CAMBER_POS
    yc = np.where(x < p, m / p**2 * (2 * p * x - x**2),
                  m / (1 - p)**2 * ((1 - 2 * p) + 2 * p * x - x**2))
    dyc = np.where(x < p, 2 * m / p**2 * (p - x), 2 * m / (1 - p)**2 * (p - x))
    th = np.arctan(dyc)
    xu, zu = x - yt * np.sin(th), yc + yt * np.cos(th)
    xl, zl = x + yt * np.sin(th), yc - yt * np.cos(th)
    up = list(zip(xu[::-1], zu[::-1]))                 # TE -> LE
    lo = list(zip(xl[1:], zl[1:]))                     # LE -> TE
    return up, lo


def camber_z(xc):
    m, p = CAMBER, CAMBER_POS
    return m / p**2 * (2 * p * xc - xc**2) if xc < p else \
        m / (1 - p)**2 * ((1 - 2 * p) + 2 * p * xc - xc**2)


def section_wire(le, chord, t, phi_deg, twist_deg=0.0):
    """Airfoil section as a closed 3-D wire.
    le      : (x, y, z) leading-edge point
    chord   : chord length
    t       : thickness ratio
    phi_deg : section bank angle. 0 = normal wing section (thickness along +Z);
              90 = vertical winglet section (thickness along -Y, suction side
              facing inboard).
    """
    phi = math.radians(phi_deg)
    n_hat = np.array([0.0, -math.sin(phi), math.cos(phi)])    # "up" of airfoil
    x_hat = np.array([1.0, 0.0, 0.0])
    up, lo = naca_coords(t)
    te_fix = TE_HALF / max(chord, 1e-6)

    def pt(xc, zc, sign):
        zc = zc + sign * te_fix * xc                    # thicken TE linearly
        p = np.array(le) + chord * xc * x_hat + chord * zc * n_hat
        return cq.Vector(*p)

    upper = [pt(x, z, +1) for x, z in up]
    lower = [pt(x, z, -1) for x, z in lo]
    pts = upper + lower[:]
    spline = cq.Edge.makeSpline(pts)
    close = cq.Edge.makeLine(pts[-1], pts[0])
    return cq.Wire.assembleEdges([spline, close])


def loft(sections):
    wires = [section_wire(*s) for s in sections]
    return cq.Workplane("XY").add(cq.Solid.makeLoft(wires, False))


# ------------------------------------------------------------- the wing
def tongue_box(x0, x1, z_c, thick, y0, y1):
    return (cq.Workplane("XY")
            .box(x1 - x0, abs(y1 - y0), thick, centered=False)
            .translate((x0, min(y0, y1), z_c - thick / 2)))


def tip_slot_geometry(clear=0.0):
    x0 = TIP_LE_X + TONGUE_X0 * TIP_CHORD
    zc = camber_z(TONGUE_X0 + (TONGUE_W / TIP_CHORD) / 2) * TIP_CHORD
    return (x0 - clear, x0 + TONGUE_W + clear, zc, TONGUE_T + 2 * clear)


def make_wing():
    root = ((0.0, 0.0, 0.0), ROOT_CHORD, ROOT_T, 0.0)
    tip = ((TIP_LE_X, TIP_Y, 0.0), TIP_CHORD, TIP_T, 0.0)
    wing = loft([root, tip])
    # slot in the tip face
    x0, x1, zc, th = tip_slot_geometry(CLEAR)
    slot = tongue_box(x0, x1, zc, th, TIP_Y - TONGUE_D - CLEAR, TIP_Y + 1)
    wing = wing.cut(slot)
    # tongue on the root face, goes into the stand
    rx0 = 0.22 * ROOT_CHORD
    rzc = camber_z(0.42) * ROOT_CHORD
    rt = tongue_box(rx0, rx0 + ROOT_TONGUE_W, rzc, ROOT_TONGUE_T,
                    -ROOT_TONGUE_D, 0.5)
    return wing.union(rt)


# ------------------------------------------------------------- the tips
def tip_start():
    """Section that exactly matches the wing tip."""
    return ((TIP_LE_X, TIP_Y, 0.0), TIP_CHORD, TIP_T, 0.0)


def tip_tongue():
    x0, x1, zc, th = tip_slot_geometry(0.0)
    t = tongue_box(x0, x1, zc, th, TIP_Y - TONGUE_D, TIP_Y + 0.5)
    return t.edges("|X").chamfer(0.4)


def smooth(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * (3 - 2 * u)


def swept_tip(length, phi_end, trans, c_end, sweep_end, t_end=0.09,
              sweep_start_frac=0.0, n_sec=9, chord_power=1.0):
    """General smooth wingtip generator.
    The leading edge is traced along the tip's own span direction:
      length    : length of the device measured along its span (mm)
      phi_end   : final angle from horizontal (0 = planar, 90 = vertical)
      trans     : fraction of the length used to curve from 0 to phi_end
      c_end     : chord at the outer end
      sweep_end : leading-edge sweep reached at the outer end (deg)
      sweep_start_frac : fraction of the length before the sweep starts to grow
    Every quantity changes smoothly, so the loft stays fair.
    """
    steps = 400
    ds = length / steps
    x, y, z = TIP_LE_X, TIP_Y, 0.0
    samples = []
    targets = [(i / (n_sec - 1)) ** 1.15 for i in range(n_sec)]
    ti = 0
    for k in range(steps + 1):
        u = k / steps
        phi = phi_end * smooth(u / trans) if trans > 0 else phi_end
        sw = LE_SWEEP_DEG + (sweep_end - LE_SWEEP_DEG) * smooth(
            (u - sweep_start_frac) / max(1e-6, 1 - sweep_start_frac))
        if ti < len(targets) and u >= targets[ti] - 1e-9:
            c = TIP_CHORD + (c_end - TIP_CHORD) * (u ** chord_power)
            t = TIP_T + (t_end - TIP_T) * smooth(u)
            samples.append(((x, y, z), c, t, phi))
            ti += 1
        p = math.radians(phi)
        y += ds * math.cos(p)
        z += ds * math.sin(p)
        x += ds * math.tan(math.radians(sw))
    return loft(samples)


def winglet_length_for_height(height, phi_end, trans):
    """Find the device length that gives the requested vertical height."""
    lo, hi = height, height * 4
    for _ in range(40):
        mid = (lo + hi) / 2
        steps = 400
        ds = mid / steps
        z = 0.0
        for k in range(steps):
            phi = phi_end * smooth((k / steps) / trans)
            z += ds * math.sin(math.radians(phi))
        if z < height:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def curved_winglet(height, phi_end, trans, c_end, sweep_end, t_end=0.09,
                   sweep_start_frac=0.0, chord_power=1.0, n_sec=9):
    L = winglet_length_for_height(height, phi_end, trans)
    return swept_tip(L, phi_end, trans, c_end, sweep_end, t_end,
                     sweep_start_frac, n_sec, chord_power)


def make_plain():
    secs = [tip_start(),
            ((TIP_LE_X + 3.0, TIP_Y + 4.0, 0.0), 60.0, 0.10, 0.0),
            ((TIP_LE_X + 7.0, TIP_Y + 7.0, 0.0), 52.0, 0.05, 0.0)]
    return loft(secs).union(tip_tongue())


def make_fence():
    """A320ceo-style wingtip fence: arrow-shaped plate above and below."""
    cap = loft([tip_start(),
                ((TIP_LE_X + 2.0, TIP_Y + 3.0, 0.0), 61.0, 0.10, 0.0)])
    le, te = TIP_LE_X + 1.0, TIP_LE_X + TIP_CHORD + 1.0
    pts = [(le - 9.0, 0.0), (te - 6.0, 30.0), (te + 3.0, 30.0),
           (te + 3.0, -20.0), (te - 6.0, -20.0)]
    plate = (cq.Workplane("XZ", origin=(0, TIP_Y + 3.0, 0))
             .polyline(pts).close().extrude(-1.6))
    plate = plate.edges("|Y").fillet(0.6)
    return cap.union(plate).union(tip_tongue())


def make_blended():
    """Boeing 737NG Blended Winglet: 8 ft (2.44 m) tall, large smooth radius."""
    w = curved_winglet(height=2.44 * 1000 / SCALE, phi_end=75.0, trans=0.45,
                       c_end=18.0, sweep_end=38.0, chord_power=0.8)
    return w.union(tip_tongue())


def make_sharklet():
    """Airbus A320 Sharklet: 2.4 m tall, tighter transition, strong sweep."""
    w = curved_winglet(height=2.4 * 1000 / SCALE, phi_end=82.0, trans=0.25,
                       c_end=15.0, sweep_end=45.0, chord_power=0.7)
    return w.union(tip_tongue())


def make_raked():
    """Boeing 777 raked wingtip: 1.98 m span extension, highly swept, planar."""
    w = swept_tip(length=1.98 * 1000 / SCALE, phi_end=0.0, trans=0.0,
                  c_end=12.0, sweep_end=58.0, t_end=0.08, chord_power=0.9)
    return w.union(tip_tongue())


def make_split_scimitar():
    """Split Scimitar: Blended Winglet with a scimitar-shaped (aft-raked) tip
    plus a downward ventral strake."""
    upper = curved_winglet(height=2.44 * 1000 / SCALE, phi_end=75.0,
                           trans=0.45, c_end=11.0, sweep_end=52.0,
                           sweep_start_frac=0.5, chord_power=0.8)
    # ventral strake: leaves the lower tip surface, angled down and outboard
    x0 = TIP_LE_X + 12.0
    ang = math.radians(-60.0)
    secs = []
    for i in range(4):
        f = i / 3
        s = 30.0 * f
        y = TIP_Y + 1.0 + s * math.cos(ang)
        z = -0.5 + s * math.sin(ang)
        x = x0 + s * math.tan(math.radians(42.0))
        c = 32.0 + (11.0 - 32.0) * f
        secs.append(((x, y, z), c, 0.10, -60.0))
    strake = loft(secs)
    return upper.union(strake).union(tip_tongue())


def make_a350():
    """Airbus A350-style winglet: about 4.4 m tall, long sweeping curve."""
    w = curved_winglet(height=4.4 * 1000 / SCALE, phi_end=84.0, trans=0.7,
                       c_end=16.0, sweep_end=34.0, chord_power=0.8, n_sec=11)
    return w.union(tip_tongue())


TIPS = {
    "Tip1_Plain": make_plain,
    "Tip2_WingtipFence_A320ceo": make_fence,
    "Tip3_BlendedWinglet_737": make_blended,
    "Tip4_Sharklet_A320": make_sharklet,
    "Tip5_RakedWingtip_777": make_raked,
    "Tip6_SplitScimitar_737": make_split_scimitar,
    "Tip7_Winglet_A350": make_a350,
}

LABELS = ["PLAIN", "FENCE", "BLENDED", "SHARKLET", "RAKED", "SCIMITAR", "A350"]


# ------------------------------------------------------------- the stand
STAND_X_OFF = 20.0      # wing root leading edge x position on the stand
STAND_WING_Z = 45.0     # height of the wing plane above the base
STAND_BLOCK_Y = 24.0    # thickness of the upright block (wing root sits here)


def make_stand():
    """Base with an upright block whose socket holds the wing root.
    The wing extends back over the base, which keeps the model stable."""
    bx, by, bz = 150.0, 170.0, 8.0
    base = cq.Workplane("XY").box(bx, by, bz, centered=False)
    base = base.edges("|Z").fillet(6.0)
    bh = STAND_WING_Z + 12.0
    blk = (cq.Workplane("XY").box(ROOT_CHORD + 30, STAND_BLOCK_Y, bh,
                                  centered=False)
           .translate((STAND_X_OFF - 15.0, 0.0, 0.0)))
    blk = blk.edges("|Y").fillet(3.0)
    stand = base.union(blk)
    rx0 = 0.22 * ROOT_CHORD + STAND_X_OFF
    rzc = camber_z(0.42) * ROOT_CHORD + STAND_WING_Z
    sock = tongue_box(rx0 - CLEAR, rx0 + ROOT_TONGUE_W + CLEAR, rzc,
                      ROOT_TONGUE_T + 2 * CLEAR,
                      STAND_BLOCK_Y - ROOT_TONGUE_D - CLEAR, STAND_BLOCK_Y + 1)
    stand = stand.cut(sock)
    title = (cq.Workplane("XY", origin=(STAND_X_OFF + ROOT_CHORD / 2,
                                        STAND_BLOCK_Y / 2, bh))
             .text("WINGTIP DEVICES  1:25", 6.0, -0.8, combine=False,
                   halign="center", valign="center"))
    return stand.cut(title)


def make_rack():
    """Storage rack: one labelled slot for each of the seven tips."""
    n = len(LABELS)
    pitch = 20.0
    bx, by, bz = n * pitch + 10.0, 62.0, 14.0
    rack = cq.Workplane("XY").box(bx, by, bz, centered=False)
    rack = rack.edges("|Z").fillet(4.0)
    slot_x, slot_y, slot_d = TONGUE_T + 2 * CLEAR, TONGUE_W + 2 * CLEAR, 11.0
    for i, label in enumerate(LABELS):
        cx = 5.0 + pitch * (i + 0.5)
        slot = (cq.Workplane("XY").box(slot_x, slot_y, slot_d + 1,
                                       centered=False)
                .translate((cx - slot_x / 2, 6.0, bz - slot_d)))
        rack = rack.cut(slot)
        txt = (cq.Workplane("XY", origin=(cx, 46.0, bz))
               .transformed(rotate=(0, 0, 90))
               .text(label, 3.6, -0.6, combine=False, halign="center",
                     valign="center"))
        rack = rack.cut(txt)
    return rack


# ------------------------------------------------------------- export
def main(out_dir):
    os.makedirs(os.path.join(out_dir, "STEP"), exist_ok=True)
    os.makedirs(os.path.join(out_dir, "STL"), exist_ok=True)
    parts = {"Wing_Section": make_wing()}
    parts["Display_Stand"] = make_stand()
    parts["Tip_Storage_Rack"] = make_rack()
    for name, fn in TIPS.items():
        parts[name] = fn()
    report = []
    for name, wp in parts.items():
        solid = wp.val()
        bb = solid.BoundingBox()
        ok = solid.isValid()
        cq.exporters.export(wp, os.path.join(out_dir, "STEP", name + ".step"))
        cq.exporters.export(wp, os.path.join(out_dir, "STL", name + ".stl"),
                            tolerance=0.03, angularTolerance=0.15)
        report.append((name, ok, bb.xlen, bb.ylen, bb.zlen, solid.Volume()))
    return parts, report


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "output"
    _, rep = main(out)
    for r in rep:
        print("%-28s valid=%s  %.1f x %.1f x %.1f mm  vol=%.0f mm3" % r)
