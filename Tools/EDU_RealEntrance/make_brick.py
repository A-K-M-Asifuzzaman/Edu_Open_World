"""Recolours the prototype's own brick texture to the dark red brick and dark joints seen in the 2017 photos.
Original artwork, not cut from any photograph.  python3 Tools/EDU_RealEntrance/make_brick.py"""
import os
import numpy as np
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
a = np.asarray(Image.open(here + "/../EDU/textures/T_EDU_Brick_D.png").convert("RGB")).astype(float) / 255
red = np.clip((a[..., 0] - a[..., 2]) / .33, 0, 1)[..., None]      # 0 in the pale joints, 1 on brick
lum = a.mean(-1, keepdims=True); lum = lum / lum.mean()
out = (np.array([.30, .17, .15]) * (1 - red) + np.array([.53, .245, .20]) * red) * (.55 + .45 * lum)
os.makedirs(here + "/textures", exist_ok=True)
Image.fromarray((np.clip(out, 0, 1) * 255).astype("uint8")).save(here + "/textures/T_REAL_Brick_D.png")
