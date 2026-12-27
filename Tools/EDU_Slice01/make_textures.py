"""Original pictures for the visual upgrade (no photograph is used):  python3 -B Tools/EDU_Slice01/make_textures.py
Brick (colour + height, normal, roughness), a neutral mask for wear, and the hand-placed stain map of the forecourt."""
import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

N, OUT = 2048, os.path.join(os.path.dirname(os.path.abspath(__file__)), "textures")
yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)


def noise(seed, beta, lo=1, hi=N, sx=1, sy=1):
    """Seamless noise 0..1; higher beta = smoother; sx, sy stretch it."""
    f = np.hypot(np.fft.fftfreq(N)[:, None] * sy, np.fft.fftfreq(N)[None, :] * sx) * N
    amp = np.where((f >= lo) & (f <= hi), 1 / np.maximum(f, 1) ** beta, 0)
    v = np.fft.ifft2(np.fft.fft2(np.random.default_rng(seed).normal(size=(N, N))) * amp).real
    a, b = np.percentile(v, [.5, 99.5])
    return np.clip((v - a) / (b - a), 0, 1).astype(np.float32)


def normal(h, metres, depth):
    """DirectX normal from height 0..1. metres = size of the picture, depth = metres from 0 to 1."""
    k = depth / (metres / N) / 2
    gx, gy = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k, (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k
    n = np.dstack([-gx, -gy, np.ones_like(gx)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return n * .5 + .5


def save(name, a):
    os.makedirs(OUT, exist_ok=True)
    Image.fromarray((np.clip(a, 0, 1) * 255).round().astype("uint8")).save("%s/%s.png" % (OUT, name))


def brick():
    """2 x 2 m of machine-made brick, 8 x 26 (25 x 7.7 cm), thin tight joints. Orange-red as in the 2021 video, without its colour grading."""
    cols, rows, gap = 8, 26, 5.0
    h, w = N / rows, N / cols
    wob = (noise(5, 1.5, 4, 60) - .5) * 5                                   # edges are never ruler-straight
    r = (((yy + wob) % N) // h).astype(int) % rows
    x = (xx + wob + (r % 2) * w / 2) % N
    c = (x // w).astype(int) % cols
    y = (yy + wob) % h
    d = np.minimum.reduce([x % w, w - x % w, y, h - y])
    face = np.clip((d - gap) / 5, 0, 1); face = face * face * (3 - 2 * face)
    g = np.random.default_rng(3)
    tone, tilt, dark = (g.random((rows, cols))[r, c].astype(np.float32) for _ in range(3))
    fine, mid, soft = noise(1, .35, 60), noise(2, .9, 6), noise(4, 1.6)
    col = np.array([.655, .285, .170]) * (1 - tone[..., None]) + np.array([.695, .310, .182]) * tone[..., None]
    col = np.where((dark > .97)[..., None], col * .88, col)                 # a few overburnt bricks
    col = col * (.87 + .14 * fine[..., None] + .12 * mid[..., None])
    mortar = np.array([.50, .25, .165]) * (.8 + .3 * fine[..., None])
    col = mortar * (1 - face[..., None]) + col * face[..., None]
    height = face * (.72 + .14 * tilt + .06 * mid) + .1 * fine
    save("T_S01_Brick_D", col); save("T_S01_Brick_N", normal(height, 2.0, .006))
    ao = np.clip(.45 + .55 * face + .1 * fine, 0, 1)
    save("T_S01_Brick_ARM", np.dstack([ao, .80 + .14 * (1 - face) - .10 * tone + .06 * (fine - .5), np.zeros_like(ao)]))


def tile():
    """2.4 x 2.4 m of pale floor tile, 60 cm, with a few dark inserts, as on the entrance floor at V1 0:04. Size and pattern estimated by eye."""
    s = N / 4; x, y = xx % s, yy % s; d = np.minimum.reduce([x, s - x, y, s - y]); face = np.clip((d - 2) / 3, 0, 1)
    ix, iy = (xx // s).astype(int), (yy // s).astype(int); tone = np.random.default_rng(6).random((4, 4))[iy, ix].astype(np.float32); fine, mid = noise(21, .4, 60), noise(22, 1.1, 4)
    col = np.array([.60, .60, .585]) * (.90 + .07 * tone + .05 * fine + .08 * mid)[..., None]
    ins = (abs(x - s / 2) < s * .32) & (abs(y - s / 2) < s * .11) & np.isin(ix * 4 + iy, [2, 9]) | (abs(x - s / 2) < s * .11) & (abs(y - s / 2) < s * .32) & (ix * 4 + iy == 7)
    col = np.where(ins[..., None], np.array([.17, .17, .175]), col); col = np.array([.36, .355, .34]) * (1 - face[..., None]) + col * face[..., None]
    save("T_S01_Tile_D", col); save("T_S01_Tile_N", normal(face * .5 + .02 * fine, 2.4, .003)); save("T_S01_Tile_ARM", np.dstack([.7 + .3 * face, .42 + .25 * (1 - face) + .16 * mid, np.zeros_like(face)]))


def wear():
    """R soft clouds, G vertical streaks (rain marks), B fine speckle. Stretched over 4 to 8 m on many surfaces."""
    st = noise(11, 1.0, 2, 500, sx=1, sy=9)
    save("T_S01_Wear", np.dstack([noise(10, 1.7, 2), st, noise(12, .7, 10)]))


# Forecourt map: x from -24.5 to 9.5 (units of 1.45 m, north), y from -15 to 2. 17 x 34 units on 1024 x 2048 pixels.
X0, X1, Y0, Y1 = -24.5, 9.5, -15.0, 2.0


def forecourt():
    """R dark stains and tyre marks, G pale dust, B newer patches. Placed by eye after V1 0:07, 0:10 and 0:37; a picture of the pattern, not a survey."""
    W, H = 2048, 1024
    px = lambda x, y: ((x - X0) / (X1 - X0) * W, (y - Y0) / (Y1 - Y0) * H)
    lay = lambda: Image.new("L", (W, H), 0)
    g = np.random.default_rng(8)
    tyre, dust, patch = lay(), lay(), lay()
    dt, dd, dp = ImageDraw.Draw(tyre), ImageDraw.Draw(dust), ImageDraw.Draw(patch)

    def curve(pts, off, n=90):                                              # smooth line through the points, shifted sideways by off
        p = np.array(pts, float); t = np.linspace(0, len(p) - 1, n)
        q = np.stack([np.interp(t, range(len(p)), p[:, k]) for k in (0, 1)], 1)
        for _ in range(14): q[1:-1] = (q[:-2] + q[1:-1] * 2 + q[2:]) / 4
        d = np.gradient(q, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)
        return [px(*(a + off * np.array([-b[1], b[0]]))) for a, b in zip(q, d)]
    runs = [[(9.4, -10.2), (4, -10.6), (-2, -11.0), (-9, -11.2), (-13, -11.2)], [(9.4, -11.6), (3, -12.0), (-4, -12.4), (-10, -12.3)],
            [(9.4, -9.2), (4.5, -9.6), (-1.5, -9.8), (-6, -8.6), (-9.5, -7.4)], [(-4, -13.2), (-7, -11), (-10, -8.6), (-12, -7.8)]]
    for r in runs:
        for k in range(4):
            s = g.normal(0, .35)
            for w in (-.52, .52):
                dt.line(curve([(x, y + s + g.normal(0, .08)) for x, y in r], w), fill=int(45 + 60 * g.random()), width=int(12 + 6 * g.random()), joint="curve")
    for _ in range(70):                                                     # drips and spots where vehicles stand
        x, y = (g.uniform(-13, -7.5), g.uniform(-9.5, -7)) if g.random() < .5 else (g.uniform(-14, 8), g.uniform(-13.5, -8))
        a, b = px(x, y); s = g.uniform(2, 13); dt.ellipse([a - s, b - s * .8, a + s, b + s * .8], fill=int(g.uniform(60, 190)))
    for _ in range(26):
        a, b = px(g.uniform(-14, 9), g.uniform(-14, -3)); s = g.uniform(30, 120); dd.ellipse([a - s * 1.8, b - s * .7, a + s * 1.8, b + s * .7], fill=int(g.uniform(60, 170)))
    for x, y, w, h in ((-8.3, -9.4, 1.0, .5), (-2.6, -12.9, 1.6, .7), (1.6, -9.1, .8, .8), (-11.6, -12.6, 1.2, .9), (5.6, -12.4, 1.5, .5)):
        a, b = px(x, y), px(x + w, y + h); dp.rectangle([*a, *b], fill=200)
    for i in range(1, 9):                                                   # casting joints every 4.35 m
        x = 9.4 - 3 * i; dp.line([px(x, -14.5), px(x, -4.0)], fill=90, width=3)
    dp.line([px(-14, -11.35), px(9.4, -11.35)], fill=90, width=3)
    b = lambda im, r: np.asarray(im.filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
    n = lambda s, e: np.asarray(Image.fromarray((noise(s, e, 3) * 255).astype("uint8")).resize((W, H)), np.float32) / 255
    a, c = n(21, 1.1), n(22, .8)
    save("T_S01_Forecourt_M", np.dstack([b(tyre, 3) * (.35 + 1.1 * a * c) * 1.3, b(dust, 40) * (.4 + .9 * a), b(patch, 1.2)]))


if __name__ == "__main__":
    brick(); tile(); wear(); forecourt()
    for f in sorted(f for f in os.listdir(OUT) if f.endswith("png")): print(f, Image.open(OUT + "/" + f).size)
    b = np.asarray(Image.open(OUT + "/T_S01_Brick_D.png"), float)
    assert abs(b[0] - b[-1]).mean() < 25 and abs(b[:, 0] - b[:, -1]).mean() < 25, "the brick picture must repeat without a seam"
