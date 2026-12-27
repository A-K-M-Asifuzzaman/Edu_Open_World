"""Every architectural piece of the real EDU entrance, as plain data. No Blender or Unreal needed.

Shape comes from three 2017 photographs (see solve_cameras.py). Coordinates are in PHOTO UNITS:
1 unit = one railing-post spacing. X = along the window wall, uphill. Y = into the building. Z = up.
Z 0 = underside of the terrace edge band.

UNIT_CM turns photo units into centimetres. It is an ESTIMATE (plausible range 135-155), not a measurement.
Measure one railing-post spacing on site, change this number, rebuild, and everything rescales together.

Grades: B = placed from the photographs; C = estimated, partly hidden or seen in one photo only;
D = not visible, added only to close the scene. Nothing is grade A (measured on site)."""
import math

UNIT_CM = 145.0
PIECES = []


def piece(name, folder, grade, note=""):
    p = dict(name=name, folder=folder, grade=grade, note=note, solids=[])
    PIECES.append(p)
    return p


def hull(p, mat, pts):
    p["solids"].append(("hull", mat, [tuple(map(float, q)) for q in pts]))


def box(p, mat, x0, x1, y0, y1, z0, z1):
    hull(p, mat, [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)])


def surf(p, mat, verts, faces):
    p["solids"].append(("mesh", mat, [tuple(map(float, q)) for q in verts], [tuple(f) for f in faces]))


def lerp(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a, b))


def table(x, pts):
    if x <= pts[0][0]:
        return pts[0][1]
    for (a, u), (b, v) in zip(pts, pts[1:]):
        if x <= b:
            return u + (v - u) * (x - a) / (b - a)
    return pts[-1][1]


def beam(p, mat, a, b, tops, bots, depth, inner=None):
    """Vertical-faced beam from plan point a to b; depth is added to the left of a->b (negative = right).
    inner = plan point where the inner face starts (used to mitre the canopy tip)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    ox, oy = -dy / n * depth, dx / n * depth
    ends = [(a, inner or (a[0] + ox, a[1] + oy), tops[0], bots[0]), (b, (b[0] + ox, b[1] + oy), tops[1], bots[1])]
    hull(p, mat, [(q[0], q[1], z) for u, v, t, w in ends for q in (u, v) for z in (t, w)])


def bar(p, mat, a, b, w, h):
    """Rectangular bar between two 3D points (centre line on its top face)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1
    ox, oy = -dy / n * w / 2, dx / n * w / 2
    hull(p, mat, [(q[0] + s * ox, q[1] + s * oy, q[2] - t) for q in (a, b) for s in (-1, 1) for t in (0, h)])


def brick(p, x0, x1, y0, y1, z0, z1, first=0.36):
    """Brick wall with the recessed horizontal courses seen on every facade."""
    g, d = 0.045, 0.03
    box(p, "brick", x0 + d, x1 - d, y0 + d, y1 - d, z0, z1 - g)
    z, i, steps = z1, 0, (first, .29, .46, .33, .52, .3)
    while z - z0 > .02:
        b = max(z0, z - steps[i % 6])
        box(p, "brick", x0, x1, y0, y1, b + (g if b > z0 else 0), z)
        z, i = b, i + 1


# ------------------------------------------------------------------ canopy
TIP = (1.53, -6.18)
TR_END, TR_LEN = (-2.3, 7.86), 14.55
MITRE = (.94, -5.62)  # where the two inner beam faces meet
TL_END, TL_LEN = (-7.2, -4.15), 8.96


def on_tr(l):
    return lerp(TIP, TR_END, l / TR_LEN)


def on_tl(l):
    return lerp(TIP, TL_END, l / TL_LEN)


def tr_top(l): return 2.99 - .1402 * l
def tr_bot(l): return 2.24 - .146 * l
def tl_top(l): return 2.99 - .2035 * l
def tl_bot(l): return 2.24 - .2075 * l


def joints(p, along, top, bot, ls, out):
    for l in ls:
        a = along(l - .012), along(l + .012)
        beam(p, "joint", a[0], a[1], (top(l), top(l)), (bot(l), bot(l)), out)


def canopy():
    p = piece("Canopy_RightBeam", "Canopy", "B", "Right-hand folded beam, tip to roof terrace; last metres are hidden by air-conditioning units")
    beam(p, "white", TIP, TR_END, (tr_top(0), tr_top(TR_LEN)), (tr_bot(0), .2), .45, MITRE)
    joints(p, on_tr, tr_top, tr_bot, [.59 + .765 * i for i in range(18)], -.004)
    p = piece("Canopy_LeftBeam", "Canopy", "B", "Left-hand folded beam, tip to left wing")
    beam(p, "white", TIP, TL_END, (tl_top(0), tl_top(TL_LEN)), (tl_bot(0), .32), -.4, MITRE)
    joints(p, on_tl, tl_top, tl_bot, [.64 + .785 * i for i in range(11)], .004)
    q = piece("Canopy_LeftBeam_LowerFold", "Canopy", "B", "Second, lower sloping strip under the left beam")
    a, m, e = (.81, -6.0), (-4.83, -4.70), TL_END
    beam(q, "white2", a, m, (2.16, 1.0), (2.03, .37), -.3)
    beam(q, "white2", m, e, (1.0, .5), (.37, .3), -.3)
    p = piece("Canopy_TipSoffit", "Canopy", "B", "Solid triangular underside at the tip, carried by the column")
    tr, tl = on_tr(1.75), on_tl(1.75)
    tri = [(TIP[0] - .03, TIP[1] + .05, 2.27), (tr[0] - .03, tr[1], 2.02), (tl[0], tl[1] + .05, 1.93), (-.05, -4.45, 1.93)]
    hull(p, "white2", tri + [(x, y, z + .14) for x, y, z in tri])
    p = piece("Canopy_InnerBeam", "Canopy", "B", "Wide sloping inner beam from the column head down to the top of the brick block")
    under = [(.74, -4.13, 1.91), (-.38, -4.15, 1.91), (-2.95, .1, .975), (-1.5, .1, .975)]
    hull(p, "white2", [(x, y, z + h) for x, y, z in under for h in (0, .22)])
    p = piece("Canopy_RearBeam", "Canopy", "B", "Horizontal white beam on the left wing parapet; its far end is hidden")
    box(p, "white", -7.42, -7.15, -4.2, 10.5, .5, .75)
    beam(p, "white", (-7.3, 10.5), (-2.4, 7.86), (.75, .9), (.5, .5), .25)

    # Translucent roof with a lattice of bars. Corner points of the folded surface:
    T, F, ML = (-.45, -4.7, 2.09), (-7.2, -3.95, .76), (-2.95, .1, 1.27)
    S, MR, C, R = (.62, -4.0, 2.2), (-1.65, .1, 1.27), (-7.25, 10.4, .78), (-2.75, 7.7, .8)
    for name, tris, note in (("Canopy_Roof_Left", [(T, F, ML)], "Left translucent roof panel"),
                             ("Canopy_Roof_Right", [(S, MR, R), (ML, MR, R), (ML, C, R), (F, C, ML)], "Right and rear translucent roof panels; rear edge hidden")):
        p = piece(name, "Canopy", "B", note + "; bar spacing estimated")
        for t in tris:
            hull(p, "roofpanel", list(t) + [(x, y, z + .03) for x, y, z in t])
            for axis, step in ((0, .47), (1, .36)):
                lo, hi = min(v[axis] for v in t), max(v[axis] for v in t)
                k = math.ceil(lo / step) * step
                while k < hi:
                    cut = []
                    for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                        if (a[axis] - k) * (b[axis] - k) < 0:
                            cut.append(lerp(a, b, (k - a[axis]) / (b[axis] - a[axis])))
                    if len(cut) == 2 and math.dist(*cut) > .15:
                        bar(p, "white2", cut[0], cut[1], .035, .10 if axis == 0 else .07)
                    k += step


def column():
    p = piece("Canopy_Column", "Canopy", "B", "Leaning tapered white column with five ring joints")
    a, b = (.16, -4.77, -2.62), (.70, -5.39, 2.08)

    def ring(t, extra=0.0):
        c, r = lerp(a, b, t), .345 - .128 * t + extra
        return [(c[0] + r * math.cos(i * math.pi / 16), c[1] + r * math.sin(i * math.pi / 16), c[2]) for i in range(32)]
    hull(p, "white", ring(0) + ring(1))
    for z in (1.34, .52, -.3, -1.13, -1.95):
        t = (z - a[2]) / (b[2] - a[2])
        hull(p, "joint", ring(t - .0015, .003) + ring(t + .0015, .003))


# ------------------------------------------------------------------ building
def facade():
    p = piece("Facade_BrickBlock", "Facade", "B", "Brick block between the entrance and the windows")
    brick(p, -3.95, -.08, 0, .55, -3.1, -.02)
    brick(p, -3.95, -.08, 0, .55, .13, .97, .3)
    p = piece("Facade_TerraceBand", "Facade", "B", "White edge band of the roof terrace")
    box(p, "white", -4.25, -.09, -.09, .5, -.01, .13)
    box(p, "white", -.09, 10.3, -.09, .5, 0, .2)
    p = piece("Facade_Fascia", "Facade", "B", "Dark strip above the windows")
    box(p, "black", -.08, 10.1, .02, .4, -.37, 0)
    p = piece("Facade_TerraceFloor", "Facade", "C", "Roof terrace floor; depth not measured")
    box(p, "concrete", -4.0, 11.4, .4, 4.45, .02, .2)
    box(p, "concrete", -4.0, 10.1, 4.45, 8.4, .02, .2)
    p = piece("Facade_WindowFrames", "Facade", "B", "Black window frames")
    mull = [-.06, .74, 1.55, 2.36, 3.18, 4.04, 4.85, 5.62, 6.45, 7.07, 7.65, 8.3, 8.95, 9.5, 10.07]
    for x in mull:
        box(p, "black", x - .035, x + .035, -.02, .1, -2.62, -.37)
    for z, h in ((-.40, .06), (-.92, .07), (-2.58, .1)):
        box(p, "black", -.08, 10.1, -.02, .1, z - h / 2, z + h / 2)
    g = piece("Facade_Glass", "Facade", "B", "Window glass, opaque dark: interior not modelled")
    box(g, "glass", -.06, 10.07, .05, .08, -2.55, -.4)
    box(p, "black", -.08, 10.1, 0, .12, -3.25, -2.58)
    b = piece("Facade_Blinds", "Facade", "B", "Pale blinds behind the glass; heights as photographed in 2017")
    for i, (x0, x1) in enumerate(zip(mull, mull[1:])):
        lows = (-1.42, -1.42, -1.42, -1.40, -1.38, -1.36, -.88, -2.5, -.88, -2.5, -2.5, -.88, -2.5, -2.5)
        box(b, "blind", x0 + .035, x1 - .035, .035, .06, -.88, -.43)
        if lows[i] < -.9:
            box(b, "blind", x0 + .035, x1 - .035, .035, .06, lows[i], -.955)
    p = piece("Facade_EndPier", "Facade", "C", "Brick at the uphill end of the windows, mostly hidden behind the free-standing wall")
    brick(p, 10.1, 11.55, 0, .5, -2.7, .2)
    brick(p, 10.1, 11.4, 0, 4.48, .2, .95)
    box(p, "white", 11.0, 11.46, .5, 4.54, 0, .2)
    brick(p, 11.0, 11.4, .5, 4.48, -2.7, 0)
    brick(p, 9.9, 10.1, 4.48, 8.4, .2, .95)
    p = piece("Facade_Core", "Facade", "D", "Hidden volume behind the windows; closes the building")
    box(p, "black", -.08, 11.0, .5, 4.4, -2.7, .02)
    box(p, "black", -.08, 10.05, 4.4, 8.4, -2.7, .02)
    p = piece("Terrace_Railing", "Facade", "B", "Grey posts, timber handrail and about nine wires")
    for x in range(0, 11):
        box(p, "steel", x - .025, x + .025, -.02, .03, .2, .82)
    for i in range(9):
        z = .28 + i * .06
        box(p, "steel", 0, 10.05, -.004, .004, z - .004, z + .004)
    box(p, "timber", -.05, 10.08, -.035, .035, .81, .85)
    p = piece("Terrace_Planter", "Facade", "C", "Low brick planter at the back of the terrace; position approximate")
    box(p, "brickplain", -1.6, 10.2, 5.2, 5.4, .2, .5)
    box(p, "grass", -1.6, 10.2, 5.4, 6.8, .2, .55)


def slabwall():
    p = piece("FreestandingWall", "Facade", "B", "Tall free-standing brick wall beside the walkway; thickness C")
    brick(p, 9.5, 12.04, -1.68, -1.28, -2.9, 2.72)


def wing():
    p = piece("Wing_SideWall", "LeftWing", "B", "Wing wall facing the entrance")
    brick(p, -7.65, -7.2, -4.35, -.75, -2.85, -.42)
    brick(p, -7.65, -7.2, 1.3, 10.5, -2.85, -.42)
    box(p, "brick", -7.65, -7.2, -.75, 1.3, -.62, -.42)
    brick(p, -7.65, -7.2, -4.35, 10.5, -.3, .18, .24)
    box(p, "brick", -7.6, -7.25, -4.2, 10.5, .28, .5)
    box(p, "black", -7.63, -7.17, -4.38, -.75, -3.1, -2.85)
    p = piece("Wing_Bands", "LeftWing", "B", "White horizontal bands around the wing")
    box(p, "white", -19.4, -7.14, -4.41, -3.9, -.42, -.3)
    box(p, "white", -7.65, -7.14, -4.41, 10.5, -.42, -.3)
    box(p, "white", -8.4, -7.14, -4.41, -3.9, .18, .28)
    box(p, "white", -7.65, -7.14, -4.41, 10.5, .18, .28)
    p = piece("Wing_Front", "LeftWing", "C", "Wing front: brick piers and a long window; seen at a shallow angle only")
    brick(p, -8.65, -7.2, -4.35, -3.9, -2.85, -.42)
    brick(p, -8.4, -7.2, -4.35, -3.95, -.3, .18, .24)
    box(p, "brick", -8.35, -7.25, -4.3, -3.95, .28, .5)
    brick(p, -19.3, -17.3, -4.35, -3.9, -2.85, -.42)
    box(p, "black", -19.33, -7.17, -4.38, -3.9, -3.1, -2.85)
    box(p, "glass", -17.3, -8.65, -4.2, -4.15, -2.85, -.42)
    for i in range(12):
        x = -17.3 + i * 8.65 / 11
        box(p, "black", x - .03, x + .03, -4.26, -4.15, -2.85, -.42)
    box(p, "black", -17.3, -8.65, -4.26, -4.15, -1.0, -.93)
    p = piece("Wing_UpperFloor", "LeftWing", "C", "Upper pavilion on the wing: roof slab, piers and wall; layout simplified")
    box(p, "concrete", -19.3, -7.65, -4.0, 3.0, -.42, -.05)
    box(p, "white", -18.9, -7.5, -4.5, 3.2, 1.83, 1.98)
    box(p, "black", -18.85, -7.55, -4.45, 3.15, 1.72, 1.83)
    for x in (-18.6, -16.2, -13.6):
        brick(p, x - .35, x + .35, -4.0, -3.4, -.05, 1.72)
    brick(p, -13.6, -7.65, -3.0, -2.6, -.05, 1.72)
    box(p, "black", -18.9, -13.6, -2.6, -2.5, -.05, 1.72)
    p = piece("Wing_Railing", "LeftWing", "C", "Railing in front of the upper pavilion")
    for i in range(11):
        x = -19.2 + i * 1.08
        box(p, "steel", x - .025, x + .025, -4.3, -4.25, -.3, .3)
    for i in range(7):
        z = -.22 + i * .07
        box(p, "steel", -19.2, -8.4, -4.279, -4.271, z - .004, z + .004)
    box(p, "timber", -19.2, -8.4, -4.31, -4.24, .29, .33)
    p = piece("Wing_Core", "LeftWing", "D", "Hidden volume behind the wing front")
    box(p, "black", -19.3, -7.65, -3.9, 3.0, -3.1, -.42)


def entrance():
    p = piece("Entrance_Steps", "Entrance", "B", "Dark steps running diagonally between the wing and the block; exact count estimated at four")
    a, b, top, bottom, k = (-7.2, -3.3), (-3.5, -.62), -2.6, -3.1, 4
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    ox, oy = dy / n, -dx / n
    for i in range(k):
        w, z = .215 * i, top - (top - bottom) / k * i
        q = [(a[0] + ox * w, a[1] + oy * w), (b[0] + ox * w, b[1] + oy * w), (-3.5, .3), (-7.2, .3)]
        hull(p, "granite", [(x, y, h) for x, y in q for h in (bottom - .1, z)])
    p = piece("Entrance_Floor", "Entrance", "C", "Paved floor under the canopy")
    hull(p, "paver", [(x, y, z) for x, y in ((-7.15, -3.2), (-3.95, -.88), (-3.95, 2.0), (-7.15, 2.0)) for z in (-3.1, -2.595)])
    p = piece("Entrance_Doors", "Entrance", "C", "Glazed doors in shadow: position and width estimated, no lettering reproduced")
    box(p, "glass", -7.5, -7.45, -.75, 1.3, -2.6, -.62)
    for y in (-.72, -.05, .62, 1.27):
        box(p, "black", -7.5, -7.4, y - .03, y + .03, -2.6, -.62)
    box(p, "glass", -7.2, -3.95, 2.0, 2.05, -2.6, -.6)
    for x in (-7.17, -6.4, -5.58, -4.76, -3.98):
        box(p, "black", x - .03, x + .03, 1.95, 2.05, -2.6, -.6)
    for z in (-.98, -.63, -2.57):
        box(p, "black", -7.2, -3.95, 1.95, 2.05, z - .03, z + .03)
    p = piece("Entrance_RearWall", "Entrance", "C", "Brick above the doors")
    brick(p, -7.2, -3.95, 2.0, 2.4, -.6, .5)
    brick(p, -3.95, -3.55, .5, 2.4, -3.1, -.02)
    p = piece("Entrance_LowWall", "Entrance", "B", "Low brick wall with dark base beside the steps")
    box(p, "brickplain", -7.2, -6.88, -3.9, -.85, -2.85, -2.12)
    box(p, "granite", -7.2, -6.85, -3.93, -.82, -2.12, -2.07)
    box(p, "granite", -7.2, -6.86, -3.92, -.85, -3.2, -2.85)


# ------------------------------------------------------------------ ground
def kerb_y(x):
    return -7.66 + (x - 8.5) * .055


ROAD = [(-9, -3.06), (-3.3, -2.94), (3.5, -2.24), (8.5, -1.55), (24.6, .93), (28.5, 1.5), (38, 2.8)]
COURT = [(3.0, -3.1), (8.6, -2.6)]


def ground(x, y):
    r = table(x, ROAD)
    if x > 8.5:
        return r
    t = min(1, max(0, (y + 7.7) / 4.4))
    return r + (table(x, COURT) - r) * t * t * (3 - 2 * t)


def grid(p, mat, xs, ys, fn, skirt=None):
    v = [(x, y(x) if callable(y) else y, 0) for x in xs for y in ys]
    v = [(x, y, fn(x, y)) for x, y, _ in v]
    n = len(ys)
    f = [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(len(xs) - 1) for j in range(n - 1)]
    surf(p, mat, v, f)


def span(a, b, step):
    n = max(1, round((b - a) / step))
    return [a + (b - a) * i / n for i in range(n + 1)]


def roads():
    p = piece("Ground_Forecourt", "Ground", "B", "Concrete forecourt; heights from kerb and step lines, cross-fall smoothed")
    grid(p, "forecourt", span(-26, 8.5, .75), span(-14.5, .1, .5), ground)
    p = piece("Ground_AccessRoad", "Ground", "B", "Darker road climbing about 15 percent")
    ys = [-12.7, -11.5, -10, -8.8, kerb_y]
    grid(p, "asphalt", span(8.5, 38, .75), ys, ground)
    p = piece("Ground_RedLine", "Ground", "B", "Faded red painted line on the forecourt")
    for a, b in zip(RED, RED[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy)
        ox, oy = -dy / n * .07, dx / n * .07
        m = max(1, round(n / .5))
        for i in range(m):
            s, e = lerp(a, b, i / m), lerp(a, b, (i + 1) / m)
            surf(p, "redline", [(x, y, ground(x, y) + .008) for x, y in
                                ((s[0] + ox, s[1] + oy), (s[0] - ox, s[1] - oy), (e[0] - ox, e[1] - oy), (e[0] + ox, e[1] + oy))], [(0, 1, 2, 3)])
    p = piece("Road_FarKerb", "Ground", "C", "Concrete edge wall on the far side of the road, one photo only")
    for x0, x1 in zip(span(8.5, 38, 1.5), span(8.5, 38, 1.5)[1:]):
        hull(p, "concrete", [(x, y, ground(x, -12) + h) for x in (x0, x1) for y in (-12.7, -12.88) for h in (-.4, .42)])


RED = [(8.56, -10.21), (3.55, -10.54), (0.25, -10.85), (-1.7, -11.01), (-2.93, -10.93), (-3.49, -10.62), (-4.04, -10.33), (-4.32, -10.02)]


def planter():
    rim = [(-3.37, -7.12, -2.57), (-3.26, -8.11, -2.56), (-1.25, -8.15, -2.44), (3.46, -7.83, -1.89), (3.33, -6.79, -2.0), (-.14, -3.81, -2.62)]
    cx, cy = .2, -6.6
    p = piece("Planter_Island", "Planters", "B", "White-edged planter around the column")
    inner = []
    for i, a in enumerate(rim):
        d = math.dist((a[0], a[1]), (cx, cy))
        k = 1 - .17 / d * 1.25
        inner.append((cx + (a[0] - cx) * k, cy + (a[1] - cy) * k, a[2]))
    for i in range(6):
        j = (i + 1) % 6
        q = [rim[i], rim[j], inner[i], inner[j]]
        hull(p, "white", [(x, y, z - h) for x, y, z in q for h in (0, .22)])
        hull(p, "concrete", [(x, y, h) for x, y, z in q for h in (min(ground(x, y) - .12, z - .3), z - .22)])
    g = piece("Planter_Island_Grass", "Planters", "B", "Lawn in the planter")
    v = [(x, y, z - .02) for x, y, z in inner]
    c = (cx, cy, -2.24)
    surf(g, "grass", v + [c], [(i, (i + 1) % 6, 6) for i in range(6)])


def window_planters():
    p = piece("Planter_Windows", "Planters", "B", "Low black planters in front of the block and windows")
    plants = []
    for q in ([(-3.6, -.75), (1.7, -.75), (1.7, -.08), (-3.6, -.08)], [(1.75, -.75), (2.5, -1.35), (4.2, -.85), (3.5, -.2)]):
        cx, cy = sum(a[0] for a in q) / 4, sum(a[1] for a in q) / 4
        for i in range(4):
            a, b = q[i], q[(i + 1) % 4]
            ins = [(x + (cx - x) * .08 / max(.3, abs(cx - x)) * 1.0, y + (cy - y) * .08 / max(.3, abs(cy - y))) for x, y in (a, b)]
            hull(p, "granite", [(x, y, z) for x, y in [a, b] + ins for z in (-3.2, -2.72)])
        plants.append(q)
    g = piece("Planter_Windows_Shrubs", "Planters", "B", "Low shrubs")
    for q in plants:
        cx, cy = sum(a[0] for a in q) / 4, sum(a[1] for a in q) / 4
        hull(g, "leaf", [(cx + (x - cx) * k, cy + (y - cy) * k, z) for x, y in q for k, z in ((.93, -2.78), (.8, -2.6))])
    p = piece("Timber_Deck", "Planters", "B", "Timber-coloured ramp along the windows; slope estimated")
    hull(p, "deck", [(x, y, z + h) for x, z in ((3.7, -3.02), (9.4, -2.62)) for y in (-1.6, -.06) for h in (-.25, 0)])


# ------------------------------------------------------------------ stepped walkway
# Wall and handrail corners matched between photos 1 and 3 to within 0-7 pixels. (X, wall-top Z, floor Z)
WALK = [(10.93, -1.15, -1.17), (12.4, -.42, -.64), (13.05, -.43, -.47), (14.65, .28, .03), (17.73, .35, .33),
        (18.65, .81, .56), (20.88, .84, .82), (21.95, 1.33, 1.08), (23.74, 1.36, 1.34), (24.65, 1.75, 1.5), (27.0, 1.8, 1.78)]
FLIGHTS = {0, 2, 4, 6, 8}
NEAR_TOP = [(8.8, -1.13), (12.92, -.42), (14.81, .30), (17.72, .35), (18.7, .81), (20.92, .86), (21.93, 1.33), (23.8, 1.36), (24.65, 1.75), (27, 1.8)]
RAIL = .42  # handrail above wall top
# Lower stair, solved from the 2021 overhead and 0:19 video frames plus the 2017 photos (Docs/REAL_ENTRANCE_RECONSTRUCTION.md).
# FA-FB far edge, NA-NB near edge (outer end to walkway bend). Between them: landing, flight (KICK to HEAD), upper landing.
FA, FB, NA, NB = (7.84, -3.08), (10.64, -5.88), (7.03, -3.96), (9.67, -6.85)
KICK, HEAD, FLOOR = .3, .8, -2.45  # FLOOR: height of the lower landing, hidden behind the near wall, estimated
WALL_END, RETURN_FOOT = (9.28, -1.61), (5.04, -3.99, -2.40)


def walk_far(x):
    return table(x, [(10.64, -5.88), (10.93, -5.8), (14.62, -5.61), (18.6, -5.35), (21.97, -5.18), (27, -5.0)])


def walk_near(x):
    return table(x, [(8.8, -6.95), (14.81, -6.87), (18.7, -6.66), (21.9, -6.5), (27, -6.3)])


def flight(p, mat, a, b, across, base):
    """Solid stair flight between two (x, y, z) edge points; across(t) gives the opposite edge point."""
    k = max(2, round((b[2] - a[2]) * UNIT_CM / 14.5))
    e1, f1 = lerp(a, b, 1), across(1)
    for s in range(k):
        z = a[2] + (b[2] - a[2]) * (s + 1) / k
        e0, f0 = lerp(a, b, s / k), across(s / k)
        hull(p, mat, [(q[0], q[1], h) for q in (e0, f0, e1, f1) for h in (a[2] - base, z)])


def walkway():
    p = piece("Walkway_StairsAndLandings", "Walkway", "B", "Alternating stair flights and landings; step count estimated")
    for i, ((x0, _, z0), (x1, _, z1)) in enumerate(zip(WALK, WALK[1:])):
        a, b = (x0, walk_far(x0), z0), (x1, walk_far(x1), z1)
        c, d = (x0, walk_near(x0)), (x1, walk_near(x1))
        if i in FLIGHTS:
            flight(p, "tread", a, b, lambda t: lerp(c, d, t), .5)
        else:
            hull(p, "tread", [(q[0], q[1], z - h) for q, z in ((a, z0), (c, z0), (b, z1), (d, z1)) for h in (0, .5)])
    p = piece("Walkway_LowerStair", "Walkway", "B", "Lower flight between two landings, turning down towards the windows; step count and lower landing height estimated (C)")
    top, low = -1.17, FLOOR
    flight(p, "tread", (*lerp(FA, FB, KICK), low), (*lerp(FA, FB, HEAD), top), lambda t: lerp(NA, NB, KICK + (HEAD - KICK) * t), .4)
    ends = [(10.93, walk_far(10.93)), (10.93, walk_near(10.93)), (8.95, walk_near(8.95))]
    for q, z in (([FA, NA, lerp(FA, FB, KICK), lerp(NA, NB, KICK)], low), ([lerp(FA, FB, HEAD), lerp(NA, NB, HEAD), FB, NB], top), ([FB, NB] + ends, top)):
        hull(p, "tread", [(x, y, h) for x, y in q for h in (z - .5, z)])
    out = (-.18, .18)  # one step below the lower landing, towards the windows
    hull(p, "tread", [(x + k * out[0], y + k * out[1], h) for x, y in (FA, NA) for k in (0, 1) for h in (-2.9, (low - 2.67) / 2 + .0)])
    p = piece("Walkway_LowerWalls", "Walkway", "B", "White walls on both sides of the lower stair and their end pieces")
    n = (.716, .70)  # across the stair, away from the road
    for a, b, far, w, rise, z in ((FA, FB, 1, .14, .05, -1.87), (NA, NB, -1, .2, 0, -1.93)):
        q = [(*lerp(a, b, t), h) for t, h in ((0, z), (KICK, z), (HEAD, top + rise), (1, top + rise))]
        for u, v in zip(q, q[1:]):
            hull(p, "white", [(x + far * n[0] * d, y + far * n[1] * d, h) for x, y, t in (u, v) for d in (0, w) for h in (t, t - 1.0)])
    hull(p, "white", [(x + d * .7, y - d * .7, h) for x, y in (FA, WALL_END) for d in (0, .16) for h in (-1.87, -2.8)])
    hull(p, "white", [(x, y - d, h) for x, y, t in ((*NA, -1.93), RETURN_FOOT) for d in (0, .26) for h in (t, -2.95)])
    p = piece("Walkway_FarWall", "Walkway", "B", "Zigzag white side wall under the handrail")
    for (x0, t0, f0), (x1, t1, f1) in zip(WALK, WALK[1:]):
        hull(p, "white", [(x, walk_far(x) + w, z) for x, t, f in ((x0, t0, f0), (x1, t1, f1)) for w in (0, .14) for z in (t, f - .7)])
    hull(p, "white", [(x, y + w, z) for x, y in (FB, (10.93, walk_far(10.93))) for w in (0, .14) for z in (-1.12, -1.8)])
    p = piece("Walkway_NearWall", "Walkway", "B", "Zigzag white side wall next to the planting strip")
    for (x0, t0), (x1, t1) in zip(NEAR_TOP, NEAR_TOP[1:]):
        hull(p, "white", [(x, walk_near(x) - w, z) for x, t in ((x0, t0), (x1, t1)) for w in (0, .16) for z in (t, t - 1.1)])
    p = piece("Walkway_Handrail", "Walkway", "B", "Timber handrail on grey posts, far side only")
    pts = [(*WALL_END, -1.8), (*FA, -1.8), (*lerp(FA, FB, KICK), -1.8), (*lerp(FA, FB, HEAD), -.75), (*FB, -.75)] + [(x, walk_far(x), t + RAIL) for x, t, f in WALK]
    pts = [(x + .04, y + .07, z) for x, y, z in pts]
    for a, b in zip(pts, pts[1:]):
        bar(p, "timber", a, b, .075, .05)
        m = max(1, round(math.dist(a, b) / 1.3))
        for i in range(m):
            q = lerp(a, b, i / m)
            box(p, "steel", q[0] - .03, q[0] + .03, q[1] - .03, q[1] + .03, q[2] - (RAIL + .12 if q[2] > -1.7 else .1), q[2] - .04)

    p = piece("Kerb_Wall", "Walkway", "B", "Long white wall between the road and the walkway planting")
    q = piece("Kerb_Planting", "Walkway", "B", "Grass strip behind the kerb wall")
    xs = span(8.5, 27.0, 1.55)

    def kt(x): return -1.16 + (x - 8.5) * .153
    for x0, x1 in zip(xs, xs[1:]):
        hull(p, "white", [(x, kerb_y(x) + d, z) for x in (x0, x1) for d in (0, .15) for z in (kt(x), ground(max(x, 8.51), -9) - .3)])
        hull(q, "grass", [(x, y, z) for x in (x0, x1) for y in (kerb_y(x) + .15, walk_near(x) - .14) for z in (kt(x) - .03, kt(x) - .5)])
    p = piece("Kerb_ReturnWall", "Walkway", "B", "White wall running from the kerb corner down to the window court; concrete base showing")
    a, b = (8.5, kerb_y(8.5), -1.16), RETURN_FOOT
    for m, z0, z1, d0 in (("white", 0, -.33, 0), ("concrete", -.33, -.8, .02)):
        hull(p, m, [(x + .66 * d, y + .63 * d, z + h) for x, y, z in (a, b) for d in (d0, .16) for h in (z0, z1)])
    hull(p, "white", [(x, y, z) for x, y in ((8.5, kerb_y(8.5)), (8.95, kerb_y(8.95)), (8.95, -6.95), (8.7, -7.2)) for z in (-1.15, -1.6)])
    p = piece("Kerb_LowerPlanting", "Walkway", "B", "Grass between the return wall and the lower stair")
    bed = [(8.7, -7.1, -1.25), (*NB, -1.27), (*lerp(NA, NB, HEAD), -1.3), (*NA, -2.12), (5.4, -4.15, -2.5)]
    hull(p, "grass", [(x, y, z - h) for x, y, z in bed for h in (0, .4)])


def hillside():
    p = piece("Hill_LowerGrass", "Ground", "C", "Grass between the walkway and the brick retaining walls")

    def z(x, y):
        a = table(x, [(7.84, -1.95), (8.68, -1.95), (10.08, -1.2), (10.64, -1.2)] + [(q[0], q[1] - .08) for q in WALK])
        b = table(x, [(7.84, -1.95), (9.5, -1.95), (12.1, -1.15), (21, -.6), (27, -.1), (38, 1.6)])
        t = (y - edge(x)) / max(.02, back(x) - edge(x))
        return a + (b - a) * min(1, max(0, t))
    def edge(x): return FA[1] + (x - FA[0]) * (FB[1] - FA[1]) / (FB[0] - FA[0]) if x < FB[0] else walk_far(x)
    def back(x): return min(-1.62, FA[1] - .1 + (x - FA[0]) * 1.02)  # ends at the wall that runs to the free-standing wall
    far = [(lambda x, k=k: edge(x) + .1 + (back(x) - edge(x) - .1) * k) for k in (0, .33, .66, 1)]
    grid(p, "grass", [8.0, 8.35, 8.7, 9.28, 9.6, 10.08, 10.64, 10.93] + [q[0] for q in WALK[1:]], far, z)
    p = piece("Hill_RetainingWalls", "Ground", "C", "Two stepped brick retaining walls with planting, simplified")
    for y, t0, t1 in ((-1.62, -.62, .16), (-1.0, -.22, .62)):
        hull(p, "brickplain", [(x, y + d, h) for x, t in ((12.04, t0), (22.6, t1 + .11)) for d in (0, .2) for h in (t, -1.6)])
    hull(p, "leaf", [(x, y, z + h) for x, z in ((12.1, -.66), (21.3, .12)) for y in (-1.42, -1.0) for h in (0, .09)])
    brick(p, 11.75, 12.0, -1.25, 8.4, -2.7, -.25)
    p = piece("Hill_UpperGrass", "Ground", "D", "Hillside beyond the retaining walls; real contours unknown")
    up = [-.8, 3, 8, 16]
    grid(p, "grass", span(12, 38, 2), up, lambda x, y: table(x, [(12, -.27), (21.3, .57), (38, 2.8)]) + max(0, y) * .02)
    def upper(x, y): return table(x, [(12, -.27), (21.3, .57), (38, 2.8)]) if y > -2 else table(x, ROAD) if x > 27 or y < -6 else z(x, y)
    grid(p, "grass", span(21.3, 27, 1.9), [lambda x: walk_far(x) + .1, -3, -.8], upper)
    grid(p, "grass", [27, 28.5, 31, 34.5, 38], [lambda x: kerb_y(x) - .1, lambda x: walk_far(x) + .1, -3, -.8], upper)
    hull(p, "grass", [(21.3 + d, y, h) for d in (0, .1) for y, t in ((walk_far(21.3) + .1, upper(21.3, walk_far(21.3) + .1)), (-3, upper(21.3, -3)), (-.8, .57)) for h in (t - .01, -1.2)])  # closes the step down to the lower grass
    p = piece("Ground_Surroundings", "Ground", "D", "Plain grass around the scene; not based on evidence")
    grid(p, "grass", [-60, -26], [-45, -20, .1, 40], lambda x, y: -3.12)
    grid(p, "grass", span(-26, 8.5, 1.5), [-45, -20, -14.5], lambda x, y: table(x, [(1, -3.12), (8.5, -1.65)]) if y < -15 else ground(x, y) - .01)
    grid(p, "grass", span(8.5, 38, 1.5), [-45, -20, -12.88], lambda x, y: ground(x, -12) - (.1 if y > -13 else .1 + (x - 8.5) * .13))
    grid(p, "grass", [-26, -14.6], [-14.5, -7], lambda x, y: -3.02)
    p = piece("Road_FarHedge", "Ground", "C", "Hedge behind the far kerb, one photo only")
    for x0, x1 in zip(span(8.5, 38, 1.5), span(8.5, 38, 1.5)[1:]):
        hull(p, "leaf", [(x, y, ground(x, -12) + h) for x in (x0, x1) for y, h in ((-12.9, -.1), (-13.5, -.1), (-12.95, .4), (-13.4, .4))])
    p = piece("Ground_CourtFloor", "Ground", "D", "Paving behind the free-standing wall, hidden in all photos")
    grid(p, "grass", [-26, -19.3, -7.6, 12], [3, 40], lambda x, y: -3.12)
    grid(p, "forecourt", [8.5, 12.0], [-1.5, .1], lambda x, y: -2.62)
    grid(p, "forecourt", [8.5, 9.4], [-2.6, -1.5], lambda x, y: -2.62)


def street():
    p = piece("Utility_Pole", "Street", "B", "Concrete electricity pole with crossarms and lamp, wires omitted; top height C")
    x, y, z = 17.0, -12.72, table(17.0, ROAD) - .1

    def ring(h, r): return [(x + r * math.cos(i * math.pi / 6), y + r * math.sin(i * math.pi / 6), h) for i in range(12)]
    hull(p, "concrete", ring(z, .15) + ring(7.0, .085))
    for h, w in ((6.84, .65), (6.13, .6)):
        box(p, "black", x - .04, x + .04, y - w, y + w, h - .04, h + .04)
        for d in (-w * .9, 0, w * .9):
            box(p, "black", x - .06, x + .06, y + d - .06, y + d + .06, h + .04, h + .2)
    box(p, "steel", x - .02, x + .02, y, y + .4, 3.75, 3.79)
    box(p, "lamp", x - .1, x + .1, y + .3, y + .5, 3.56, 3.75)
    p = piece("Banana_Plant", "Planters", "B", "Young banana plant seen in the planter in 2017; leaves simplified")
    bx, by, bz = 1.05, -6.2, -2.3
    hull(p, "leaf2", [(bx + r * math.cos(i), by + r * math.sin(i), h) for i in range(6) for r, h in ((.05, bz), (.03, bz + .75))])
    for i, (a, l, up) in enumerate(((.3, .55, .5), (1.7, .42, .8), (2.9, .5, .45), (4.0, .35, .85), (5.2, .55, .3))):
        c, s = math.cos(a), math.sin(a)
        pts = [(bx, by, bz + .5, .02), (bx + c * l * .4, by + s * l * .4, bz + .5 + up * .75, .11), (bx + c * l * .8, by + s * l * .8, bz + .5 + up * .85, .12),
               (bx + c * l * 1.15, by + s * l * 1.15, bz + .5 + up * .6, .01)]
        v = [(x - s * w * k, y + c * w * k, h + abs(k) * .03) for x, y, h, w in pts for k in (-1, 0, 1)]
        surf(p, "leaf2", v, [(3 * r + k, 3 * r + 3 + k, 3 * r + 4 + k, 3 * r + 1 + k) for r in range(3) for k in range(2)])


for fn in (canopy, column, facade, slabwall, wing, entrance, roads, planter, window_planters, walkway, hillside, street):
    fn()

if __name__ == "__main__":
    names = [p["name"] for p in PIECES]
    assert len(set(names)) == len(names) and all(p["solids"] and p["grade"] in "BCD" for p in PIECES)
    print(len(PIECES), "pieces,", sum(len(p["solids"]) for p in PIECES), "solids; grades", {g: sum(p["grade"] == g for p in PIECES) for g in "BCD"})
