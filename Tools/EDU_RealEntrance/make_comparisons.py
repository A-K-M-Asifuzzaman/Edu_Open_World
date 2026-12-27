"""Comparison images for Docs/REAL_ENTRANCE_RECONSTRUCTION.md. Needs Pillow and numpy.
python3 -B make_comparisons.py <photos dir> <unreal captures> <blender check renders> <captures before the 27 Dec correction> <out dir>
Photos 01-03.jpg are Kritzolina's Wikimedia Commons originals (CC BY-SA 4.0), kept outside the project. Every image made here
contains part of one, so every image made here is also CC BY-SA 4.0. No video frame is used."""
import json
import os
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from photo_points import P
from solve_cameras import project

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1500, 1125
CREDIT = "Photo: Kritzolina, 22 Nov 2017, Wikimedia Commons, CC BY-SA 4.0. Cropped/resized, combined with a 3D model. This image: CC BY-SA 4.0"
# Corners exactly as modelled, against the pixels marked by hand in the photographs
MODEL = {"tip_top": (1.53, -6.18, 2.99), "tip_bot": (1.53, -6.18, 2.24), "slab_a": (9.5, -1.68, 2.72), "slab_c": (12.04, -1.68, 2.72),
         "railtop0": (0, 0, .85), "railtop4": (4, 0, .85), "railtop8": (8, 0, .85), "railfoot0": (0, 0, .2), "railfoot8": (8, 0, .2)}
GROUP = {"Canopy tip": ("tip_top", "tip_bot"), "Free-standing wall, top": ("slab_a", "slab_c"), "Terrace railing": tuple(k for k in MODEL if k.startswith("rail"))}


def font(n):
    return ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", n)


def sheet(rows, out):
    """rows: list of [(title, image), ...]; all images in a row share one height."""
    pad, cap = 10, 34
    w = max(sum(i.width + pad for _, i in r) for r in rows) + pad
    h = sum(r[0][1].height + cap + pad for r in rows) + 30
    s = Image.new("RGB", (w, h), (24, 26, 28)); d = ImageDraw.Draw(s); y = 4
    for r in rows:
        x = pad
        for t, i in r:
            d.text((x, y + 6), t, font=font(20), fill=(235, 235, 235)); s.paste(i, (x, y + cap)); x += i.width + pad
        y += r[0][1].height + cap + pad
    d.text((pad, h - 24), CREDIT, font=font(14), fill=(170, 170, 170))
    s.save(out, quality=88)


def main(photos, ue, blender, before, out):
    os.makedirs(out, exist_ok=True)
    op = lambda p: Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS)
    ph = [op("%s/0%d.jpg" % (photos, i)) for i in (1, 2, 3)]
    now = [op("%s/PhotoCamera_%d.png" % (ue, i)) for i in (1, 2, 3)]
    old = [op("%s/PhotoCamera_%d.png" % (before, i)) for i in (1, 2, 3)]
    for i in range(3):
        a, b = (x[i].resize((1000, 750), Image.LANCZOS) for x in (ph, now))
        sheet([[("Photograph %d, 2017" % (i + 1), a), ("Unreal, same solved camera", b)]], "%s/compare_%d.jpg" % (out, i + 1))
        r = op("%s/model%d.jpg" % (blender, i + 1))                     # outlines of the model drawn over the photograph
        e = np.max([np.asarray(c.filter(ImageFilter.GaussianBlur(1)).filter(ImageFilter.FIND_EDGES), float) for c in r.split()], axis=0)
        e[:4] = e[-4:] = 0; e[:, :4] = e[:, -4:] = 0
        m = Image.fromarray(np.uint8(np.clip((e - 7) * 14, 0, 255)))
        o = Image.composite(Image.new("RGB", (W, H), (255, 230, 0)), Image.eval(ph[i], lambda v: int(v * .8)), m)
        sheet([[("Photograph %d with the model's outlines in yellow" % (i + 1), o)]], "%s/outline_%d.jpg" % (out, i + 1))
    for name, i, box in (("stair_from_forecourt", 0, (760, 480, 1420, 800)), ("stair_from_road", 2, (380, 660, 1300, 960)), ("planter", 0, (280, 640, 1100, 1000))):
        k = 900 / (box[2] - box[0])
        c = lambda im: im.crop(box).resize((900, int((box[3] - box[1]) * k)), Image.LANCZOS)
        sheet([[("Photograph %d" % (i + 1), c(ph[i]))], [("Before the correction", c(old[i]))], [("After the correction", c(now[i]))]], "%s/before_after_%s.jpg" % (out, name))
    S = json.load(open(HERE + "/solved_cameras.json"))
    print("model corner to hand-marked photo point, in original pixels (3648 wide)")
    for g, ks in GROUP.items():
        px, m = [], []
        for k in ks:
            for c, uv in P[k].items():
                cam = np.array(S["cams"][c])
                e = float(np.linalg.norm(project(cam, np.array([MODEL[k]], float), S["f"], S["k"])[0] - uv))
                px.append(e); m.append(e / S["f"] * float((np.array(MODEL[k]) - cam[:3]) @ np.array(S["axes"][c][2])) * 1.45)
        print("  %-26s %2d sightings, mean %.1f px, max %.1f px, about %.2f m mean" % (g, len(px), np.mean(px), max(px), np.mean(m)))


if __name__ == "__main__":
    main(*sys.argv[1:6])
