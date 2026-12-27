"""Zone 1 beyond the entrance: playing field, guard house, EDU letters bank, garden, potted path and stone EDU sign. Plain data.
Same axes and units as ../EDU_RealEntrance/entrance_geometry.py (X north, Y west, Z up, 1 unit = 1.45 m ESTIMATED).
Positions: V1 0:37 overhead. Heights: V1 0:10 and 0:13, cameras solved from the entrance model. Details: Docs/CAMPUS_ZONE_1_FIELD.md.
Grades as for the entrance: B seen clearly, C estimated, D assumed. Self-check: python3 -B field_zone.py"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "EDU_RealEntrance"))
import entrance_geometry as G
from entrance_geometry import box, grid, ground, hull, lerp, piece, span, table

N0, R = len(G.PIECES), random.Random(7)
ROOF_Z, FLOOR_Z, FAR = .31, -1.55, -40.5                     # guard house roof edge, its floor, east end of this zone
HOUSE = (8.2, 15.7, -21.45, -13.85)                         # roof outline x0 x1 y0 y1
PATH_N = [(-24.2, 7.5), (-31.9, 5.04), (FAR, 2.3)]          # (y, x) of the path edges; beyond -32 the line is continued, not seen from above
PATH_S = [(-24.2, 7.05), (-32.1, 3.63), (FAR, .6)]
PY = [-24.2, -25.8, -27.4, -29.1, -30.5, -31.9, -33.5, -35, -36.5, -38, FAR]


def field_z(x, y=0):
    """Falls to the south. East of the letters the contours follow the path, because V1 0:13 shows the bank wall nearly level."""
    if y < -24.2:
        x += 7.05 - edge(PATH_S, max(y, -32.1))
    return table(x, [(-26, -3.09), (-9, -3.07), (-3.3, -2.95), (1, -2.5), (4.4, -2.08), (6, -1.86), (7.4, -1.6), (9, -1.58)])


def edge(line, y):
    pts = sorted(line)
    return table(y, pts)


def bank_z(x, y):
    """Letters bank, then a gentle hillside. Slope of the bank from the letters in V1 0:13; everything above it is assumed."""
    d = (x - edge(PATH_N, y)) * .95
    h = field_z(edge(PATH_N, y), y) + .3 + (.5 * d if d < 3.4 else 1.7 + .05 * (d - 3.4))
    t = min(1, max(0, (-13.2 - y) / 9))
    return h if x < 15.7 else ground(x, -12) - .12 + (h - ground(x, -12) + .12) * t


def blob(p, mat, x, y, z, r, h, n=7):
    """Low-poly rounded shape standing on z."""
    pts = [(x + r * s * math.cos(a), y + r * s * math.sin(a), z + h * k) for k, s in ((0, .55), (.3, 1), (.65, .92), (.92, .5))
           for a in [math.tau * (i + k) / n for i in range(n)]]
    hull(p, mat, pts + [(x, y, z + h)])


def sprig(p, mat, x, y, z, r, h, n=9):
    """Generic pot plant: narrow leaves fanning out."""
    for i in range(n):
        a, t = i * 2.4 + x * 7, h * (.6 + .4 * R.random())
        c, s, o = math.cos(a), math.sin(a), r * (.4 + .8 * R.random())
        hull(p, mat, [(x, y, z), (x + c * o * .55 - s * .045, y + s * o * .55 + c * .045, z + t * .62), (x + c * o * .55 + s * .045, y + s * o * .55 - c * .045, z + t * .62),
                      (x + c * o * .7, y + s * o * .7, z + t * .55), (x + c * o, y + s * o, z + t)])


def letter(p, mat, ch, o, right, up, out, w, h, t):
    """Block letter: o = lower left corner, right/up/out = direction vectors."""
    def bar(pts):
        hull(p, mat, [tuple(o[i] + right[i] * a * w + up[i] * b * h + out[i] * c for i in range(3)) for a, b in pts for c in (0, t)])
    s, v = .3, .2
    if ch == "E":
        bar([(0, 0), (s, 0), (s, 1), (0, 1)])
        for b, e in ((0, 1), (.4, .9), (.8, 1)):
            bar([(s, b), (e, b), (e, b + v), (s, b + v)])
    elif ch == "D":
        bar([(0, 0), (s, 0), (s, 1), (0, 1)])
        bar([(s, 0), (.68, 0), (.62, v), (s, v)]); bar([(s, 1), (.68, 1), (.62, 1 - v), (s, 1 - v)])
        bar([(.68, 0), (1, .28), (1 - s, .36), (.62, v)]); bar([(.68, 1), (1, .72), (1 - s, .64), (.62, 1 - v)])
        bar([(1, .28), (1, .72), (1 - s, .64), (1 - s, .36)])
    else:
        bar([(0, .25), (s, .3), (s, 1), (0, 1)]); bar([(1, .25), (1 - s, .3), (1 - s, 1), (1, 1)])
        bar([(0, .25), (.25, 0), (.4, v), (s, .3)]); bar([(1, .25), (.75, 0), (.6, v), (1 - s, .3)])
        bar([(.25, 0), (.75, 0), (.6, v), (.4, v)])


def field():
    p = piece("Field_Grass", "Field", "B", "Playing field. Outline from overhead view; gentle fall to the south from angled views, unevenness not modelled")
    xs = sorted({round(-26 + i * .47, 3) for i in range(61) if -26 + i * .47 < 2.3} | {-9, -3.3, 1, 2.3})
    ys = [FAR + (-14.12 - FAR) * i / 56 for i in range(57)]
    v = [(x, y, field_z(x, y) + .02) for x in xs for y in ys]
    n = len(ys)

    def cover(x, y):                                                    # worn, dry middle seen in V1; its outline is simplified
        a = math.atan2(y + 24.5, x + 6)
        d = math.hypot((x + 6) / 4.2, (y + 24.5) / 7.5) + .12 * math.sin(3 * a + 1) + R.uniform(-.16, .16)
        return "dryground" if d < .72 else "drygrass" if d < 1.25 else "fieldgrass"
    faces = {}
    for i in range(len(xs) - 1):
        for j in range(n - 1):
            faces.setdefault(cover(xs[i], ys[j]), []).append((i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1))
    for m, fs in faces.items():
        used = sorted({q for f in fs for q in f}); at = {q: k for k, q in enumerate(used)}
        G.surf(p, m, [v[q] for q in used], [tuple(at[q] for q in f) for f in fs])
    # north part: up to the path edge in the east, up to the guard house in the west
    grid(p, "fieldgrass", [2.3, 3.5, 4.4, 5.5, 6.4, 7.05, 7.7], [-24.9, -24.2, -20, -17, -14.12], lambda x, y: field_z(x, y) + .02)
    for y0, y1 in zip(span(FAR, -24.2, 1.5), span(FAR, -24.2, 1.5)[1:]):
        a, b = max(2.3, edge(PATH_S, y0)), max(2.3, edge(PATH_S, y1))
        G.surf(p, "fieldgrass", [(x, y, field_z(x, y) + .02) for x, y in ((2.3, y0), (a, y0), (b, y1), (2.3, y1))], [(0, 1, 2, 3)])
    p = piece("Field_SteppingStones", "Field", "B", "Line of pale paving stones from the road wall to the letters bank; count about 26")
    a, b = (3.54, -14.39), (7.21, -24.02)
    ux, uy = (b[0] - a[0]) / 10.31, (b[1] - a[1]) / 10.31
    for i in range(26):
        x, y = lerp(a, b, i / 25)
        hull(p, "stone", [(x + ux * s * .11 - uy * t * .2, y + uy * s * .11 + ux * t * .2, field_z(x) + h) for s in (-1, 1) for t in (-1, 1) for h in (-.02, .045)])


def road_wall():
    p = piece("RoadWall_Extension", "RoadWall", "B", "White wall with a clipped hedge, continuing the road edge down to the stepping stones")
    q = piece("RoadWall_Hedge", "RoadWall", "B", "Clipped hedge on the road wall")
    f = lambda x: -13.23 + (x - 3.65) * .09
    for x0, x1 in zip(span(3.65, 8.5, 1.2), span(3.65, 8.5, 1.2)[1:]):
        for d in (0, -.36):
            hull(p, "kerb", [(x, f(x) + d - e, h) for x in (x0, x1) for e in (0, .08) for h in (field_z(x) - .2, ground(x, -12) + .32)])
        hull(q, "leaf", [(x, f(x) - e, h) for x in (x0 + .12, x1) for e in (.08, .36) for h in (ground(x, -12), ground(x, -12) + .62)])
    hull(p, "kerb", [(x, f(3.65) - e, h) for x in (3.57, 3.65) for e in (0, .44) for h in (field_z(3.6) - .2, ground(3.65, -12) + .32)])


def guard_house():
    x0, x1, y0, y1 = HOUSE
    p = piece("GuardHouse_Walls", "GuardHouse", "B", "Front: four brick piers seen in V1 0:13 and 0:10. Side and back walls estimated (C)")
    for a, b in ((-21.44, -21.08), (-18.88, -18.16), (-16.2, -15.8), (-14.55, -14.1)):
        G.brick(p, 8.4, 8.85, a, b, FLOOR_Z - .1, ROOF_Z - .18)
    for a, b, c, d in ((8.85, 15.4, -21.44, -21.24), (8.85, 15.4, -14.3, -14.1), (15.2, 15.4, -21.24, -14.3)):
        G.brick(p, a, b, c, d, FLOOR_Z - .1, ROOF_Z - .18)
    p = piece("GuardHouse_Roof", "GuardHouse", "B", "Flat concrete roof with a planted lawn inside a raised edge")
    box(p, "kerb", x0, x1, y0, y1, ROOF_Z - .18, ROOF_Z)
    a0, a1, b0, b1 = 8.9, 15.1, -20.9, -14.65
    for q in ((a0, a0 + .1, b0, b1), (a1 - .1, a1, b0, b1), (a0, a1, b0, b0 + .1), (a0, a1, b1 - .1, b1)):
        box(p, "kerb", *q, ROOF_Z, ROOF_Z + .26)
    box(p, "fieldgrass", a0 + .1, a1 - .1, b0 + .1, b1 - .1, ROOF_Z, ROOF_Z + .16)
    p = piece("GuardHouse_RoofPlants", "GuardHouse", "C", "Trailing growth along the roof edge, simplified")
    for i in range(26):
        blob(p, "leaf", 8.42 + R.random() * .25, y0 + .15 + i * .285, ROOF_Z - .02, .2, .12 + R.random() * .12, 6)
    p = piece("GuardHouse_Front", "GuardHouse", "B", "Orange door, roller shutter and dark glazed room; use of the rooms unknown")
    box(p, "shutter", 8.92, 8.97, -21.1, -18.86, FLOOR_Z, ROOF_Z - .18)
    for i in range(16):
        z = FLOOR_Z + .04 + i * .1
        box(p, "shutter", 8.89, 8.92, -21.08, -18.88, z, z + .06)
    box(p, "white", 8.85, 9.9, -16.0, -15.9, FLOOR_Z, ROOF_Z - .18)
    box(p, "white", 9.8, 9.9, -18.3, -15.9, FLOOR_Z, ROOF_Z - .18)
    box(p, "white", 8.85, 9.9, -18.4, -18.3, FLOOR_Z, ROOF_Z - .18)
    box(p, "orange", 9.72, 9.8, -18.25, -16.9, FLOOR_Z, FLOOR_Z + 1.42)
    for i in range(6):
        box(p, "timber", 9.7, 9.72, -17.75, -17.4, FLOOR_Z + .85 + i * .07, FLOOR_Z + .89 + i * .07)
    box(p, "glass", 8.95, 9.0, -15.82, -14.52, FLOOR_Z, ROOF_Z - .18)
    for y in (-15.8, -15.17, -14.56):
        box(p, "black", 8.9, 9.02, y - .03, y + .03, FLOOR_Z, ROOF_Z - .18)
    p = piece("GuardHouse_Floor", "GuardHouse", "B", "Concrete floor, slightly above the grass")
    box(p, "concrete", 7.65, 15.4, -21.44, -14.1, FLOOR_Z - .4, FLOOR_Z)
    p = piece("GuardHouse_Planters", "GuardHouse", "B", "Two dark green tubs with yellow-leaved plants")
    for y in (-18.75, -21.9):
        tub(p, "potgreen", 7.25, y, field_z(7.25), .2, .27)
        sprig(p, "yellowleaf", 7.25, y, field_z(7.25) + .22, .42, .62, 16)


def tub(p, mat, x, y, z, r, h):
    hull(p, mat, [(x + s * math.cos(a), y + s * math.sin(a), z + k) for s, k in ((r * .74, 0), (r, h)) for a in [math.tau * i / 8 for i in range(8)]])


def letters_bank():
    p = piece("Bank_Hillside", "LettersBank", "C", "Grass bank with the letters (seen), and assumed hillside above it")
    ys = [FAR, -38.5, -36.5, -34.5, -33, -31.9, -30.6, -29.3, -28, -26.7, -25.5, -24.3]
    steps = [0, .9, 1.8, 2.7, 3.58, 6, 10, 16, 26, 36]                     # the last one always reaches the zone edge, x = 38
    ns = [(lambda y, d=d: min(38, edge(PATH_N, y) + d)) for d in steps]
    v = [(f(y), y, bank_z(f(y), y)) for y in ys for f in ns]
    k = len(ns)
    for i in range(len(ys) - 1):                                         # grass only around the letters, dark ground cover elsewhere
        for j in range(k - 1):
            G.surf(p, "grass" if j < 4 and ys[i] >= -29.3 else "leaf", [v[q] for q in (i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1)], [(0, 1, 2, 3)])
    grid(p, "leaf", [7.5, 8.4, 9.3, 10.2, 11.08, 13, 15.7, 18, 21, 24, 27, 30, 34, 38], [-24.3, -23, -21.45], bank_z)
    for y0, y1 in ((-24.4, -22.9), (-22.9, -21.3)):                      # face between the field and the planted bank beside the guard house
        hull(p, "leaf", [(x, y, z) for y in (y0, y1) for x, z in ((7.3, field_z(7.3) - .2), (8.0, field_z(7.3) - .2), (7.3, field_z(7.3) + .05), (8.0, bank_z(8.0, y) + .02))])
    grid(p, "leaf", [7.6, 8.5, 10, 12, 14, 15.7], [-14.3, -12.88], lambda x, y: ground(x, -12) - .12 if y > -13 else field_z(x) + .02)   # strip beside the guard house
    grid(p, "grass", [15.7, 18, 21, 24, 27, 30, 34, 38], [-21.45, -18, -15, -12.9], bank_z)
    p = piece("Bank_Wall", "LettersBank", "B", "Low white wall below the letters bank")
    for y0, y1, h in ((-24.3, -29.35, .3), (-29.35, FAR, .16)):
        pts = [y0] + [y for y in PY if y1 < y < y0] + [y1]
        for a, b in zip(pts, pts[1:]):
            hull(p, "kerb", [(edge(PATH_N, y) + d, y, z) for y in (a, b) for d in (-.05, .12) for z in (field_z(edge(PATH_N, y), y) - .3, field_z(edge(PATH_N, y), y) + h)])
    p = piece("Bank_Path", "LettersBank", "B", "Concrete path below the bank; east of the overhead view its line is continued by estimate")
    for a, b in zip(PY, PY[1:]):
        G.surf(p, "concrete", [(x, y, field_z(x, y) + .05) for y in (a, b) for x in (edge(PATH_S, y), edge(PATH_N, y))], [(0, 1, 3, 2)])
    p = piece("Bank_EDU_Letters", "LettersBank", "B", "White EDU letters lying on the bank. Positions solved from V1 0:13 and 0:37")
    e, u = (9.0, -25.5), (7.95, -28.45)
    n = math.dist(e, u)
    right = ((u[0] - e[0]) / n, (u[1] - e[1]) / n, 0)
    d = (-right[1], right[0])
    if d[0] < 0: d = (-d[0], -d[1])
    for ch, s, w in (("E", 0, .7), ("D", 1.13, .77), ("U", 2.33, .8)):
        a = lerp(e, u, s / n)
        z0, z1 = bank_z(*a), bank_z(a[0] + d[0] * .9, a[1] + d[1] * .9)
        up = (d[0] * .9, d[1] * .9, z1 - z0)
        letter(p, "kerb", ch, (a[0], a[1], z0 - .03), right, up, (0, 0, 1), w, 1, .13)
    p = piece("Bank_Planting", "LettersBank", "B", "Clipped bushes above the letters, dark ground cover, yellow and green hedge, flower row; plant shapes simplified")
    for i in range(6):
        y = -24.9 - i * .8
        x = edge(PATH_N, y) + 3.3
        blob(p, "leaf", x, y, bank_z(x, y) - .05, .42, .5)
    for i in range(90):
        y = -30.0 - R.random() * 10.2 if i < 60 else -21.8 - R.random() * 2.3
        x = edge(PATH_N, max(FAR, y)) + .5 + R.random() * 2.9
        blob(p, "leaf", x, y, bank_z(x, y) - .12, .6 + R.random() * .3, .4, 7)
    for a, b in zip(span(-29.5, FAR, 1.6), span(-29.5, FAR, 1.6)[1:]):
        q = lambda y: edge(PATH_N, y) + .14
        for m, z0, z1, w in (("leaf", -.05, .42, .3), ("yellowleaf", .42, .58, .36)):
            hull(p, m, [(q(y) + d, y, field_z(q(y), y) + z) for y in (a, b) for d in (0, w) for z in (z0, z1)])
    for i in range(40):
        y = -24.6 - i * .385
        x = edge(PATH_S, y) - .22
        blob(p, "leaf", x, y, field_z(x, y), .22, .2 + R.random() * .1, 6)
        if i % 2: blob(p, "flower", x - .04, y + .1, field_z(x, y) + .17, .09, .12, 5)
    for y in (-24.9, -27.2, -29.6):
        x = edge(PATH_S, y) - .55
        blob(p, "leaf", x, y, field_z(x, y), .32, .62)
    p = piece("Bank_FlagPoles", "LettersBank", "B", "Two poles with red and white bands, and two short lamps. The flag itself is left out")
    for y in (-24.75, -29.0):
        x = edge(PATH_N, y) + .25
        z = bank_z(x, y)
        for i in range(12):
            hull(p, "redpaint" if i % 2 else "white", [(x + .025 * math.cos(a), y + .025 * math.sin(a), z + (i + k) * .33) for k in (0, 1) for a in [math.tau * j / 6 for j in range(6)]])
        box(p, "black", x - .03, x + .03, y + .15, y + .21, z - .1, z + .6)


def garden():
    p = piece("Garden_Hedges", "Garden", "B", "Hedge around the garden at the south edge of the field; open towards the field")
    c = [(-14.6, -27.0), (-20.6, -27.1), (-22.0, -16.9), (-14.4, -16.2)]
    for a, b, m, h in ((c[0], c[1], "yellowleaf", .55), (c[1], c[2], "leaf", .75), (c[2], c[3], "yellowleaf", .55)):
        n = max(1, round(math.dist(a, b) / 1.5))
        nx, ny = (b[1] - a[1]) / math.dist(a, b), -(b[0] - a[0]) / math.dist(a, b)
        for i in range(n):
            u, v = lerp(a, b, i / n), lerp(a, b, (i + 1) / n)
            hull(p, m, [(q[0] + nx * w, q[1] + ny * w, field_z(q[0]) + z) for q in (u, v) for w in (-.2, .2) for z in (0, h)])
    p = piece("Garden_Beds", "Garden", "B", "Flower rows and clipped round bushes; number of plants simplified")
    for i in range(26):
        for j in range(3):
            x, y = -14.7 - j * .42 - .02 * i, -16.7 - i * .39
            blob(p, "leaf", x, y, field_z(x), .2, .2 + R.random() * .08, 5)
            if (i + j) % 3 == 0: blob(p, "yellowleaf", x, y, field_z(x) + .18, .07, .09, 5)
    for x, y, r, h in ((-17.8, -24.1, .5, .95), (-17.6, -22.0, .48, .55), (-17.7, -19.3, .42, .95)):
        blob(p, "leaf", x, y, field_z(x), r, h, 10)
    blob(p, "leaf", -17.6, -22.0, field_z(-17.6) + .5, .3, .5, 9)
    p = piece("Boundary_SouthWall", "Garden", "C", "Plain concrete boundary wall; height estimated")
    box(p, "concrete", -23.75, -23.55, FAR, -6.1, -3.3, -2.25)


def sign_path():
    p = piece("SignPath_Paving", "SignPath", "B", "Concrete path from the forecourt to the sign")
    G.surf(p, "concrete", [(x, y, -3.045) for x, y in ((-11.8, -12.0), (-11.8, -10.05), (-20.5, -10.05), (-20.5, -12.0))], [(0, 1, 2, 3)])
    for x in (-13.6, -15.6, -17.3, -18.9):
        box(p, "joint", x - .01, x + .01, -12.0, -10.05, -3.06, -3.043)
    p = piece("SignPath_Beds", "SignPath", "B", "Planting beds on both sides of the path")
    for a, b in ((-14.12, -12.0), (-10.05, -7.7)):
        box(p, "dryground", -20.4, -11.8, a, b, -3.2, -3.035)
    p = piece("SignPath_Pots", "SignPath", "B", "Rows of potted plants. Rows are observed; each plant is generic")
    pots = ["potgreen", "potblue", "potred"]
    for side, y0 in ((-1, -12.2), (1, -9.85)):
        for j in range(3):
            for i in range(14):
                x, y = -12.1 - i * .43 + R.uniform(-.06, .06), y0 + side * j * .42 + R.uniform(-.05, .05)
                r = .1 + .05 * R.random()
                tub(p, R.choice(pots), x, y, -3.04, r, r * 1.5)
                m = R.choice(["leaf", "leaf", "leaf", "yellowleaf", "redleaf"])
                sprig(p, m, x, y, -3.04 + r * 1.4, r * 1.7, .3 + R.random() * .5)
    for x, y, r, h in ((-18.6, -13.5, .42, .8), (-18.7, -8.6, .42, .8), (-19.8, -13.6, .35, .6), (-19.8, -8.5, .35, .6)):
        blob(p, "leaf", x, y, -3.04, r, h, 9)
    p = piece("EdgePots", "SignPath", "B", "Five round clipped bushes in dark green pots along the forecourt edge")
    for x in (-6.55, -7.58, -8.79, -9.92, -11.03):
        tub(p, "potgreen", x, -14.4, field_z(x), .24, .36)
        blob(p, "leaf", x, -14.4, field_z(x) + .32, .32, .56, 9)
    p = piece("EDU_StoneSign", "SignPath", "B", "Dark stone block on steps with metal EDU letters. Plan size from V1 0:37, heights from V1 0:28")
    for i in range(4):
        box(p, "brownstone", -23.0, -20.4 - i * .3, -13.05 + i * .16, -9.25 - i * .16, -3.1, -2.93 + i * .11)
    box(p, "brownstone", -22.55, -22.05, -12.42, -9.88, -2.6, -1.78)
    box(p, "steel", -22.58, -22.0, -12.46, -9.84, -1.78, -1.74)
    y = -12.19
    for ch, w in (("E", .54), ("D", .66), ("U", .64)):                 # read from the north: left is east
        letter(p, "metal", ch, (-22.25, y, -1.74), (0, 1, 0), (0, 0, 1), (.14, 0, 0), w, .93, 1)
        y += w + .17


def surroundings():
    p = piece("Zone_Surroundings", "Ground", "D", "Plain grass beyond the zone; not based on evidence")
    grid(p, "grass", [-60, -26], [-45, -20, .1, 40], lambda x, y: -3.12)
    grid(p, "grass", [-26, -14.6], [-14.5, -7], lambda x, y: -3.075)
    grid(p, "grass", [-26, -23.9], [-45, -14.5], lambda x, y: -3.1)
    grid(p, "grass", [-26, -19.3, -7.6], [-7, 3.1], lambda x, y: -3.12)
    grid(p, "grass", span(-26, 2.3, 3), [-75, -58, FAR, FAR + 2], lambda x, y: field_z(x, FAR) - (.02 if y <= FAR else .15))
    grid(p, "grass", [2.3, 3.2, 4.1, 5, 5.88, 8.3, 12.3, 18.3, 28.3, 33.3, 38], [-75, -58, FAR, FAR + 2], lambda x, y: (bank_z(x, FAR) if x > 2.3 else field_z(x, FAR)) - (.02 if y <= FAR else .3))


for _f in (field, road_wall, guard_house, letters_bank, garden, sign_path, surroundings):
    _f()
PIECES = G.PIECES[N0:]
SKIP = {"Ground_Surroundings"}                                          # entrance filler replaced by this zone
# Labels shown in the game: x, y, height above ground, text, small print (what the text rests on)
LABELS = [(-4.6, -5.0, 1.75, "Main entrance", "name visible on the building"), (8.0, -17.6, 2.5, "Guard house", "our description, function not confirmed"),
          (6.2, -31.2, 1.5, "EDU letters", "letters seen in both videos"), (-12.0, -17.0, 1.5, "Playing field", "our description"),
          (-14.0, -20.8, 1.7, "Garden", "our description"), (-19.6, -11.1, 3.4, "EDU sign", "text seen in video")]
TREES = [(10.3, -24.0, "Shade", .8, "B"), (-18.8, -19.3, "Shade", 1.0, "B"), (-16.9, -30.2, "Shade", .9, "B"),       # x, y, prototype mesh, scale, grade
         (13.5, -25, "Shade", 1.3, "C"), (13, -28.5, "Tall", 1.1, "C"), (12.5, -32, "Shade", 1.2, "C"), (12, -36, "Shade", 1.4, "C"), (17, -30, "Shade", 1.5, "C"),
         (18, -23, "Shade", 1.4, "C"), (19, -36, "Tall", 1.3, "C"), (-22.6, -22, "Shade", .9, "C"), (-22.7, -28.5, "Shade", 1.0, "C"), (-22.6, -34, "Shade", .9, "C")]

if __name__ == "__main__":
    names = [p["name"] for p in PIECES]
    assert len(set(names)) == len(names) and not set(names) & {p["name"] for p in G.PIECES[:N0]}, "piece names must be unique"
    for q in PIECES:
        for s in q["solids"]:
            assert all(math.isfinite(c) for v in s[2] for c in v), q["name"]
    assert abs(field_z(3.6) - ground(3.6, -13.6)) < .15, "the field must meet the forecourt at the stepping stones"
    for x in (-10, -6, -2, 2):
        assert abs(field_z(x) - ground(x, -14.1)) < .15, ("step at the forecourt edge", x, field_z(x), ground(x, -14.1))
    print(len(PIECES), "pieces;", sum(len(p["solids"]) for p in PIECES), "solids;", {g: sum(p["grade"] == g for p in PIECES) for g in "BCD"}, len(TREES), "trees")
