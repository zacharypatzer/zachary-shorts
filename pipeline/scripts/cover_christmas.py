#!/usr/bin/env python3
"""Covers for the two Christmas songs (Dec 2026), same series layout as cover_critic_eyes.py.
presents_to_open: 1960s Christmas-morning scene, Crimson Text Bold Italic, cream to gold, deep red outline.
i_aint_a_rapper: late-night wrapping table, Montserrat Black Italic, white to icy blue, navy outline.
usage: cover_christmas.py SLUG out.png [clean]"""
import sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

D = '/home/claude/zachary-shorts/pipeline'
GFS = '/usr/share/fonts/truetype/google-fonts/ofl'
INTER_SB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
S = 1668
slug, out = sys.argv[1], sys.argv[2]
CFG = {
 'presents_to_open': dict(title='Presents to Open', font=f'{GFS}/crimsontext/CrimsonText-BoldItalic.ttf', wght=None,
     top='#fff6e0', bot='#f2b33d', outline='#4a0a0a', tint=[0.80, 0.88, 1.00], glow=[0, 10, 30], topdark=0.42),
 'i_aint_a_rapper': dict(title="I AIN’T A RAPPER", font=f'{GFS}/montserrat/Montserrat-Italic[wght].ttf', wght=900,
     top='#ffffff', bot='#8fd3ff', outline='#06122a', tint=[0.66, 0.76, 0.92], glow=[10, 8, 4], topdark=0.30),
}[slug]

def hexc(h):
    h = h.lstrip('#'); return np.array([int(h[4:6], 16), int(h[2:4], 16), int(h[0:2], 16)], np.float32)

sc = cv2.imread(f'/home/claude/songs/{slug}/scene_src.jpg')
img = cv2.resize(sc, (S, S), interpolation=cv2.INTER_AREA).astype(np.float32)
yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)

P = cv2.imread(f'{D}/assets/face_src.jpg').astype(np.float32)
mP = cv2.imread(f'{D}/songs/say_thank_you_for_me/matte.png', 0).astype(np.float32) / 255
M = np.load(f'{D}/songs/say_thank_you_for_me/M_face.npy')
core = cv2.erode((mP > 0.95).astype(np.float32), np.ones((5, 5), np.uint8))
F = cv2.GaussianBlur(P * core[..., None], (0, 0), 4) / np.maximum(cv2.GaussianBlur(core, (0, 0), 4)[..., None], 1e-4)
band = cv2.GaussianBlur(cv2.dilate(((mP > 0.02) & (mP < 0.98)).astype(np.float32), np.ones((7, 7), np.uint8)), (0, 0), 2)[..., None]
P = P * (1 - band) + F * band
Pw = cv2.warpAffine(P, M, (S, S), flags=cv2.INTER_LANCZOS4)
a = cv2.warpAffine(mP, M, (S, S), flags=cv2.INTER_LINEAR)
a = cv2.GaussianBlur(np.clip((a - 0.08) / 0.84, 0, 1), (0, 0), 0.8)
right = M[0, 0] * P.shape[1] + M[0, 2]
a *= np.clip((right - 4 - xx) / 110, 0, 1)
Pw = Pw * np.array(CFG['tint'], np.float32)
Pw = Pw + np.clip((yy - 0.45 * S) / (0.55 * S), 0, 1)[..., None] * np.array(CFG['glow'], np.float32)
img = img * (1 - a[..., None]) + Pw * a[..., None]
fade = 1 - 0.5 * np.clip((yy - 0.80 * S) / (0.20 * S), 0, 1) ** 1.4
fade *= 1 - CFG['topdark'] * np.clip((0.36 * S - yy) / (0.36 * S), 0, 1) ** 1.2
vig = 1 - 0.22 * np.clip(((xx - S / 2) / (S * 0.75)) ** 2 + ((yy - S * 0.55) / (S * 0.8)) ** 2, 0, 1)
img *= (fade * vig)[..., None]

def mask(fn):
    m = Image.new('L', (S, S), 0); fn(ImageDraw.Draw(m)); return np.asarray(m, np.float32) / 255.0

def styled(img, A, ft, fb, ol, ow, top, bot, shadow=0.65):
    A_out = cv2.GaussianBlur(cv2.dilate(A, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * ow + 1, 2 * ow + 1))), (0, 0), 0.8)
    sh = cv2.GaussianBlur(np.roll(np.roll(A_out, 10, 0), 6, 1), (0, 0), 9) * shadow
    img = img * (1 - sh[..., None]); img = img * (1 - A_out[..., None]) + hexc(ol) * A_out[..., None]
    t = np.clip((yy - top) / max(1, bot - top), 0, 1)[..., None]
    col = hexc(ft) * (1 - t) + hexc(fb) * t
    gy, gx = np.gradient(cv2.GaussianBlur(A, (0, 0), 3))
    col = col + np.clip(-(gx * 0.6 + gy * 0.8) * 9, -1, 1)[..., None] * 70
    return img * (1 - A[..., None]) + np.clip(col, 0, 255) * A[..., None]

if 'clean' in sys.argv[3:]:
    cv2.imwrite(out, np.clip(img, 0, 255).astype(np.uint8))
    cv2.imwrite(out.replace('_clean.png', '_alpha.png'), np.clip(a * 255, 0, 255).astype(np.uint8)); sys.exit()

title = CFG['title']
d0 = ImageDraw.Draw(Image.new('L', (8, 8)))
def fnt(sz):
    f = ImageFont.truetype(CFG['font'], sz)
    if CFG['wght']: f.set_variation_by_axes([CFG['wght']])
    return f
for sz in range(400, 100, -4):
    f = fnt(sz); l, t, r, b = d0.textbbox((0, 0), title, font=f, anchor='ls')
    if r - l <= S * 0.84 and (-t) <= 230: break
l, t, r, b = d0.textbbox((0, 0), title, font=f, anchor='ls')
base = 360; tx = (S - (r - l)) / 2 - l
A = mask(lambda d: d.text((tx, base), title, font=f, fill=255, anchor='ls'))
img = styled(img, A, CFG['top'], CFG['bot'], CFG['outline'], 9, base + t, base + 10, 0.8)
fa = ImageFont.truetype(INTER_SB, 54); art, sp = 'ZACHARY PATZER', 20
wid = sum(d0.textlength(c, font=fa) for c in art) + sp * (len(art) - 1)
def draw_art(d):
    x = (S - wid) / 2
    for c in art: d.text((x, 112), c, font=fa, fill=255, anchor='ls'); x += d.textlength(c, font=fa) + sp
img = styled(img, mask(draw_art), '#fffaf1', '#ffe6c4', '#0a0f1f', 4, 70, 112, 0.55)
cv2.imwrite(out, np.clip(img, 0, 255).astype(np.uint8)); print(out, sz)
