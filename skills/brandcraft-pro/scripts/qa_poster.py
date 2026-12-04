#!/usr/bin/env python3
# usage: python3 qa_poster.py poster.png qa.png [--story]  -> poster with 6% margin guide (+ 9:16 UI zones), plus 25% and 12% thumbnails
import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]; story = '--story' in sys.argv
im = Image.open(src).convert('RGB'); W, H = im.size
thumb = im.resize((max(1, W // 4), max(1, H // 4))); grid = im.resize((max(1, W // 8), max(1, H // 8)))
ov = im.copy(); d = ImageDraw.Draw(ov, 'RGBA')
if story:
    d.rectangle([0, 0, W, int(H * 250 / 1920)], fill=(255, 0, 0, 70)); d.rectangle([0, H - int(H * 340 / 1920), W, H], fill=(255, 0, 0, 70))
m = int(W * 0.06); d.rectangle([m, m, W - m, H - m], outline=(0, 160, 255, 200), width=max(2, W // 300))
sheet = Image.new('RGB', (W // 2 + thumb.width + grid.width + 60, max(H // 2, thumb.height) + 40), 'white')
sheet.paste(ov.resize((W // 2, H // 2)), (20, 20)); sheet.paste(thumb, (W // 2 + 40, 20)); sheet.paste(grid, (W // 2 + thumb.width + 50, 20))
sheet.save(out); print('qa ->', out)
