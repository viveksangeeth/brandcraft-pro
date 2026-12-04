#!/usr/bin/env python3
# usage: python3 contact_sheet.py A.png B.png C.png out.png  -> concepts side by side, labelled A / B / C
import sys
from PIL import Image, ImageDraw, ImageFont

*srcs, out = sys.argv[1:]
if not srcs:
    sys.exit("usage: contact_sheet.py A.png [B.png ...] out.png")
ims = [Image.open(s).convert("RGB") for s in srcs]
h = 900
ims = [im.resize((int(im.width * h / im.height), h)) for im in ims]
pad, label_h = 40, 70
W = sum(im.width for im in ims) + pad * (len(ims) + 1)
sheet = Image.new("RGB", (W, h + pad * 2 + label_h), (236, 234, 228))
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 40)
except OSError:
    font = ImageFont.load_default()
x = pad
for i, im in enumerate(ims):
    sheet.paste(im, (x, pad))
    d.text((x + im.width // 2, pad + h + label_h // 2 + 6), "ABCDEFGHIJ"[i], fill=(30, 30, 30), font=font, anchor="mm")
    x += im.width + pad
sheet.save(out)
print("contact sheet ->", out)
