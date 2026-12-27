"""Generates the small tileable textures used by the EDU campus prototype.
Run:  python3 Tools/EDU/make_textures.py   (needs numpy + Pillow)
Every texture is original, 512x512, and wraps seamlessly."""
import os
import numpy as np
from PIL import Image

N = 512
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "textures")
yy, xx = np.mgrid[0:N, 0:N]


def noise(seed, beta, lo=1, hi=N):
    """Periodic noise in 0..1; higher beta = smoother."""
    f = np.hypot(np.fft.fftfreq(N)[:, None], np.fft.fftfreq(N)[None, :]) * N
    amp = np.where((f >= lo) & (f <= hi), 1 / np.maximum(f, 1) ** beta, 0)
    v = np.fft.ifft2(np.fft.fft2(np.random.default_rng(seed).normal(size=(N, N))) * amp).real
    a, b = np.percentile(v, [1, 99])
    return np.clip((v - a) / (b - a), 0, 1)


def tiles(cols, rows, gap, offset, seed):
    """Running-bond tiles: returns (mask 1=tile 0=joint, per-tile random 0..1)."""
    h, w = N / rows, N / cols
    r = (yy // h).astype(int)
    x = (xx + (r % 2) * offset * w) % N
    c = (x // w).astype(int)
    d = np.minimum.reduce([x % w, w - x % w, yy % h, h - yy % h])
    return np.clip((d - gap) / 2.0, 0, 1), np.random.default_rng(seed).random((rows, cols))[r % rows, c % cols]


def rgb(*c):
    return np.array(c, float)[None, None] / 255


def mix(a, b, t):
    return a * (1 - t[..., None]) + b * t[..., None]


def save(name, color, height, strength):
    os.makedirs(OUT, exist_ok=True)
    Image.fromarray((np.clip(color, 0, 1) * 255).astype("uint8")).save(f"{OUT}/T_EDU_{name}_D.png")
    gx = (np.roll(height, -1, 1) - np.roll(height, 1, 1)) * strength
    gy = (np.roll(height, -1, 0) - np.roll(height, 1, 0)) * strength
    n = np.dstack([-gx, -gy, np.ones_like(gx)])  # DirectX (Unreal) convention: green points down the image
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    Image.fromarray(((n * 0.5 + 0.5) * 255).round().astype("uint8")).save(f"{OUT}/T_EDU_{name}_N.png")


fine, mid, soft = noise(1, 0.4), noise(2, 1.0), noise(3, 1.8)

# Brick: 4 x 12 courses. With a 100 cm tile that is a 25 x 8.3 cm brick.
m, r = tiles(4, 12, 3, 0.5, 11)
brick = mix(rgb(142, 62, 44), rgb(186, 96, 66), r * 0.7 + mid * 0.3) * (0.88 + 0.2 * fine[..., None])
save("Brick", mix(rgb(176, 168, 156) * (0.9 + 0.15 * fine[..., None]), brick, m), m * 0.8 + fine * 0.15, 2.2)

# Concrete: near-white so material instances can tint it.
save("Concrete", mix(rgb(196, 194, 188), rgb(232, 230, 225), soft * 0.6 + mid * 0.4) * (0.95 + 0.07 * fine[..., None]),
     mid * 0.3 + fine * 0.12, 1.0)

# Pavers: 4 x 8 rectangular blocks.
m, r = tiles(4, 8, 2.5, 0.5, 12)
pav = mix(rgb(186, 178, 164), rgb(214, 206, 192), r) * (0.9 + 0.14 * mid[..., None])
save("Paver", mix(rgb(128, 122, 112), pav, m), m * 0.7 + mid * 0.2, 1.8)

# Grass
g = mix(rgb(58, 92, 34), rgb(112, 142, 58), noise(5, 0.7, 6) * 0.65 + soft * 0.35)
save("Grass", g * (0.72 + 0.45 * noise(6, 0.1, 40)[..., None]), noise(6, 0.1, 40), 1.6)

# Asphalt
save("Asphalt", mix(rgb(62, 63, 66), rgb(92, 92, 94), fine * 0.6 + soft * 0.4), fine, 1.0)

if __name__ == "__main__":
    for f in sorted(os.listdir(OUT)):
        a = np.asarray(Image.open(f"{OUT}/{f}")).astype(int)
        assert a.shape == (N, N, 3), f
        inner = np.abs(np.diff(a, axis=1)).mean()
        assert np.abs(a[:, 0] - a[:, -1]).mean() < 3 * inner + 8, f"visible seam in {f}"
    print("ok", len(os.listdir(OUT)), "textures")
