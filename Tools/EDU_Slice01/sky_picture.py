"""Poly Haven sky (.hdr, CC0) -> .exr for Unreal, so that it stays one sharp panorama:  blender -b -P Tools/EDU_Slice01/sky_picture.py"""
import os
import bpy
import numpy as np
SKY = "kloofendal_overcast_puresky"
i = bpy.data.images.load(os.path.expanduser("~/EDUOPENWORLD/AssetDownloads/PolyHaven/%s/%s_4k.hdr" % (SKY, SKY)))
a = np.empty(len(i.pixels), np.float32); i.pixels.foreach_get(a); a = a.reshape(i.size[1], i.size[0], 4)      # first row = bottom
L = a[..., :3] @ np.array([.3, .59, .11], np.float32); mid = float(np.median(L[1100:])); a[..., :3] /= mid                  # 1 = usual brightness of the upper sky
y, x = np.unravel_index(L.argmax(), L.shape); print("SKY middle", mid, "brightest azimuth", x / i.size[0] * 360, "max", float(L.max() / mid), "horizon", a[1060:1100, :, :3].mean((0, 1)), "top", a[1900:, :, :3].mean((0, 1)))
i.pixels.foreach_set(a.ravel()); s = bpy.context.scene.render.image_settings; s.file_format = "OPEN_EXR"; s.color_depth = "16"; s.exr_codec = "ZIP"; s.color_mode = "RGB"
bpy.context.scene.view_settings.view_transform = "Raw"; i.save_render(os.path.dirname(os.path.abspath(__file__)) + "/textures/T_S01_Sky.exr")
