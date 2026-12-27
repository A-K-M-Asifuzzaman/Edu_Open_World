"""Compares the field zone with points marked by hand in three frames of V1 (Riaz Mohammed Films, 2021): 0:10, 0:13 and 0:37.
Only point positions are stored, no footage; frames were 1112 x 626 px. Run: python3 -B check_field_alignment.py [<unreal captures dir> <out dir>]
With folders: draws the marked points on the Unreal views taken from the same solved cameras (yellow ring = place in the video, blue cross = place in the model).
"fit" points helped to solve a camera or were traced from that same frame, so they show consistency, not independent proof."""
import json
import math
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import field_zone as Z

CAMS = json.load(open(os.path.join(HERE, "field_cameras.json")))
fz, (x0, x1, y0, y1) = Z.field_z, Z.HOUSE
E0, U1 = (9.0, -25.5), (7.95, -28.45)                                  # lower edge of the letters
wall = lambda y, h: (Z.edge(Z.PATH_N, y) - .05, y, fz(Z.edge(Z.PATH_N, y), y) + h)
lay = lambda t: (E0[0] + (U1[0] - E0[0]) * t, E0[1] + (U1[1] - E0[1]) * t, Z.bank_z(E0[0] + (U1[0] - E0[0]) * t, E0[1] + (U1[1] - E0[1]) * t) + .1)
MARKS = {  # frame: [(name, model point, marked pixel, used for fitting)]
    "0:37": [("roof NE", (x1, y0, Z.ROOF_Z), (463, 93), 1), ("roof SE", (x0, y0, Z.ROOF_Z), (551, 98), 1), ("roof SW", (x0, y1, Z.ROOF_Z), (545, 185), 1), ("roof NW", (x1, y1, Z.ROOF_Z), (454, 181), 1),
             ("first stone", (3.54, -14.39, fz(3.54)), (599, 194), 1), ("last stone", (7.21, -24.02, fz(7.21)), (567, 81), 1), ("U, lower middle", lay(.87), (558.5, 31.5), 0),
             ("garden NW", (-14.4, -16.2, -3.1), (807, 195), 1), ("garden SE", (-20.6, -27.1, -3.1), (885, 80), 1), ("sign steps NE", (-20.4, -13.05, -3.1), (877, 236), 1), ("sign steps SW", (-23.0, -9.25, -3.1), (905, 281), 1)],
    "0:10": [("guard roof corner", (x0, y1, Z.ROOF_Z), (972.5, 461.5), 0), ("road wall end, top", (3.57, -13.67, Z.ground(3.65, -12) + .32), (768.5, 581), 0)],
    "0:13": [("roof SE", (x0, y0, Z.ROOF_Z), (333, 261), 1), ("U, lower right", lay(1), (640, 295), 1), ("E, lower left", lay(0), (511.5, 298.5), 0), ("bank wall, left", wall(-24.3, .3), (467.5, 330), 0),
             ("bank wall, step", wall(-29.35, .3), (685, 333.5), 0), ("last stone", (7.21, -24.02, fz(7.21)), (440, 356.5), 1), ("pier, right", (8.4, -21.44, Z.FLOOR_Z), (331, 356), 0),
             ("pier, middle", (8.4, -18.52, Z.FLOOR_Z), (187, 362), 0), ("pier, left", (8.4, -16.0, Z.FLOOR_Z), (45, 372), 0)]}


def project(c, X):
    d = np.array(X, float) - c["pos"]
    r, u, f = (np.array(a) for a in c["axes"])
    k, z = 556 / math.tan(math.radians(c["hfov"] / 2)), d @ f
    return np.array([556 + k * (d @ r) / z, 313 - k * (d @ u) / z]), z, k


def main(shots=None, out=None):
    every = {0: [], 1: []}
    for frame, pts in MARKS.items():
        print("V1", frame)
        rows = []
        for n, X, uv, fit in pts:
            p, z, k = project(CAMS[frame], X)
            px = float(np.linalg.norm(p - uv)); m = px * z / k * Z.G.UNIT_CM / 100
            every[fit].append(m); rows.append((n, p, uv))
            print("  %-22s %5.1f px  about %.2f m  %s" % (n, px, m, "fit" if fit else "independent"))
        if shots:
            from PIL import Image, ImageDraw, ImageFont
            im = Image.open("%s/video_%s.png" % (shots, frame.replace(":", "-"))).convert("RGB"); s = im.width / 1112; d = ImageDraw.Draw(im)
            ft = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 17)
            for n, p, uv in rows:
                a, b = uv[0] * s, uv[1] * s
                d.ellipse((a - 11, b - 11, a + 11, b + 11), outline=(0, 0, 0), width=5); d.ellipse((a - 10, b - 10, a + 10, b + 10), outline=(255, 230, 0), width=3)
                x, y = p * s; d.line((x - 7, y, x + 7, y), fill=(40, 190, 255), width=3); d.line((x, y - 7, x, y + 7), fill=(40, 190, 255), width=3)
                d.text((a + 14, b - 9), n, font=ft, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
            d.rectangle((0, im.height - 30, im.width, im.height), fill=(20, 22, 24))
            d.text((10, im.height - 25), "Unreal, solved camera of V1 %s (youtu.be/cSn4YhZ0JJE).  Yellow ring: place in the 2021 video.  Blue cross: place in the model." % frame, font=ft, fill=(235, 235, 235))
            im.save("%s/match_%s.jpg" % (out, frame.replace(":", "-")), quality=88)
    for k, t in ((0, "independent"), (1, "fit")):
        print("%-12s %2d points, mean %.2f m, max %.2f m (metres assume the estimated scale)" % (t, len(every[k]), np.mean(every[k]), max(every[k])))
    assert max(every[0] + every[1]) < 1.5, "a point is more than 1.5 m from where the video shows it"


main(*sys.argv[1:3])
