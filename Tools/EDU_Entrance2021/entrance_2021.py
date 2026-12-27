"""The entrance as it looked in December 2021: only the parts that differ from the 2017 model. Plain data.
Same axes and units as ../EDU_RealEntrance/entrance_geometry.py (X north, Y west, Z up, 1 unit = 1.45 m ESTIMATED, plausible error 7%).
Plan: V1 0:37 overhead. Heights: V1 0:04, 0:10 and 0:16 solved together with it (validate_2021.py) and the 2017 photographs for the canopy underside.
Grades: B seen clearly in at least one solved view, C estimated or partly hidden, D not visible. Self-check: python3 -B entrance_2021.py"""
import math
import os
import random
import sys

for _d in ("EDU_RealEntrance", "EDU_RealCampus"):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", _d))
import entrance_geometry as G
from field_zone import blob, sprig, tub
from entrance_geometry import MITRE, TIP, bar, beam, box, hull, lerp, on_tr, piece, tr_bot, tr_top

N0 = len(G.PIECES)
# 2017 pieces that this file replaces in the 2021 level (the 2017 level keeps them)
REPLACED = {"Canopy_RightBeam", "Canopy_InnerBeam", "Canopy_RearBeam", "Canopy_Roof_Left", "Canopy_Roof_Right", "Wing_SideWall", "Wing_Bands", "Wing_Front", "Wing_UpperFloor", "Wing_Railing",
            "Wing_Core", "Entrance_Floor", "Entrance_Doors", "Entrance_RearWall", "Facade_EndPier", "Terrace_Planter", "Ground_RedLine", "Planter_Windows", "Planter_Windows_Shrubs",
            "Timber_Deck", "Banana_Plant", "Entrance_Steps", "Entrance_LowWall"}


def frame(o, d):
    """Local axes on the ground: a along d, b to the left of d."""
    n = math.hypot(*d)
    d = (d[0] / n, d[1] / n)
    return lambda a, b=0: (o[0] + d[0] * a - d[1] * b, o[1] + d[1] * a + d[0] * b)


def block(p, mat, f, a0, a1, b0, b1, z0, z1):
    hull(p, mat, [(*f(a, b), z) for a in (a0, a1) for b in (b0, b1) for z in (z0, z1)])


def courses(p, f, a0, a1, b0, b1, z0, z1, first=.36):
    """Brick wall with the recessed courses of entrance_geometry.brick, in local axes."""
    g, d = .045, .03
    block(p, "brick", f, a0 + d, a1 - d, b0 + d, b1 - d, z0, z1 - g)
    z, i, steps = z1, 0, (first, .29, .46, .33, .52, .3)
    while z - z0 > .02:
        q = max(z0, z - steps[i % 6])
        block(p, "brick", f, a0, a1, b0, b1, q + (g if q > z0 else 0), z)
        z, i = q, i + 1


def prism(p, mat, pts, z0, z1):
    hull(p, mat, [(x, y, z) for x, y in pts for z in (z0, z1)])


# ------------------------------------------------------------------ corner points (all outer corners)
FRONT = (-7.2, -4.15)                                                  # front-right canopy corner, unchanged from 2017
N_LEN = 13.72                                                          # the long beam ends at the roof of the two-storey block
NORTH, SOUTH = on_tr(N_LEN), (-9.2, 4.85)                              # rear corners of the canopy
IC = (-9.17, 4.95)                                                     # inner corner of the L-shaped roof, beside SOUTH
E, W = (.9644, .2646), (-.2646, .9644)                                 # the block and the canopy grid share these directions
L = frame(IC, E)                                                       # u north along the rear arm, v west
ROOF = dict(FI=(0, -6.16), IC=(0, 0), NW=(9.12, .07), W=(9.25, 6.09), SW=(-11.48, 6.08), SE=(-14.6, -5.5), STi=(-11.75, -5.5), ST=(-11.83, -6.16))
ZU, ZT = 1.84, 2.14                                                    # underside and top of the roof slab
T0, TS = (-7.2, -4.35), (-18.41, -4.50)                                # lower terrace front, wing corner to south-east corner
A = frame(TS, (T0[0] - TS[0], T0[1] - TS[1]))
TL = math.dist(T0, TS)
S = frame(T0, (SOUTH[0] - T0[0], SOUTH[1] - T0[1]))                    # wing wall under the south edge of the canopy; b > 0 is inside the wing
F = lambda s, b=0: L(-s, -5.67 + b)                                    # upper front wall: s south from the canopy, b into the building
glass_z = lambda t: 2.88 - 1.86 * t                                    # along the ridge from TIP to SOUTH; measured in V1 0:04, 0:10 and 0:16


def canopy():
    p = piece("E21_Canopy_NorthBeam", "Canopy", "B", "Long folded beam, tip to the block roof. Same line as 2017; the rear end is now seen from above")
    beam(p, "white", TIP, NORTH, (tr_top(0), tr_top(N_LEN)), (tr_bot(0), tr_bot(N_LEN)), .45, MITRE)
    G.joints(p, on_tr, tr_top, tr_bot, [.59 + .765 * i for i in range(17)], -.004)
    p = piece("E21_Canopy_SouthEdge", "Canopy", "B", "Level edge beam on the wing wall; line from above, height from 2017 photo 2")
    block(p, "white2", S, .2, math.dist(T0, SOUTH), -.15, .1, .55, 1.0)
    p = piece("E21_Canopy_RearEdge", "Canopy", "B", "Level edge beam along the rear arm of the block; line from above, height from 2017 photo 2")
    beam(p, "white2", SOUTH, NORTH, (.98, .98), (.45, .45), -.22)
    # Ridge beam: sides and underside from 2017 photos 1 and 2, laid on the ridge line seen from above
    p = piece("E21_Canopy_RidgeBeam", "Canopy", "B", "Sloping box beam under the ridge, from the column head to the rear south corner; its last part is hidden behind the brick block")
    r = frame(TIP, (SOUTH[0] - TIP[0], SOUTH[1] - TIP[1])); n = math.dist(TIP, SOUTH)
    hull(p, "white2", [(*r(t * n, b), z) for t in (.15, .985) for b in (-.34, .34) for z in (2.2 - 1.85 * t, glass_z(t) - .03)])

    # Glass: two flat panels meeting at the ridge, white bars on a grid parallel to the long beam
    a, f, s, q = (1.2, -5.84, 2.83), (-7.12, -3.9, 1.12), (*SOUTH, 1.02), (-2.28, 6.98, 1.0)   # edges end inside the beams
    ux, uy = (NORTH[0] - TIP[0]) / N_LEN, (NORTH[1] - TIP[1]) / N_LEN
    row, col = (lambda v: (v[0] - TIP[0]) * ux + (v[1] - TIP[1]) * uy), (lambda v: (v[0] - TIP[0]) * uy - (v[1] - TIP[1]) * ux)
    for name, tri in (("South", (a, f, s)), ("North", (a, s, q))):
        p = piece("E21_Canopy_Glass" + name, "Canopy", "B", "Glass panel with its grid of bars. Grid spacing 1.04 x 0.58 m, measured in V1 0:37 and 0:10")
        hull(p, "canopyglass", [(x, y, z + h) for x, y, z in tri for h in (0, .02)])
        hull(p, "canopybelow", [(x, y, z + h) for x, y, z in tri for h in (-.02, -.001)])
        for key, step, first, w, h in ((row, .715, .68, .05, .26), (col, .398, -.341, .035, .2)):
            vals = [key(v) for v in tri]
            k = first + math.ceil((min(vals) - first) / step) * step
            while k < max(vals):
                cut = [lerp(u, v, (k - key(u)) / (key(v) - key(u))) for u, v in zip(tri, tri[1:] + tri[:1]) if (key(u) - k) * (key(v) - k) < 0]
                if len(cut) == 2 and math.dist(*cut) > .3 and min(row(c) for c in cut) > -9:
                    bar(p, "white2", *[(x, y, z + .035) for x, y, z in cut], w, h)
                k += step
    p = piece("E21_Canopy_Ridge", "Canopy", "B", "White cap along the ridge")
    bar(p, "white2", *[(*r(t * n)[:2], glass_z(t) + .05) for t in (.02, .99)], .12, .06)


def terrace():
    end, g = 11.15, lambda a, b=0: A(TL - a, -b)                       # a from the canopy corner southwards; b < 0 goes into the building
    p = piece("E21_Terrace_Piers", "TwoStoreyBlock", "B", "Brick piers at both ends of the lower front, with the solid parapets above them; heights from V1 0:04 and 0:16")
    for a0, a1, top in ((0, 1.25, 1.12), (10.05, end, .52)):
        courses(p, g, a0, a1, -.42, 0, -2.85, -.42)
        courses(p, g, a0, a1, -.3, 0, -.22, top, .3)
        block(p, "black", g, a0 - .02, a1 + .02, .03, -.42, -3.1, -2.85)
    ret = frame(g(end), W)                                             # return wall at the south end, runs to the building
    courses(p, ret, 0, .85, -.3, 0, -.22, .52, .3)
    courses(p, ret, 0, 1.2, -.42, 0, -3.1, -.42)
    p = piece("E21_Terrace_Band", "TwoStoreyBlock", "B", "White edge band of the lower terrace, around both ends")
    block(p, "white", g, -.06, end + .06, .06, -.5, -.42, -.22)
    block(p, "white", ret, -.06, .95, -.3, .06, -.42, -.22)
    p = piece("E21_Terrace_Floor", "TwoStoreyBlock", "B", "Wedge-shaped terrace floor: wide at the canopy, narrow at the south end")
    back = [L(-.4, -5.0), L(-11.6, -4.6)]
    prism(p, "terracetile", [g(.2, -.3), g(end - .05, -.3)] + back[::-1], -.4, -.2)
    p = piece("E21_Terrace_Railing", "TwoStoreyBlock", "B", "Railing on the terrace edge; post positions from V1 0:04, wires simplified")
    for i in range(9):
        a = 1.38 + 1.045 * i
        block(p, "steel", g, a - .025, a + .025, -.08, -.13, -.22, .31)
    for i in range(5):
        block(p, "steel", g, 1.25, 10.05, -.1, -.108, -.1 + i * .08, -.092 + i * .08)
    block(p, "timber", g, 1.25, 10.05, -.07, -.14, .3, .34)
    p = piece("E21_LowerFront", "TwoStoreyBlock", "B", "Window wall under the terrace; bar positions from V1 0:04, the part behind trees repeats them (C)")
    block(p, "glass", g, 1.25, 10.05, -.2, -.24, -2.9, -.42)
    block(p, "blueframe", g, 1.25, 10.05, -.02, -.3, -.63, -.42)
    bars = [1.28, 1.7, 2.23, 2.71, 3.68, 4.26, 4.74, 5.25, 5.75, 6.23, 6.72, 7.24, 7.74, 8.24, 8.74, 9.24, 9.64, 10.02]
    for a in bars:
        block(p, "blueframe", g, a - .03, a + .03, -.12, -.2, -2.95, -.6)
    for z in (-.97, -2.93):
        block(p, "blueframe", g, 1.25, 10.05, -.12, -.2, z - .03, z + .03)
    for a0, a1 in zip(bars, bars[1:]):
        if a0 in (2.71, 3.68): continue                                # door opening and dark panel
        block(p, "blind", g, a0 + .04, a1 - .04, -.17, -.2, -.93, -.64)
        block(p, "blind", g, a0 + .04, a1 - .04, -.17, -.2, -2.88 if a0 < 2.7 else -1.45, -1.01)
    block(p, "black", g, 1.2, 10.1, -.02, -.24, -3.12, -2.93)
    p = piece("E21_Lower_Core", "TwoStoreyBlock", "D", "Closes the lower storey behind the windows; nothing inside is modelled")
    prism(p, "black", [g(.5, -.45), g(end - .5, -.45), L(-11.5, 5.8), L(-1.2, 5.8), L(-1.2, .5), S(6, .5)], -3.1, -.43)


def wing_wall():
    p = piece("E21_WingWall", "TwoStoreyBlock", "B", "Angled brick wall between the entrance hall and the block. Line from above; bands and opening from 2017 photo 2")
    o0, o1, end = 4.07, 6.54, 9.6
    for a0, a1 in ((.42, o0), (o1, end)):
        courses(p, S, a0, a1, 0, .4, -2.85, -.42)
    block(p, "brick", S, o0, o1, 0, .4, -.62, -.42)
    courses(p, S, .3, end, 0, .4, -.3, .18, .24)
    block(p, "brick", S, .3, end, .03, .4, .28, .55)
    block(p, "black", S, 0, o0, -.02, .4, -3.1, -2.85)
    for z in (-.42, .18):
        block(p, "white", S, 0, end, -.06, .4, z, z + (.12 if z < 0 else .1))
    p = piece("E21_CanopyParapet", "TwoStoreyBlock", "B", "Brick parapet beside the south edge of the canopy, from the corner pier to the upper wall (V1 0:10, 0:16)")
    block(p, "brick", S, .3, 3.9, .2, .45, .5, 1.12)
    p = piece("E21_WingDoors", "Entrance", "C", "Glazed opening in the wing wall; frame positions estimated, no lettering reproduced")
    block(p, "glass", S, o0, o1, .22, .26, -2.6, -.62)
    for i in range(5):
        a = o0 + .03 + (o1 - o0 - .06) * i / 4
        block(p, "black", S, a - .03, a + .03, .16, .24, -2.6, -.62)


def upper():
    p = piece("E21_Upper_FrontWall", "TwoStoreyBlock", "B", "Upper front wall with four windows; window positions agree within 1 pixel between V1 0:04 and 0:16")
    win = [(.9, 2.46), (2.66, 4.24), (4.43, 6.0), (6.22, 7.82)]
    solid = [.4] + [v for w in win for v in w] + [8.14]
    courses(p, F, .4, 8.14, 0, .4, -.25, .24)
    courses(p, F, .4, 8.14, 0, .4, 1.37, ZU, .24)
    for a0, a1 in zip(solid[::2], solid[1::2]):
        courses(p, F, a0, a1, 0, .4, .24, 1.37)
    courses(p, F, 7.75, 8.14, .4, 1.1, -.25, ZU)                       # side of the recess
    courses(p, F, 9.15, 10.6, .97, 1.3, -.25, ZU)                      # wall beside the terrace door
    courses(p, F, 11.0, 11.32, 0, .4, -.25, ZU)
    q = piece("E21_Upper_Windows", "TwoStoreyBlock", "B", "White blinds, dark gap below them, pale sills and lintels")
    for a0, a1 in win:
        block(q, "whiteblind", F, a0, a1, .22, .26, .56, 1.37)
        block(q, "glass", F, a0, a1, .25, .29, .24, .6)
        for z, d in ((.2, .07), (1.37, .05)):
            block(q, "white", F, a0 - .1, a1 + .1, -d, .2, z, z + .045)
    block(q, "glass", F, 8.14, 9.15, 1.05, 1.1, -.2, ZU)               # terrace door in shadow
    for a in (8.17, 8.65, 9.12):
        block(q, "black", F, a - .03, a + .03, 1.0, 1.06, -.2, ZU)
    p = piece("E21_Upper_CanopySide", "TwoStoreyBlock", "B", "Upper walls facing the canopy, with a row of dark high windows under a pale lintel (V1 0:04, 0:10). Lower edge hidden by the canopy")
    side, arm = frame(L(-.4, -5.67), W), lambda a, b=0: L(-.4 + a, .4 - b)
    courses(p, side, 0, 6.1, 0, .35, 1.41, ZU, .24); block(p, "brick", side, 0, 6.1, 0, .35, -.3, .85)
    for v0, v1 in ((0, .45), (1.95, 2.1), (3.6, 3.75), (5.25, 6.1)):
        block(p, "brick", side, v0, v1, 0, .35, .85, 1.41)
    block(p, "glass", side, .3, 5.6, .2, .24, .85, 1.41); block(p, "white", side, .35, 5.4, -.04, .1, 1.37, 1.41)
    # rear arm: v = .4 behind the roof edge; positions along it measured in V1 0:10
    courses(p, arm, .4, 9.4, -.35, 0, 1.44, ZU, .24); block(p, "brick", arm, .3, 9.4, 0, -.35, .2, .85)
    for u0, u1 in ((.4, 1.12), (2.24, 2.43), (4.01, 8.35), (9.1, 9.56)):
        block(p, "brick", arm, u0, u1, 0, -.35, .85, 1.44)
    block(p, "glass", arm, 1.1, 4.02, -.2, -.24, .85, 1.44); block(p, "black", arm, 8.35, 9.1, -.3, -.34, .85, 1.44)
    for u0, u1 in ((1.05, 2.3), (2.4, 4.1), (4.2, 5.75)):
        block(p, "white", arm, u0, u1, .04, -.1, 1.42, 1.46)
    block(p, "white", arm, 7.87, 7.91, .05, 0, .3, ZU)
    p = piece("E21_Block_OtherWalls", "TwoStoreyBlock", "C", "North, west and south walls: line from the roof edge, faces hardly seen; no windows shown because none could be placed")
    north = frame(L(9.0, .05), W); courses(p, north, 0, 5.7, 0, .35, -3.1, ZU)
    west = frame(L(9.0, 5.75), (-E[0], -E[1])); courses(p, west, 0, 20.1, 0, .35, -3.1, ZU)
    south = frame(L(-11.2, 5.75), tuple(a - b for a, b in zip(L(-14.2, -5.1), L(-11.2, 5.75)))); courses(p, south, 0, 9.4, 0, .35, -3.1, ZU)
    p = piece("E21_Block_Veranda", "TwoStoreyBlock", "C", "Open corner at the south-east with one pier; partly behind trees in every view")
    sf = lambda s, b=0: L(-s, -5.1 + b)
    courses(p, sf, 13.75, 14.15, 0, .4, -.25, ZU); courses(p, sf, 11.4, 14.15, 0, .35, -3.1, -.42)
    block(p, "white", sf, 11.3, 14.2, -.05, .4, -.42, -.25); prism(p, "concrete", [sf(10.6, .1), sf(14.1, .1), sf(13.6, 2.4), sf(10.6, 2.4)], -.42, -.24)
    courses(p, sf, 10.6, 13.6, 2.2, 2.5, -.25, ZU)
    for i in range(4):
        block(p, "black", sf, 11.4, 13.75, .1, .13, -.1 + .13 * i, -.07 + .13 * i)
    p = piece("E21_Upper_Core", "TwoStoreyBlock", "D", "Closes the upper storey behind the walls; nothing inside is modelled")
    prism(p, "black", [L(-.7, -5.3), L(-8.0, -5.3), L(-8.0, 5.4), L(-.7, 5.4)], -.4, ZU)
    prism(p, "black", [L(-8.0, -4.5), L(-10.8, -4.5), L(-10.8, 5.4), L(-8.0, 5.4)], -.4, ZU)
    prism(p, "black", [L(-10.8, -2.5), L(-13.2, -2.5), L(-11.4, 5.4), L(-10.8, 5.4)], -3.1, ZU)
    prism(p, "black", [L(-.7, .8), L(8.7, .8), L(8.7, 5.4), L(-.7, 5.4)], -3.1, ZU)


def roof():
    p = piece("E21_Block_Roof", "TwoStoreyBlock", "B", "L-shaped flat roof. Every corner from V1 0:37; height from 0:04, 0:10 and 0:16. South-west corner C")
    c = {k: L(*v) for k, v in ROOF.items()}
    foot = L(0, 6.09)
    prism(p, "roofconcrete", [c["FI"], c["ST"], c["STi"], c["SW"], foot], ZU, ZT - .06)
    prism(p, "roofconcrete", [c["STi"], c["SE"], c["SW"]], ZU, ZT - .06)
    prism(p, "roofconcrete", [c["IC"], c["NW"], c["W"], foot], ZU, ZT - .06)
    q = piece("E21_Block_RoofEdge", "TwoStoreyBlock", "B", "Raised concrete edge around the roof")
    ring = [c[k] for k in ("FI", "IC", "NW", "W", "SW", "SE", "STi", "ST")]
    for a, b in zip(ring, ring[1:] + ring[:1]):
        e = frame(a, (b[0] - a[0], b[1] - a[1])); n = math.dist(a, b)
        block(q, "roofedge", e, 0, n, 0, .26, ZU - .004, ZT)           # ring runs clockwise around FI-IC-NW, so the left side is inside
    p = piece("E21_Roof_Tanks", "TwoStoreyBlock", "B", "Raised kerb with five dark blue water tanks on the south part of the roof; tank height C")
    for a0, a1, b0, b1 in ((-8.8, -.2, 3.5, 3.62), (-8.8, -.2, 5.95, 6.07), (-8.8, -8.68, 3.5, 6.07), (-.32, -.2, 3.5, 6.07)):
        block(p, "roofedge", L, a0, a1, b0, b1, ZT - .06, ZT + .12)
    for x, y in ((-10.99, 8.67), (-11.3, 10.0), (-14.61, 8.95), (-17.97, 6.97), (-18.03, 8.18)):
        ring = lambda z, r: [(x + r * math.cos(math.tau * i / 16), y + r * math.sin(math.tau * i / 16), z) for i in range(16)]
        hull(p, "tankblue", ring(ZT - .06, .56) + ring(ZT + .95, .56) + ring(ZT + 1.1, .3))


def low_wall(y, side=0):
    """x of the low wall between ramp and steps (0 = side of the steps, 1 = side of the ramp); front end from V1 0:04 and 0:10; the views give slopes of .32 and .16, so it is set parallel to the wing wall (.22)."""
    return -6.1 - .19 * side - .22 * (y + 3.83)


def hall():
    a, b, top, low = (-7.2, -3.3), (-3.5, -.62), -2.6, -3.1             # step line of 2017; the steps now start at the low wall
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)

    def start(w):                                                      # where a step edge, w in front of the top one, meets the low wall
        x0, y0 = a[0] + dy / n * w, a[1] - dx / n * w
        t = (low_wall(y0) - x0) / (dx + .22 * dy)
        return (x0 + dx * t, y0 + dy * t)
    p = piece("E21_Hall_Steps", "Entrance", "B", "Four dark steps as in 2017, now starting at the moved low wall; count estimated")
    for i in range(4):
        w = .215 * i
        prism(p, "granite", [start(w), (b[0] + dy / n * w, b[1] - dx / n * w), (-3.5, .3), (low_wall(.3), .3)], low - .1, top - (top - low) / 4 * i)
    p = piece("E21_Hall_Floor", "Entrance", "C", "Paved floor under the canopy, up to the angled walls; depth estimated")
    prism(p, "paver", [start(-.05), (-3.95, -.88), (-3.95, 0), (low_wall(0, 1), 0), (low_wall(-1.05, 1), -1.05)], -3.1, -2.595)   # solids are convex: two parts
    prism(p, "paver", [(-8.15, 0), (-3.95, 0), (-3.95, 6.4), (-9.1, 4.8)], -3.1, -2.595)
    p = piece("E21_Hall_Ramp", "Entrance", "B", "Dark ramp, about 1.3 m wide, between the wing wall and the low wall (V1 0:04, 0:10); slope estimated")
    hull(p, "granite", [(x, y, z) for x, y, t in ((-7.2, -4.2, -3.03), (low_wall(-4.2, 1), -4.2, -3.03), (-8.15, 0, -2.597), (low_wall(0, 1), 0, -2.597)) for z in (t, -3.3)])
    p = piece("E21_Hall_LowWall", "Entrance", "B", "Low brick wall between ramp and steps; it stands about 1 m further out than in the 2017 photographs")
    q = lambda y0, y1, g: [(low_wall(y, 0) + g, y) for y in (y0, y1)] + [(low_wall(y, 1) - g, y) for y in (y0, y1)]
    prism(p, "brickplain", q(-3.83, -1.1, 0), -2.85, -2.12)
    prism(p, "granite", q(-3.86, -1.07, .03), -2.12, -2.07); prism(p, "granite", q(-3.85, -1.08, .02), -3.2, -2.85)
    p = piece("E21_Hall_Walls", "Entrance", "C", "Brick walls at the back of the hall; the back is in shadow in every view")
    rear = frame(SOUTH, (NORTH[0] - SOUTH[0], NORTH[1] - SOUTH[1]))
    courses(p, rear, 0, 5.6, -.3, 0, -2.6, .45); block(p, "brick", rear, 5.5, 7.3, 0, -.3, .15, .45)
    G.brick(p, -3.95, -3.55, .5, 6.6, -3.1, -.02)
    G.brick(p, -6.9, -3.95, 3.95, 4.2, -2.6, -.05)
    p = piece("E21_Hall_Planter", "Entrance", "B", "Brick planter with a cycad inside the hall (V1 0:04)")
    G.brick(p, -6.82, -5.1, 2.9, 3.75, -2.6, -2.28)
    box(p, "soil", -6.74, -5.18, 2.98, 3.67, -2.4, -2.25)


# ------------------------------------------------------------------ surroundings as seen in the footage (positions from V1 0:37 unless noted)
RND = random.Random(21)


def hedge(p, mat, pts, w, h, base=None):
    """Clipped hedge along (x, y, z) points, slightly rounded at the top. base = (material, extra width, height below the hedge)."""
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        e, n = frame(a, (b[0] - a[0], b[1] - a[1])), math.dist(a[:2], b[:2])
        m = max(1, round(n / 1.1))
        for j in range(m):
            q = [(t * n, a[2] + (b[2] - a[2]) * t) for t in (j / m, (j + 1) / m)]
            q = [(q[0][0] - w * .15, q[0][1]), (q[1][0] + w * .15, q[1][1])]
            k = h * (.94 + .1 * RND.random())
            hull(p, mat, [(*e(t, c * w / 2), z + u) for t, z in q for c, u in ((-1, 0), (1, 0), (-1.04, k * .75), (1.04, k * .75), (-.72, k), (.72, k))])
            if base:
                hull(p, base[0], [(*e(t, c * (w / 2 + base[1])), z + u) for t, z in q for c in (-1, 1) for u in (.02, -base[2])])


def cycad(p, x, y, z, r, trunk=.3, n=38):
    """Sago palm: short trunk and arching fronds with separate leaflets."""
    hull(p, "timber", [(x + q * math.cos(i), y + q * math.sin(i), z + k) for i in range(7) for q, k in ((.13, -.1), (.1, trunk))])
    for i in range(n):
        a, up = i * 2.39996, math.radians(12 + 66 * i / n)
        c, s = math.cos(a), math.sin(a)
        at = lambda t: (x + c * r * t * math.cos(up) * 1.08, y + s * r * t * math.cos(up) * 1.08, z + trunk + r * (math.sin(up) * 1.35 * t - (.25 + .5 * math.sin(up)) * t * t))
        v, fc, m = [], [], 7
        for j in range(m):
            u, d = at(.12 + .88 * j / m), at(.12 + .88 * (j + .8) / m)
            w = .24 * r * math.sin(math.pi * (.18 + .75 * j / m))
            for sg in (-1, 1):
                k = len(v)
                v += [u, d, (d[0] - s * w * sg + c * w * .35, d[1] + c * w * sg + s * w * .35, d[2] - .03)]
                fc.append((k, k + 1, k + 2))
        G.surf(p, "cycad", v, fc)


def grounds():
    gz = lambda x, y: (x, y, G.ground(x, y))
    p = piece("E21_SpeedHump", "Ground", "B", "Low speed hump with yellow lines at the foot of the road (V1 0:07, 0:10, 0:37); height estimated. The 2017 red line is gone")
    lines = [((8.55, -7.62), (8.95, -12.6)), ((9.2, -7.6), (9.62, -12.6)), ((9.86, -7.55), (10.27, -12.6))]
    at = lambda i, t, h=0: (lambda q: (q[0], q[1], G.ground(max(q[0], 8.51), -9) + (.012, .055, .012)[i] + h))(lerp(*lines[i], t))
    for i in (0, 1):
        hull(p, "forecourt", [q for t in (0, 1) for q in (at(i, t), at(i + 1, t), at(i, t, -.15), at(i + 1, t, -.15))])
    def paint(a, b, w=.06):
        n = math.dist(a, b); ox, oy = -(b[1] - a[1]) / n * w, (b[0] - a[0]) / n * w
        G.surf(p, "yellowpaint", [(q[0] + k * ox, q[1] + k * oy, q[2] + .006) for q, k in ((a, 1), (a, -1), (b, -1), (b, 1))], [(0, 1, 2, 3)])
    for i in range(3): paint(at(i, .005), at(i, .995))
    for k in range(22):
        t = .015 + k * .044
        paint(at(1, t), at(2, t + .012), .03); paint(at(1, t), at(0, min(.99, t + .03)), .03)
    p = piece("E21_Court_Hedge", "Planters", "B", "Clipped hedge with a dark stone edge, following the curve seen from above; it replaces the low planters and the ramp of 2017")
    run = [(-3.5, -.62), (-.2, -.62), (1.94, -.62), (2.4, -.95), (3.05, -1.42), (4.25, -1.43), (4.77, -1.55), (5.53, -2.18), (6.05, -2.3), (6.99, -2.13), (7.69, -1.42), (8.3, -.78)]
    hedge(p, "hedge", [(x, y, max(-2.78, G.ground(x, y) + .2)) for x, y in run], .34, .3, ("granite", .07, .5))
    p = piece("E21_Court_Tiles", "Planters", "B", "Terracotta-coloured floor between the hedge and the windows; height estimated (C)")
    top = [(x, y + .1) for x, y in run[2:]]
    G.surf(p, "terracotta", [(x, y, G.table(x, [(2, -2.86), (8.6, -2.6)])) for x, y in top] + [(x, -.02, G.table(x, [(2, -2.86), (8.6, -2.6)])) for x, y in top],
           [(i, i + 1, i + 1 + len(top), i + len(top)) for i in range(len(top) - 1)])
    p = piece("E21_Island_Hedge", "Planters", "B", "Clipped hedge just inside the white edge of the planter island (V1 0:07, 0:10)")
    rim = [(-3.37, -7.12, -2.57), (-3.26, -8.11, -2.56), (-1.25, -8.15, -2.44), (3.46, -7.83, -1.89), (3.33, -6.79, -2.0), (-.14, -3.81, -2.62)]
    ring = []
    for i, c in enumerate(rim):                                        # offset inwards by the rim width plus half the hedge
        a, b = rim[i - 1], rim[(i + 1) % 6]
        u, v = [(d[0] / math.hypot(*d), d[1] / math.hypot(*d)) for d in ((a[0] - c[0], a[1] - c[1]), (b[0] - c[0], b[1] - c[1]))]
        k = .37 / max(.35, abs(u[0] * v[1] - u[1] * v[0]))
        ring.append((c[0] + (u[0] + v[0]) * k, c[1] + (u[1] + v[1]) * k, c[2] - .06))
    hedge(p, "hedge", ring + ring[:1], .38, .34)
    p = piece("E21_Kerb_Hedge", "Walkway", "B", "Row of low clipped bushes on top of the long kerb wall")
    x = 8.95
    while x < 26.8:
        w = .55 + .5 * RND.random()
        z, y = -1.19 + (x - 8.5) * .153, G.kerb_y(x) + .3
        hull(p, "hedge", [(x + k * w * c, y + d, z + (k * w * c) * .153 + h) for k in (-.55, .55) for c, d, h in ((1, -.15, 0), (1, .17, 0), (1.05, -.19, .19), (1.05, .2, .19), (.74, -.1, .36), (.74, .11, .36))])
        x += w * .98
    p = piece("E21_Cycads", "Planters", "B", "Four cycads: planter island, triangular bed, bed below the brick wall, entrance hall. Positions seen; plant shape generic")
    for q in ((.42, -6.75, -2.24, 1.4, .5, 48), (7.72, -5.5, -1.62, .95), (12.1, -3.72, -1.25, 1.0), (-5.95, 3.33, -2.28, 1.0, .35)):
        cycad(p, *q)
    p = piece("E21_Bed_Bushes", "Planters", "B", "Round clipped bushes in dark pots in the bed below the brick wall (V1 0:10); pot shape generic")
    for x, y, z in ((13.75, -5.2, -.75), (12.6, -5.3, -.9), (11.3, -5.35, -1.2), (10.35, -4.75, -1.25), (9.55, -3.8, -1.75), (8.8, -3.05, -1.95), (9.15, -2.5, -1.95)):
        tub(p, "potgreen", x, y, z - .1, .2, .28); blob(p, "leaf", x, y, z + .12, .27, .55, 9)
    p = piece("E21_Brick_Return", "Facade", "C", "Short return of the tall brick wall, seen from above only; same height assumed")
    G.brick(p, 11.62, 12.04, -1.28, -.38, -2.7, 2.72)
    p = piece("E21_EastTerrace", "Facade", "B", "Low brick parapets around the roof terrace of the window wing, replacing the 2017 planter; heights C. The open-air steps behind it are not modelled")
    G.brick(p, 10.1, 11.7, 0, .5, -2.7, .2); G.brick(p, 10.1, 11.7, 0, .3, .2, .95, .3); G.brick(p, 11.36, 11.7, .3, 4.48, -2.7, .95)
    G.brick(p, 8.1, 11.4, 3.5, 3.68, .2, .62, .2)
    for a, b in (((6.72, 3.71), (3.1, 6.92)), ((3.1, 6.92), (-1.55, 5.45))):
        bar(p, "black", (*a, .72), (*b, .72), .06, .05); bar(p, "black", (*a, .3), (*b, .3), .1, .12)
        for i in range(5): box(p, "black", *(v + d for v in lerp(a, b, i / 4) for d in (-.02, .02)), .2, .7)

    p = piece("E21_Front_Hedge", "Planters", "B", "Low clipped hedge with a dark edge along the windows of the two-storey block (V1 0:07)")
    g = lambda a, b=0: A(TL - a, -b)
    hedge(p, "leaf", [(*g(a, .34), -2.9) for a in (.35, 5.2)], .3, .36, ("granite", .06, .25))
    p = piece("E21_South_Bed", "Planters", "B", "Planting bed south of the forecourt: soil, clipped hedge and a row of seven rounded bushes (V1 0:07, 0:37)")
    prism(p, "soil", [(-12.17, -7.65), (-20.4, -7.95), (-20.9, -5.0), (-12.3, -4.75), (-12.0, -6.3)], -3.2, -3.02)
    for i in range(7):
        blob(p, "leaf", -12.75 - i * 1.02, -7.27 - i * .05, -3.05, .52, .72, 10)
    hedge(p, "leaf", [(-13.3, -6.35, -3.04), (-15.7, -6.45, -3.04), (-16.36, -6.84, -3.04), (-20.2, -7.0, -3.04)], .42, .62)
    p = piece("E21_South_Shrubs", "Planters", "C", "Loose shrubs in front of the windows; area seen, each plant generic")
    for i in range(26):
        x = -12.6 - 8 * RND.random(); y = -5.0 - (.9 if x > -16 else 1.4) * RND.random()
        blob(p, "leaf", x, y, -3.05, .28 + .3 * RND.random(), .7 + .75 * RND.random(), 7)
    for x, y, m, h in ((-13.41, -6.6, "orangeleaf", .8), (-20.0, -7.4, "yellowleaf", .8), (-12.3, -7.9, "yellowleaf", .5)): sprig(p, m, x, y, -3.03, .5, h, 22)
    p = piece("E21_Terrace_Pots", "TwoStoreyBlock", "B", "Row of potted plants behind the terrace railing (V1 0:07, 0:37); each plant generic")
    for i in range(17):
        x, y = g(1.55 + i * .5 + RND.uniform(-.06, .06), -.27)
        tub(p, "potred", x, y, -.2, .1, .17); sprig(p, "leaf", x, y, -.05, .17, .25 + .25 * RND.random(), 8)
    p = piece("E21_Roof_Pots", "TwoStoreyBlock", "B", "Potted plants along the roof edges and hanging growth below them (V1 0:07, 0:16); numbers approximate")
    for i in range(22):
        x, y = F(.45 + i * .51 + RND.uniform(-.07, .07), -.3)
        tub(p, "potred", x, y, ZT - .03, .1, .16); sprig(p, RND.choice(["leaf"] * 8 + ["orangeleaf"]), x, y, ZT + .1, .15, .2 + .25 * RND.random(), 7)
    for i in range(9):
        x, y = L(.35, -5.4 + i * .62); tub(p, "potred", x, y, ZT - .03, .1, .16); sprig(p, "leaf", x, y, ZT + .1, .15, .2 + .2 * RND.random(), 7)
    for u, v in ((8.6, .5), (8.2, .9), (4.9, .5)):
        sprig(p, "orangeleaf", *L(u, v), ZT - .05, .45, .75, 24)
    for i in range(130):                                               # hanging stems
        x, y = F(.05 + 11.7 * RND.random(), -.5); d, h = .03 + .04 * RND.random(), .08 + .3 * RND.random() ** 2
        G.surf(p, "cycad", [(x - d, y - .012, ZT - .05), (x + d, y - .012, ZT - .05), (x + d * .2, y - .02, ZT - .05 - h)], [(0, 1, 2)])
    p = piece("E21_Name_Sign", "Signs", "B", "Pale cloth sign hung on the terrace railing (V1 0:07); the lettering is a separate actor, the crest is left out")
    box(p, "white2", 1.43, 3.03, -.12, -.1, -1.08, .45)


for _f in (canopy, terrace, wing_wall, upper, roof, hall, grounds):
    _f()
PIECES = G.PIECES[N0:]

if __name__ == "__main__":
    names, old = [p["name"] for p in PIECES], {p["name"] for p in G.PIECES[:N0]}
    assert len(set(names)) == len(names) and not set(names) & old, "piece names must be unique"
    assert REPLACED <= old, REPLACED - old
    for q in PIECES:
        for s in q["solids"]:
            assert all(math.isfinite(c) for v in s[2] for c in v), q["name"]
    for a, b in (("FI", "IC"), ("ST", "FI"), ("IC", "NW"), ("NW", "W")):   # the block is square to its own grid
        u, v = ROOF[a], ROOF[b]
        assert min(abs(u[0] - v[0]), abs(u[1] - v[1])) < .15, (a, b)
    print(len(PIECES), "pieces;", sum(len(p["solids"]) for p in PIECES), "solids;", {g: sum(p["grade"] == g for p in PIECES) for g in "BCD"})
