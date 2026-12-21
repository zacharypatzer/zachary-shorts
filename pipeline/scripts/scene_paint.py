#!/usr/bin/env python3
"""People Rebuild Short (no face: the song is about a friend): one plate by the sink, days and nights go by, then a roller paints the bare wall. scene_paint.py CFG.json"""
import sys, json
from scene_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); rng = np.random.default_rng(5); CT = 1500
nz = (cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(f32), (0, 0), 2.2) * 9)[..., None]; WX0, WX1, WY0, WY1 = 330, 750, 860, 1330
old = f32([126, 128, 126]) + nz
for x0, y0, x1, y1 in ((66, 880, 250, 1120), (840, 940, 1010, 1160)):      # where pictures used to hang
    g = (np.clip(np.minimum(XG - x0, x1 - XG) / 3, 0, 1) * np.clip(np.minimum(YG - y0, y1 - YG) / 3, 0, 1))[..., None]; old = old + g * f32([20, 21, 21]); cv2.circle(old, ((x0 + x1) // 2, y0 - 26), 6, (50, 54, 58), -1, cv2.LINE_AA)
new = f32([172, 160, 48]) + nz * .7; BW = 224
def kitchen(d, k, im):                 # counter, sink, tap, one plate and fork
    d.rectangle([0, 0, W * k, 60 * k], fill=(214, 208, 198, 255)); d.rectangle([0, 60 * k, W * k, 74 * k], fill=(150, 142, 130, 255)); d.rectangle([0, 74 * k, W * k, 430 * k], fill=(92, 104, 112, 255))
    for x in (30, 380, 730): d.rounded_rectangle([x * k, 104 * k, (x + 320) * k, 420 * k], 10 * k, outline=(66, 76, 84, 255), width=6 * k); d.ellipse([(x + 270) * k, 140 * k, (x + 292) * k, 162 * k], fill=(200, 196, 186, 255))
KIT = drawn(W, 420, kitchen, 1)
def tap(d, k, im):
    d.rounded_rectangle([60 * k, 214 * k, 420 * k, 262 * k], 12 * k, fill=(168, 176, 182, 255), outline=(112, 120, 126, 255), width=4 * k); d.rounded_rectangle([82 * k, 226 * k, 398 * k, 262 * k], 8 * k, fill=(84, 92, 98, 255))
    d.line([(240 * k, 216 * k), (240 * k, 84 * k)], fill=(196, 204, 210, 255), width=22 * k); d.arc([240 * k - 11 * k, 30 * k, 350 * k, 138 * k], 180, 360, fill=(196, 204, 210, 255), width=22 * k); d.line([(339 * k, 84 * k), (339 * k, 124 * k)], fill=(196, 204, 210, 255), width=22 * k); d.rounded_rectangle([222 * k, 168 * k, 258 * k, 218 * k], 6 * k, fill=(168, 176, 182, 255)); d.line([(258 * k, 188 * k), (304 * k, 176 * k)], fill=(168, 176, 182, 255), width=12 * k)
TAP = drawn(480, 270, tap)
def plate(d, k, im):
    d.ellipse([10 * k, 20 * k, 250 * k, 78 * k], fill=(246, 244, 238, 255), outline=(176, 172, 164, 255), width=3 * k); d.ellipse([54 * k, 30 * k, 206 * k, 66 * k], fill=(226, 223, 214, 255)); d.ellipse([92 * k, 22 * k, 170 * k, 56 * k], fill=(196, 134, 66, 255)); d.ellipse([104 * k, 18 * k, 158 * k, 44 * k], fill=(222, 164, 88, 255))
    d.line([(268 * k, 66 * k), (330 * k, 40 * k)], fill=(190, 196, 202, 255), width=7 * k); [d.line([(330 * k, 40 * k), ((352 + i) * k, (24 + 7 * i) * k)], fill=(190, 196, 202, 255), width=3 * k) for i in range(3)]
PLA = drawn(370, 90, plate)
def cup(d, k, im): d.rounded_rectangle([10 * k, 10 * k, 84 * k, 100 * k], 12 * k, fill=(236, 122, 84, 255)); d.arc([66 * k, 28 * k, 116 * k, 80 * k], -90, 90, fill=(236, 122, 84, 255), width=11 * k)
CUP = drawn(124, 110, cup)
def roller(d, k, im):
    d.rounded_rectangle([0, 0, 224 * k, 74 * k], 16 * k, fill=(70, 186, 196, 255), outline=(24, 120, 130, 255), width=4 * k); d.line([(224 * k, 37 * k), (252 * k, 37 * k), (252 * k, 118 * k), (112 * k, 118 * k), (112 * k, 150 * k)], fill=(120, 126, 132, 255), width=10 * k); d.rounded_rectangle([98 * k, 146 * k, 126 * k, 640 * k], 12 * k, fill=(150, 98, 54, 255))
ROL = drawn(262, 644, roller); st = np.zeros((H, W), np.uint8)
for _ in range(60): cv2.circle(st, (int(rng.uniform(WX0, WX1) * 8), int(rng.uniform(WY0, 1200) * 8)), int(rng.uniform(1, 2.4) * 8), 220, -1, cv2.LINE_AA, 3)
st = st[..., None].astype(f32) / 255; g01 = np.clip((YG - WY0) / (WY1 - WY0), 0, 1)[..., None]; WM = (np.clip(np.minimum(XG - WX0, WX1 - XG) / 2, 0, 1) * np.clip(np.minimum(YG - WY0, WY1 - YG) / 2, 0, 1))[..., None]
def pic(w, h, sky, hill, two):          # framed pictures that get taken off the wall
    def fn(d, k, im):
        d.rectangle([0, 0, w * k, h * k], fill=(112, 74, 44, 255)); d.rectangle([14 * k, 14 * k, (w - 14) * k, (h - 14) * k], fill=(244, 240, 230, 255)); d.rectangle([28 * k, 28 * k, (w - 28) * k, (h - 28) * k], fill=sky)
        d.rectangle([28 * k, (h * .68) * k, (w - 28) * k, (h - 28) * k], fill=hill)
        for x in two: d.ellipse([(x - 15) * k, (h * .42) * k, (x + 15) * k, (h * .42 + 30) * k], fill=(52, 46, 48, 255)); d.rounded_rectangle([(x - 21) * k, (h * .42 + 32) * k, (x + 21) * k, (h * .42 + 88) * k], 14 * k, fill=(52, 46, 48, 255))
    return drawn(w, h, fn)
PICS = [(pic(192, 248, (250, 190, 120, 255), (120, 140, 90, 255), (74, 118)), 158, 1000, -1), (pic(178, 228, (150, 196, 226, 255), (70, 120, 150, 255), (68, 110)), 925, 1050, 1)]
P0, P1 = C['paint']; ST = 5; edge = [cv2.GaussianBlur(rng.normal(0, 1, H).astype(f32)[:, None], (0, 0), 14)[:, 0] * 26 for _ in range(ST + 1)]
def frame(t):
    c0, c1 = C['days']; ph = np.clip((t - c0) / (c1 - c0), 0, 1); dl = .5 - .5 * np.cos(2 * np.pi * (.08 + ph * 3.42)); go = sm((t - P0 + .2) / 1.0); dl = max(dl, go)        # day and night through the window
    im = old.copy(); u = (t - P0) / (P1 - P0) * ST; ro = None
    for i in range(ST):
        v = u - i
        if v <= 0: break
        v = min(1, v); up = v if i % 2 == 0 else 1 - v; y = -90 + (CT + 60) * (1 - up); x0 = i * (BW - 7) - 2; mk = (np.clip((XG - x0 - edge[i][:, None] * .3) / 3, 0, 1) * np.clip((x0 + BW - XG + edge[i + 1][:, None] * .3) / 3, 0, 1)); mk = mk * (np.clip((YG - y) / 5, 0, 1) if i % 2 == 0 else np.clip((y - YG) / 5, 0, 1)) * np.clip((YG - 0) / 5, 0, 1)
        im = im * (1 - mk[..., None]) + new * mk[..., None]
        if v < 1: ro = (x0 + BW / 2 + 16, y)
    nit = f32([92, 44, 22]) * (.6 + .5 * g01) + st * 190; day = f32([236, 196, 150]) * (1 - g01) + f32([190, 216, 250]) * g01; sky = nit * (1 - dl) + day * dl; mx = ph * 3.42 % 1; cx, cy = WX0 + 60 + (WX1 - WX0 - 120) * mx, 1010 - 90 * np.sin(np.pi * mx)
    amb = .50 + .50 * dl; tint = f32([1.20, 1.0, .88]) * (1 - dl) + f32([.95, 1.0, 1.05]) * dl; im = im * amb * tint
    fr_ = (np.clip(np.minimum(XG - WX0 + 24, WX1 + 24 - XG) / 2, 0, 1) * np.clip(np.minimum(YG - WY0 + 24, WY1 + 24 - YG) / 2, 0, 1))[..., None]; im = im * (1 - fr_) + fr_ * f32([226, 232, 234]) * (.45 + .55 * dl); im = im * (1 - WM) + sky * WM
    for a, b in ((534, 546),): im[WY0:WY1, a:b] = f32([226, 232, 234]) * (.45 + .55 * dl)
    im[1090:1100, WX0:WX1] = f32([226, 232, 234]) * (.45 + .55 * dl); lp = np.exp(-((XG - 540) / 420) ** 2 - ((YG - 1380) / 330) ** 2)[..., None]; im += lp * f32([60, 130, 190]) * .42 * (1 - dl)
    k, a = KIT; im[CT:] = im[CT:] * (1 - a[..., None]) + k * a[..., None] * (amb * tint + lp[CT:] * .25 * (1 - dl))
    lt = amb * tint + .22 * (1 - dl); sprite(im, TAP[0] * lt, TAP[1], 540, 1386); sprite(im, PLA[0] * lt, PLA[1], 236, 1500, 0, .95, .3)
    if ro: sprite(im, ROL[0], ROL[1], ro[0], ro[1] + 290, 0, 1, .35)
    for ((sp, al), x, y, sd), t0 in zip(PICS, C['gone']):
        v = max(0, (t - t0) / .8)
        if v < 1: e = v * v * (3 - 2 * v); sprite(im, sp * lt, al, x + sd * 420 * e, y - 70 * np.sin(np.pi * min(1, v * 1.2)) * (v < .84), sd * -9 * e, 1 + .12 * e, .4)
    s2 = sm((t - C['two']) / .5)
    if s2 > 0: sprite(im, CUP[0], CUP[1] * s2, 850, 1470 - 40 * (1 - s2), 0, 1.05, .3); sprite(im, CUP[0][:, :, [1, 0, 2]], CUP[1] * s2, 970, 1474 - 40 * (1 - s2), 0, 1.05, .3)
    return words(zoom(im, 1.0 + .05 * t / T, 540, 1300) * (1 - SHADE * .8), t, C)
sys.exit(run(frame, C, sys.argv))
