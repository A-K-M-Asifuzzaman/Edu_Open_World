"""Camera solve and geometry check for the December 2021 entrance. Only hand-marked point positions are stored, no footage; frames were 1112 x 626 px.
V1 = youtu.be/cSn4YhZ0JJE (Dec 2021), V2 = youtu.be/0TouTM3mJMU (Aug 2022). Run: python3 -B validate_2021.py [write] [<unreal captures dir> <out dir>]
Fitting frames   V1 0:37, 0:04, 0:16, 0:10: solved together with the roof corners and windows.
Held-out frames  V1 0:07, V1 0:46, V2 0:46: cameras use CONTROL points already fixed by the 2017 photographs, never a 2021 point.
The held-out marks (held_out_points.json) were written down before the 2021 parts were modelled and are used for nothing else.
"write" saves cameras_2021.json. Distances assume the estimated scale: they show agreement with the footage, not real-world accuracy."""
import json
import math
import os
import sys
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import entrance_2021 as Y
from solve_cameras import cam_axes

L, ROOF, ZU, ZT, U = Y.L, Y.ROOF, Y.ZU, Y.ZT, Y.G.UNIT_CM / 100
T, TB, F, FB = (1.53, -6.18, 2.99), (1.53, -6.18, 2.24), (-7.2, -4.15, 1.17), (-7.2, -4.15, .32)
W1, W2, K, B = (9.5, -1.68, 2.72), (12.04, -1.68, 2.72), (8.5, -7.66, -1.16), (-7.14, -4.41, -.42)
P0, P1, P3, P4 = (-3.37, -7.12, -2.57), (-3.26, -8.11, -2.56), (3.46, -7.83, -1.89), (3.33, -6.79, -2.0)
BLOCK_R, BAND0 = (-.08, 0, .97), (-.09, -.09, 0)
CONTROL = {
    "V1 0:37": [(T, (618, 281)), (F, (725, 319)), ((11.55, 0, .95), (482, 348)), (P3, (593.5, 269.5)), (P1, (671.5, 273.5)), (P0, (671.5, 284)), (K, (535, 264.5))],
    "V1 0:04": [(T, (945, 219)), (TB, (944, 274)), (F, (366.5, 335)), (FB, (367.5, 377.5)), (B, (366.2, 419.3)), (BLOCK_R, (784, 324.5)), (BAND0, (785, 373))],
    "V1 0:16": [(T, (661, 201.4)), (TB, (661, 221.3)), (F, (444.9, 267.7)), (FB, (445.7, 289.1)), (B, (447.7, 312.3)), (W1, (684.4, 198.6)), (W2, (719, 197.5))],
    "V1 0:10": [(T, (522.7, 290)), (TB, (522.5, 318)), (F, (146.1, 378.4)), (FB, (149.6, 408.1)), (B, (152, 438.5)), (W1, (698, 264.4)), (W2, (762.7, 261.8)), (P1, (350.6, 552.5)), (P3, (616.9, 480.3)), (K, (780.5, 427.4))],
    "V1 0:07": [(T, (690.8, 290.3)), (TB, (689.9, 319.9)), (F, (393.6, 333.7)), (FB, (394.8, 358.9)), (P1, (484.4, 511)), (P3, (765, 503.4)), (P4, (762.8, 495)), (W1, (991.8, 283.2)), (W2, (1096, 287.7)), (K, (1006.8, 494.8)), (B, (394.3, 381.6))],
    "V2 0:46": [(T, (696.2, 249)), (TB, (696.2, 272.2)), (F, (418.7, 302.5)), (FB, (419.8, 324.4)), (P1, (550, 440)), (P3, (766.2, 407)), (P0, (545.5, 427.5)), (W1, (866.1, 239.8)), (W2, (930.3, 238.7)), (B, (419.8, 345.2))],
    "V1 0:46": [(T, (530.9, 55.8)), (TB, (529, 115.6)), (F, (400.4, 310.5)), (FB, (399.3, 338.6)), (P1, (248, 493.2)), (P3, (494.8, 592)), (P4, (622.8, 563)), ((-3.95, 0, .97), (595.1, 313.4)), (BLOCK_R, (721.4, 295.4)), ((-4.25, -.09, -.01), (591.5, 347.9)), (BAND0, (721.4, 338))]}
START = {"V1 0:37": [4.2, 4, 61.3, 3.14, -1.45, 0], "V1 0:04": [-.8, -17, 2.7, -.23, -.09, 0], "V1 0:16": [-23.7, -25.5, 4.5, .79, -.18, 0], "V1 0:10": [-5.5, -25.6, 5.7, .39, -.16, 0],
         "V1 0:07": [2.7, -26.5, 5.6, -.22, -.16, 0], "V2 0:46": [-6, -32, 5.6, .12, -.18, 0], "V1 0:46": [5.9, -9.4, -.7, -.89, .13, 0]}
FITTED = ["V1 0:37", "V1 0:04", "V1 0:16", "V1 0:10"]
CORNER = {"FI": "block front corner at canopy", "IC": "block inner corner at canopy", "NW": "block north-west corner", "ST": "block step, front edge", "TS": "terrace south-east corner"}
TIE = {"FI": {"V1 0:37": ("t", (726.9, 355.8)), "V1 0:04": ("u", (416.2, 281.8)), "V1 0:16": ("u", (375.7, 237.4))}, "IC": {"V1 0:37": ("t", (741.9, 435.6)), "V1 0:04": ("u", (439.5, 274.1)), "V1 0:10": ("u", (103.5, 294.4))},
       "NW": {"V1 0:37": ("t", (627.1, 457.8)), "V1 0:16": ("u", (407, 217)), "V1 0:10": ("u", (356.2, 273.5))}, "ST": {"V1 0:37": ("t", (869.7, 330.3)), "V1 0:16": ("u", (13.4, 279.4))}, "TS": {"V1 0:37": ("p", (855.8, 327.1)), "V1 0:16": ("b", (56.7, 377.4))}}
WINDOWS = {"V1 0:16": {"1sL": (166, 319.6), "1sR": (217, 310.6), "1hL": (164, 277.4), "1hR": (214.1, 270.5), "2hL": (220.7, 270.1), "2hR": (264.6, 263.9), "3hL": (269.6, 263.3), "3hR": (309.4, 258.4), "4hL": (313.4, 257.1), "4hR": (348, 252.9)},
           "V1 0:04": {"1sL": (50, 358), "1sR": (127, 357), "1hL": (47.5, 305.5), "1hR": (125, 305.5), "2hL": (135, 305), "2hR": (210, 304.5), "3hL": (219.5, 304), "3hR": (294, 303.5), "4hL": (303.5, 302.5), "4hR": (377, 302)}}


def project(p, X):
    r, u, f = cam_axes(*p[3:6])
    d = np.atleast_2d(np.asarray(X, float)) - p[:3]
    z = d @ f
    return np.c_[556 + p[6] * (d @ r) / z, 313 - p[6] * (d @ u) / z], z


def solve_alone(n):
    X, uv = (np.array(v, float) for v in zip(*CONTROL[n]))
    s = least_squares(lambda p: np.r_[(project(p, X)[0] - uv).ravel(), (p[6] - 765) / 30], START[n] + [765.], x_scale=[5, 5, 5, .3, .1, .1, 100], loss="soft_l1", f_scale=2, max_nfev=500)
    return s.x


def solve_fitted():
    """Four cameras (one shared focal length for the oblique ones), roof level, corners and windows in one least-squares fit."""
    k = len(FITTED)

    def unpack(v):
        cams = {n: np.r_[v[6 * i:6 * i + 6], 760 * v[6 * k] if n == "V1 0:37" else 830 * v[6 * k + 1]] for i, n in enumerate(FITTED)}
        o = 6 * k + 2
        return cams, v[o:o + 3], {n: v[o + 3 + 2 * i:o + 5 + 2 * i] for i, n in enumerate(TIE)}, v[o + 13:o + 16], v[o + 16:]

    def res(v):
        cams, (zu, h, zp), xy, (off, sill, head), ws = unpack(v)
        out, Z = [], {"u": zu, "t": zu + h, "p": zp, "b": -.42}
        for n in FITTED:
            X, uv = (np.array(a, float) for a in zip(*CONTROL[n])); out.append((project(cams[n], X)[0] - uv).ravel())
        for t in TIE:
            for n, (z, uv) in TIE[t].items(): out.append(project(cams[n], (*xy[t], Z[z]))[0][0] - uv)
        d = (xy["ST"] - xy["FI"]) / np.linalg.norm(xy["ST"] - xy["FI"]); inw = np.array([d[1], -d[0]])
        for n, w in WINDOWS.items():
            for c, uv in w.items():
                out.append(project(cams[n], (*(xy["FI"] + inw * off + d * ws[2 * int(c[0]) - 2 + (c[2] == "R")]), sill if c[1] == "s" else head))[0][0] - uv)
        return np.r_[np.concatenate(out) / 2, (v[6 * k] - 1) / .01, (v[6 * k + 1] - 1) / .017, (h - .3) / .017, (zp - .5) / .033]
    v = np.r_[np.concatenate([START[n] for n in FITTED]), 1, 1, 1.98, .3, .5, -7.4, -1.2, -9, 4.8, -.4, 7.3, -18.2, -4.2, -17.9, -4.6, .8, .22, 1.35, 8.1, 6.5, 6.3, 4.6, 4.45, 2.8, 2.7, 1.05]
    return unpack(least_squares(res, v, loss="soft_l1", x_scale="jac", max_nfev=300).x)


def model_points():
    c = lambda k, z: (*L(*ROOF[k]), z)
    n = np.array(Y.NORTH)
    band = Y.A(-.0, -.06)
    return {"block step, front edge": c("ST", ZU), "block front corner at canopy": c("FI", ZU), "block inner corner at canopy": c("IC", ZU), "block north-west corner": c("NW", ZU),
            "block north-west corner, rear": c("W", ZT), "terrace south-east corner": (*band, -.42), "canopy fold beam, low end": None}


def metres(p, X, uv):
    q, z = project(p, X)
    px = float(np.linalg.norm(q[0] - uv))
    return q[0], px, px * z[0] / p[6] * U


def to_line(p, a, b, uv):
    """Shortest distance between a marked point and the image of the 3D line a-b."""
    t = np.linspace(-.2, 1.2, 1401)[:, None]
    q, z = project(p, np.array(a) + (np.array(b) - np.array(a)) * t)
    d = np.linalg.norm(q - uv, axis=1); i = int(d.argmin())
    return q[i], float(d[i]), float(d[i] * z[i] / p[6] * U)


def to_outline(p, uv):
    """Distance from a mark to the upper outline of the whole canopy: beyond the end of the long beam the outline is formed by the ridge and the rear edge."""
    n = 1.07
    edges = [((*Y.TIP, 2.99), (*Y.NORTH, n)), ((*Y.TIP, 2.99), F), ((*Y.TIP, Y.glass_z(0) + .05), (*Y.SOUTH, Y.glass_z(1) + .05)), ((*Y.SOUTH, 1.02), (*Y.NORTH, 1.0)), (F, (*Y.SOUTH, 1.02))]
    t = np.linspace(0, 1, 3000)[:, None]
    q, z = (np.concatenate(v) for v in zip(*[project(p, np.array(a) + (np.array(b) - np.array(a)) * t) for a, b in edges]))
    near = np.abs(q[:, 0] - uv[0]) < 15
    q, z = q[near], z[near]; b = np.round(q[:, 0] * 2).astype(int)
    keep = [np.flatnonzero(b == k)[q[b == k, 1].argmin()] for k in np.unique(b)]
    q, z = q[keep], z[keep]; d = np.linalg.norm(q - uv, axis=1); i = int(d.argmin())
    return q[i], float(d[i]), float(d[i] * z[i] / p[6] * U)


def main(shots=None, out=None):
    cams, (zu, h, zp), xy, win, ws = solve_fitted()
    print("solved with the fitting frames: roof underside %.2f, slab %.2f, wall %.2f behind the roof edge, sills %.2f, lintels %.2f" % (zu, h, *win))
    print("  corners", {k: np.round(v, 2).tolist() for k, v in xy.items()}, "\n  windows", np.round(ws, 2).tolist())
    held = json.load(open(os.path.join(HERE, "held_out_points.json")))
    for n in held["points"]: cams[n] = solve_alone(n)
    for n in cams:
        X, uv = (np.array(v, float) for v in zip(*CONTROL[n])); e = np.linalg.norm(project(cams[n], X)[0] - uv, axis=1)
        print("%s camera, %2d control points from 2017: mean %.1f px, max %.1f px, focal %.0f px" % (n, len(e), e.mean(), e.max(), cams[n][6]))
    M, draw = model_points(), {}

    def row(group, frame, name, q, px, m, uv):
        groups.setdefault(group, []).append((m, name + ", " + frame)); draw.setdefault(frame, []).append((name, q, uv, group.startswith("HELD")))
        print("  %-9s %-36s %5.1f px  %.2f m" % (frame, name, px, m))
    groups = {}
    print("CANOPY corners, overhead view (used for fitting)")
    for n, X, uv in (("front tip", T, (618, 281)), ("front-right corner", F, (723.9, 317.8)), ("rear south corner", (*Y.SOUTH, Y.glass_z(1)), (739.5, 433.5)), ("rear north corner", (*Y.NORTH, 1.07), (647.4, 452.4))):
        row("canopy corners", "V1 0:37", n, *metres(cams["V1 0:37"], X, uv), uv)
    print("BLOCK roof and TERRACE corners (used for fitting)")
    lev = {"t": ZT, "u": ZU, "p": .52, "b": -.42}
    for t, fr in TIE.items():
        for n, (z, uv) in fr.items():
            X = (*(L(*ROOF[t]) if t != "TS" else Y.A(0, -.06 if z == "b" else 0)), lev[z])
            row("terrace corners" if t == "TS" else "block roof corners", n, CORNER[t], *metres(cams[n], X, uv), uv)
    for t, uv in (("STi", (871.1, 340.2)), ("SE", (907.5, 333)), ("SW", (902, 486)), ("W", (640.5, 534))):
        row("block roof corners", "V1 0:37", "block roof " + t, *metres(cams["V1 0:37"], (*L(*ROOF[t]), ZT), uv), uv)
    row("terrace corners", "V1 0:37", "terrace corner at the canopy", *metres(cams["V1 0:37"], (*Y.A(Y.TL, 0), 1.12), (723.9, 317.8)), (723.9, 317.8))
    print("HELD-OUT points (never used for fitting)")
    ridge = lambda t: (*lerp3(Y.TIP, Y.SOUTH, t), 2.2 - 1.85 * t)
    for n, pts in held["points"].items():
        for name, uv in pts.items():
            r = metres(cams[n], M[name], uv) if M[name] else to_line(cams[n], ridge(.5), ridge(.98), uv)
            row("HELD-OUT", n, name, *r, uv)
    for n, pts in held["canopy_far_edge_lines"].items():
        for i, uv in enumerate(pts): row("HELD-OUT", n, "canopy upper outline %d" % (i + 1), *to_outline(cams[n], uv), uv)
    for n, pts in held["canopy_fold_lines"].items():
        for i, uv in enumerate(pts): row("HELD-OUT", n, "canopy ridge line %d" % (i + 1), *to_line(cams[n], (*Y.TIP, Y.glass_z(0) + .05), (*Y.SOUTH, Y.glass_z(1) + .05), uv), uv)
    print("SUMMARY (metres at the estimated scale)")
    for g, limit in (("canopy corners", .5), ("block roof corners", 1), ("terrace corners", 1), ("HELD-OUT", 1)):
        v = [m for m, _ in groups[g]]; ok = max(v) <= limit and (g != "HELD-OUT" or (len(v) >= 8 and np.mean(v) <= .5))
        print("  %-20s %2d points  mean %.2f  max %.2f (%s)  limit %.1f%s  %s" % (g, len(v), np.mean(v), max(v), max(groups[g])[1], limit, ", mean 0.5" if g == "HELD-OUT" else "", "PASS" if ok else "FAIL"))
    if "write" in sys.argv:
        json.dump({n: {"pos": p[:3].tolist(), "axes": [a.tolist() for a in cam_axes(*p[3:6])], "hfov": math.degrees(2 * math.atan(556 / p[6]))} for n, p in cams.items()}, open(os.path.join(HERE, "cameras_2021.json"), "w"), indent=1)
    if shots: overlay(shots, out, draw)


def lerp3(a, b, t):
    return tuple(p + (q - p) * t for p, q in zip(a[:2], b[:2]))


def overlay(shots, out, draw):
    from PIL import Image, ImageDraw, ImageFont
    ft = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 17)
    for n, rows in draw.items():
        f = os.path.join(shots, "video_%s.png" % n.replace(":", "-"))
        if not os.path.exists(f): continue
        im = Image.open(f).convert("RGB"); s = im.width / 1112; d = ImageDraw.Draw(im)
        for name, p, uv, held in rows:
            a, b = uv[0] * s, uv[1] * s; col = (255, 120, 40) if held else (255, 230, 0)
            d.ellipse((a - 11, b - 11, a + 11, b + 11), outline=(0, 0, 0), width=5); d.ellipse((a - 10, b - 10, a + 10, b + 10), outline=col, width=3)
            x, y = np.array(p) * s; d.line((x - 7, y, x + 7, y), fill=(40, 190, 255), width=3); d.line((x, y - 7, x, y + 7), fill=(40, 190, 255), width=3)
            d.text((a + 14, b - 9), name, font=ft, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
        d.rectangle((0, im.height - 30, im.width, im.height), fill=(20, 22, 24))
        d.text((10, im.height - 25), "Unreal from the solved camera of %s.  Ring: place in the video (orange = held-out check, yellow = used for fitting).  Blue cross: place in the model." % n, font=ft, fill=(235, 235, 235))
        im.save(os.path.join(out, "match_%s.jpg" % n.replace(":", "-").replace(" ", "_")), quality=88)


if __name__ == "__main__":
    main(*[v for v in sys.argv[1:] if v != "write"][:2])
