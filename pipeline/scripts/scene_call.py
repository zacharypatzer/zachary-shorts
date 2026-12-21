#!/usr/bin/env python3
"""Book 1 Short: a phone screen at 2 a.m., calling Zach; he picks up; the lines are word for word from the book; then the cover. scene_call.py CFG.json"""
import sys, json, numpy as np, cv2
from scene_cover import him, A
from story_text import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); face, matte = him(); f32 = np.float32
xg, yg = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32)); up, end = C['pickup'], C['end']
cover = cv2.imread(A + f"/assets/book_covers/book{C['book']}.jpg"); ch = 980; cw = int(cover.shape[1] * ch / cover.shape[0]); cover = cv2.resize(cover, (cw, ch), interpolation=cv2.INTER_AREA).astype(f32); cover = np.minimum(cover * 1.28 + 5, 255); cover[:3] = cover[-3:] = cover[:, :3] = cover[:, -3:] = (96, 90, 150)
FS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; sf = lambda z: ImageFont.truetype(FS, z)
wall = np.array([58, 30, 16], f32) * (1 - .55 * np.hypot((xg - 540) / 900, (yg - 1000) / 1300))[..., None].clip(.15, 1)   # calm night-blue call screen
shade = (np.clip(1 - np.arange(H) / 900, 0, 1) * .45)[:, None, None].astype(f32)
def poster(t):                         # his picture as the contact photo: dim and out of focus while it rings, clear when he answers
    q = sm((t - up) / .5); s = 1.16 + .05 * t / T; cx, ey = 532, 1190; P = f32([[s, 0, cx - 535 * s], [0, s, ey - 446 * s]])
    f = cv2.warpAffine(face, P, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(f32); m = cv2.warpAffine(matte, P, (W, H), borderMode=cv2.BORDER_REPLICATE).astype(f32) / 255
    if q < 1: b = 9 * (1 - q) + .01; f = cv2.resize(cv2.GaussianBlur(cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), max(.3, b / 4)), (W, H)) * (1 - q) + f * q; m = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), max(.3, b / 5)), (W, H)) * (1 - q) + m * q
    g = (f @ f32([.11, .59, .3]))[..., None]; cold = g * f32([1.15, .80, .62]) * .74 + f * .08; warm = f * f32([.90, .98, 1.08]) * .98
    return cold * (1 - q) + warm * q, m[..., None], q
def icon(d, k, x, y, c):
    if k == 'mute': d.rounded_rectangle([x - 11, y - 30, x + 11, y + 8], 11, fill=c); d.arc([x - 22, y - 16, x + 22, y + 20], 0, 180, fill=c, width=5); d.line([x, y + 20, x, y + 32], fill=c, width=5)
    if k == 'spk': d.polygon([(x - 26, y - 10), (x - 12, y - 10), (x + 4, y - 26), (x + 4, y + 26), (x - 12, y + 10), (x - 26, y + 10)], fill=c); d.arc([x - 6, y - 18, x + 22, y + 18], -55, 55, fill=c, width=5); d.arc([x - 6, y - 30, x + 36, y + 30], -50, 50, fill=c, width=5)
def handset(col, n=120):
    p = Image.new('RGBA', (n * 2, n * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(p); d.arc([n * .45, n * .75, n * 1.55, n * 1.85], 205, 335, fill=col, width=int(n * .26))
    d.rounded_rectangle([n * .40, n * .98, n * .78, n * 1.34], n * .1, fill=col); d.rounded_rectangle([n * 1.22, n * .98, n * 1.60, n * 1.34], n * .1, fill=col); return p.resize((n, n), Image.LANCZOS)
HS = handset((255, 255, 255, 255))
def ui(fr, t):
    d = ImageDraw.Draw(fr, 'RGBA'); a = 1 - sm((t - end) / .3)
    if a <= 0: return
    live = t >= up; st = (f"{int(t - up) // 60:02d}:{int(t - up) % 60:02d}" if live else 'calling' + '.' * (1 + int(t * 2.5) % 3)); al = int(255 * a)
    fz, fs = sf(56), sf(44); wn, ws = d.textlength('Zach', font=fz), d.textlength(st if live else 'calling...', font=fs); x0 = 540 - (wn + 24 + ws) / 2      # one line under his mouth
    d.text((x0, 1604), 'Zach', font=fz, fill=(255, 255, 255, al), anchor='lm', stroke_width=3, stroke_fill=(0, 0, 0, al // 2)); d.text((x0 + wn + 24, 1606), st, font=fs, fill=((120, 235, 150, al) if live else (205, 215, 235, al)), anchor='lm', stroke_width=2, stroke_fill=(0, 0, 0, al // 2))
    sp = [w for w in C['speaks'] if w[0] <= t < w[1]]
    for i in range(23):                # voice bars: whoever is talking
        h = 5
        if sp: h = 5 + 26 * abs(np.sin(t * 9 + i * .9) * np.sin(t * 5.3 + i * .37)) * np.exp(-((i - 11) / 7) ** 2)
        x = 540 + (i - 11) * 20; c = tuple(sp[0][2]) if sp else (255, 255, 255); d.rounded_rectangle([x - 5, 1662 - h, x + 5, 1662 + h], 5, fill=(*c, int(al * (.95 if sp else .35))))
    for k, x in (('mute', 300), ('spk', 780)): d.ellipse([x - 54, 1768 - 54, x + 54, 1768 + 54], fill=(255, 255, 255, int(46 * a))); icon(d, k, x, 1768, (255, 255, 255, al))
    d.ellipse([540 - 66, 1768 - 66, 540 + 66, 1768 + 66], fill=(232, 58, 52, al)); fr.paste(HS, (540 - 60, 1768 - 72), HS.split()[3].point(lambda v: int(v * a)))
def frame(t):
    f, m, q = poster(t); im = wall * (1 + .10 * q)
    if t < up + .4:                    # soft rings while it rings, so something moves from the first frame
        r = np.hypot(xg - 532, yg - 1120)
        for j in range(3): u = ((t + .35) / 1.5 + j / 3) % 1; im = im + (np.exp(-((r - (330 + 430 * u)) / 16) ** 2) * (1 - u) * (1 - q))[..., None] * f32([190, 130, 90])
        im = im + np.exp(-(r / 520) ** 2)[..., None] * f32([95, 60, 38]) * (.75 + .25 * np.sin(t * 6)) * (1 - q)
    im = im * (1 - m) + f * m; im *= 1 - shade; im[1380:] *= np.linspace(1, .45, H - 1380)[:, None, None]
    e = sm((t - end) / .55)
    if e > 0:                          # call ends, the book is there
        im = im * (1 - .90 * e); z = .92 + .08 * e + .02 * (t - end) / (T - end); w_, h_ = int(cw * z), int(ch * z); x0, y0 = 540 - w_ // 2, int(1165 - h_ / 2 + 160 * (1 - e))
        sh = np.zeros((H // 8, W // 8), f32); cv2.rectangle(sh, (x0 // 8, y0 // 8 + 3), ((x0 + w_) // 8, (y0 + h_) // 8 + 4), 1, -1); im = im * (1 - .65 * e * cv2.resize(cv2.GaussianBlur(sh, (0, 0), 5), (W, H))[..., None])
        c = cv2.resize(cover, (w_, h_), interpolation=cv2.INTER_AREA); im[y0:y0 + h_, x0:x0 + w_] = im[y0:y0 + h_, x0:x0 + w_] * (1 - e) + c * e
    fr = words(im, t, C); ui(fr, t); return fr
sys.exit(run(frame, C, sys.argv))
