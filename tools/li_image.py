"""Make the LinkedIn copy of a daily 1080x1350 graphic: same picture, with the post's own question in the box.
Usage: python3 li_image.py in.jpg "Question?" out.png"""
import sys, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont
src, q, out = sys.argv[1:4]
F = [f for f in glob.glob('/usr/share/fonts/**/Montserrat*wght*.ttf', recursive=True) if 'Italic' not in f][0]
def font(size, w):
    f = ImageFont.truetype(F, size); f.set_variation_by_axes([w]); return f
im = Image.open(src).convert('RGB')
assert im.size == (1080, 1350), im.size
a = np.asarray(im).astype(int)
g = (abs(a - 44).max(2) <= 5)                       # flat grey of the question box
rows = np.where(g[900:1290, 90:1000].mean(1) > .45)[0] + 900
top, bot = rows.min(), rows.max()
assert 100 < bot - top < 260, ('question box not found', top, bot)
d = ImageDraw.Draw(im)
y0 = top + 58                                        # below the "YOUR CALL" line
d.rectangle([96, y0, 996, bot - 8], fill=(44, 44, 44))
for size in range(31, 19, -1):
    f = font(size, 600); lines = ['']
    for w in q.split():
        t = (lines[-1] + ' ' + w).strip()
        if d.textlength(t, font=f) > 860 and lines[-1]: lines.append(w)
        else: lines[-1] = t
    lh = int(size * 1.35)
    if len(lines) * lh <= bot - 14 - y0: break
y = y0 + (bot - 14 - y0 - len(lines) * lh) // 2
for l in lines: d.text((112, y), l, font=f, fill='white'); y += lh
d.rectangle([630, 1268, 1079, 1304], fill=im.getpixel((620, 1286)))   # drop the tagline
im.save(out)
print('ok', im.size, 'box', top, bot, 'size', size, lines)
