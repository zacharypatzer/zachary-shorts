"""1280x720 thumbnail + 'EARLY TAKE' badge bottom-left. usage: take_thumb.py SRC.jpg OUT.jpg "EARLY TAKE B" """
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
src, out, label = sys.argv[1:4]
im = Image.open(src).convert('RGB').resize((1280, 720), Image.LANCZOS)
F = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf', 40)
d = ImageDraw.Draw(im); sp = 4
w = sum(d.textlength(c, font=F) for c in label) + sp * (len(label) - 1)
padx, pady, h = 30, 18, 40
x1, y1 = 1280 - 40, 720 - 36; y0 = y1 - (h + 2 * pady); x0 = x1 - w - 2 * padx
sh = Image.new('L', im.size, 0); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 6, x1, y1 + 6), 999, fill=170)
im.paste((0, 0, 0), mask=sh.filter(ImageFilter.GaussianBlur(12)))
ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
od.rounded_rectangle((x0, y0, x1, y1), 999, fill=(16, 16, 18, 225), outline=(255, 214, 120, 255), width=4)
im = Image.alpha_composite(im.convert('RGBA'), ov); d = ImageDraw.Draw(im); x = x0 + padx
for c in label:
    d.text((x, (y0 + y1) / 2), c, font=F, fill=(255, 236, 190), anchor='lm'); x += d.textlength(c, font=F) + sp
im.convert('RGB').save(out, quality=92)
