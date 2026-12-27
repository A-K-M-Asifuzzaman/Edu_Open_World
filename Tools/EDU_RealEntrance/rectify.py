"""Flattens the photographs onto wall planes found by solve_cameras.py, giving true-proportion elevations."""
import json
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from solve_cameras import project


def sample(img, uv):
    h, w = img.shape[:2]
    u, v = np.clip(uv[..., 0], 0, w - 2), np.clip(uv[..., 1], 0, h - 2)
    i, j = u.astype(int), v.astype(int); a, b = (u - i)[..., None], (v - j)[..., None]
    o = (img[j, i] * (1 - a) + img[j, i + 1] * a) * (1 - b) + (img[j + 1, i] * (1 - a) + img[j + 1, i + 1] * a) * b
    bad = (uv[..., 0] < 0) | (uv[..., 0] > w - 1) | (uv[..., 1] < 0) | (uv[..., 1] > h - 1)
    o[bad] = 255
    return o


def elevation(S, photo, cam, origin, axis, a0, a1, z0, z1, res, gamma=.6):
    """Plane through origin, spanned by horizontal unit vector axis and Z."""
    img = np.asarray(Image.open(photo).convert("RGB"), float)
    A, Z = np.meshgrid(np.arange(a0, a1, 1 / res), np.arange(z1, z0, -1 / res))
    X = np.array(origin) + A[..., None] * np.array(axis) + Z[..., None] * np.array([0, 0, 1.0])
    uv = project(np.array(S["cams"][cam]), X.reshape(-1, 3), S["f"], S["k"]).reshape(*A.shape, 2)
    o = 255 * (sample(img, uv) / 255) ** gamma
    return Image.fromarray(o.astype("uint8"))


def ruled(im, a0, z1, res, step=.5):
    d, f = ImageDraw.Draw(im), ImageFont.load_default(14)
    for k in np.arange(np.ceil(a0 / step) * step, a0 + im.width / res, step):
        x = (k - a0) * res; d.line([(x, 0), (x, im.height)], fill=(0, 200, 255)); d.text((x + 2, 1), "%g" % k, fill=(255, 0, 0), font=f)
    for k in np.arange(np.ceil((z1 - im.height / res) / step) * step, z1, step):
        y = (z1 - k) * res; d.line([(0, y), (im.width, y)], fill=(0, 200, 255)); d.text((2, y + 1), "%g" % k, fill=(255, 0, 0), font=f)
    return im
