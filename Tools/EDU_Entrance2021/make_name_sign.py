"""Draws the Bengali name sign with Tiro Bangla (Tiro Typeworks, SIL Open Font License 1.1, fonts.google.com/specimen/Tiro+Bangla).
The font file is not stored here. Usage: python3 make_name_sign.py <TiroBangla font file> <output.png>"""
import sys
from PIL import Image, ImageDraw, ImageFont

im = Image.new("RGB", (1024, 960), (204, 209, 201))
d = ImageDraw.Draw(im)
for text, y, width in (("ইস্ট ডেল্টা", 375, 912), ("ইউনিভার্সিটি", 645, 965)):
    for size in range(300, 50, -2):
        ft = ImageFont.truetype(sys.argv[1], size, layout_engine=ImageFont.Layout.RAQM)  # RAQM joins the letters correctly
        b = d.textbbox((0, 0), text, font=ft, language="bn", stroke_width=3)
        if b[2] - b[0] <= width and b[3] - b[1] <= 215: break
    d.text((512 - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), text, font=ft, language="bn", fill=(26, 26, 26), stroke_width=3, stroke_fill=(26, 26, 26))
im.save(sys.argv[2])
