#!/usr/bin/env python3
"""Book 3 Short: the little girl's question, while a kid's crayon drawing of Zach and his buggie draws itself. scene_crayon.py CFG.json"""
import sys, json, numpy as np, cv2
from story_text import *
import story_book as sb
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); f32 = np.float32; rng = np.random.default_rng(21); cover = sb.load(3)
fib = sum(cv2.resize(rng.random((H // k, W // k)).astype(f32), (W, H), interpolation=cv2.INTER_CUBIC) * a for k, a in ((1, .35), (3, .35), (9, .3))); fib = (fib - fib.mean()) / fib.std()
xg, yg = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32))
paper = f32([226, 240, 246])[None, None] + fib[..., None] * 3.2 - 26 * (np.hypot((xg - 540) / 1000, (yg - 960) / 1500) ** 2)[..., None]
tooth = np.clip(.80 + fib * .30, 0, 1)        # wax only catches the high spots of the paper
def smooth(P, n=14):
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); o = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for u in np.linspace(0, 1, n, False): o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return np.array(o + [P[-1]])
def wob(p, a=2.6): n = len(p); q = np.cumsum(rng.normal(0, 1, (n, 2)), 0); q -= np.linspace(0, 1, n)[:, None] * q[-1]; q = q / (np.abs(q).max() + 1e-6) * a * 2; return p + q
def ell(cx, cy, rx, ry, a0=-90, a1=285, n=16): a = np.radians(np.linspace(a0, a1, n)); return np.stack([cx + rx * np.cos(a), cy + ry * np.sin(a)], 1)
def scrib(x0, y0, x1, y1, n, tilt=0): o = []; [o.extend([(x0 + rng.uniform(-6, 6), y0 + (y1 - y0) * i / n), (x1 + rng.uniform(-6, 6), y0 + (y1 - y0) * (i + .5) / n + tilt)]) for i in range(n)]; return o
BK, SK, BR, BL, GR, RD, YL, PK, OR, GY = (52, 46, 44), (120, 170, 236), (48, 84, 138), (196, 120, 60), (88, 158, 84), (64, 66, 214), (48, 196, 246), (170, 120, 236), (52, 132, 240), (120, 112, 108)
ST = []                                 # strokes: t0, t1, colour, width, points
def S(t0, d, col, w, pts, a=2.6, raw=False): ST.append((t0, t0 + d, col, w, wob(np.array(pts, float) if raw else smooth(pts), a)))
cx, hy = 400, 1010                      # Zach, as a five-year-old would draw him
S(-9, .1, SK, 13, ell(cx, hy, 128, 136)); S(-9, .1, BK, 15, ell(cx - 44, hy - 24, 7, 9, n=8), 1); S(-9, .1, BK, 15, ell(cx + 44, hy - 24, 7, 9, n=8), 1); S(-9, .1, RD, 10, [(cx - 36, hy + 42), (cx, hy + 60), (cx + 38, hy + 40)])
S(-.25, .85, BR, 13, [(cx - 122, hy + 26), (cx - 96, hy + 70), (cx - 108, hy + 96), (cx - 70, hy + 92), (cx - 78, hy + 138), (cx - 38, hy + 100), (cx - 40, hy + 158), (cx - 4, hy + 106), (cx + 4, hy + 166), (cx + 34, hy + 104), (cx + 46, hy + 154), (cx + 66, hy + 92), (cx + 84, hy + 134), (cx + 98, hy + 72), (cx + 122, hy + 28)])
S(.55, .6, GY, 14, [(cx - 70, hy + 160), (cx - 104, hy + 250), (cx - 104, hy + 372), (cx, hy + 380), (cx + 100, hy + 370), (cx + 98, hy + 250), (cx + 66, hy + 160)])
S(1.1, .9, GY, 15, scrib(cx - 84, hy + 192, cx + 80, hy + 356, 9), 1, True)
S(1.9, .45, BL, 15, [(cx - 48, hy + 384), (cx - 54, hy + 480), (cx - 58, hy + 560), (cx - 100, hy + 566)]); S(2.25, .45, BL, 15, [(cx + 46, hy + 384), (cx + 50, hy + 480), (cx + 56, hy + 560), (cx + 98, hy + 564)])
S(2.7, .4, SK, 13, [(cx + 92, hy + 210), (cx + 170, hy + 262), (cx + 246, hy + 268)]); S(2.9, .4, SK, 13, [(cx - 96, hy + 210), (cx - 160, hy + 290), (cx - 196, hy + 352)])
bx, by = cx + 250, hy + 262             # the buggie
S(3.2, .5, BK, 15, [(bx - 34, by - 6), (bx + 30, by - 12), (bx + 34, by + 130), (bx + 52, by + 268)]); S(3.6, .4, BK, 15, [(bx + 28, by + 60), (bx - 34, by + 160), (bx - 56, by + 268)]); S(3.95, .35, BK, 15, [(bx - 30, by + 122), (bx + 46, by + 120)]); S(4.2, .5, RD, 16, scrib(bx - 34, by + 134, bx + 44, by + 172, 4), 1, True)
S(4.6, .35, BK, 13, ell(bx - 58, by + 296, 28, 28)); S(4.85, .35, BK, 13, ell(bx + 54, by + 296, 28, 28))
gx, gy = 878, 1290                      # the little girl
S(5.4, .5, SK, 12, ell(gx, gy, 62, 66)); S(5.8, .3, OR, 14, [(gx - 60, gy - 24), (gx - 104, gy - 50), (gx - 98, gy + 6)]); S(6.0, .3, OR, 14, [(gx + 60, gy - 24), (gx + 104, gy - 48), (gx + 98, gy + 8)]); S(6.2, .3, OR, 14, [(gx - 58, gy - 30), (gx - 20, gy - 60), (gx + 24, gy - 58), (gx + 60, gy - 26)])
S(6.4, .15, BK, 12, ell(gx - 20, gy - 8, 4, 5, n=6), .6); S(6.5, .15, BK, 12, ell(gx + 22, gy - 8, 4, 5, n=6), .6); S(6.6, .25, RD, 9, [(gx - 24, gy + 22), (gx, gy + 36), (gx + 26, gy + 20)])
S(6.8, .5, PK, 14, [(gx, gy + 68), (gx - 66, gy + 196), (gx, gy + 204), (gx + 66, gy + 194), (gx, gy + 68)]); S(7.2, .5, PK, 13, scrib(gx - 26, gy + 110, gx + 26, gy + 186, 5), 1, True); S(7.6, .25, BL, 12, [(gx - 24, gy + 206), (gx - 26, gy + 280)]); S(7.75, .25, BL, 12, [(gx + 24, gy + 206), (gx + 26, gy + 280)]); S(7.9, .3, SK, 11, [(gx - 34, gy + 108), (gx - 96, gy + 60)])
S(8.3, .5, YL, 14, ell(cx + 2, hy + 52, 30, 20), 1.5); S(8.7, .4, YL, 13, ell(cx + 2, hy + 92, 20, 20), 1.5)     # and now he has a pacifier
S(9.2, .8, BL, 14, [(cx - 118, hy - 70), (cx - 120, hy - 150), (cx - 60, hy - 206), (cx, hy - 216), (cx + 62, hy - 204), (cx + 120, hy - 148), (cx + 118, hy - 70)]); S(9.9, .6, BL, 12, [(cx - 122, hy - 74), (cx - 90, hy - 100), (cx - 60, hy - 82), (cx - 28, hy - 108), (cx, hy - 86), (cx + 30, hy - 108), (cx + 62, hy - 82), (cx + 92, hy - 100), (cx + 122, hy - 74)])   # and a baby bonnet
S(3.0, 1.2, GR, 14, [(40, 1604), (120, 1586), (240, 1600), (380, 1588), (520, 1602), (660, 1590), (800, 1602), (920, 1588), (1044, 1602)]); S(4.2, 1.0, GR, 13, scrib(60, 1628, 1020, 1690, 3), 2, True)
S(10.5, .6, RD, 12, [(gx - 2, gy - 150), (gx - 34, gy - 188), (gx - 64, gy - 160), (gx - 46, gy - 122), (gx - 2, gy - 88), (gx + 44, gy - 124), (gx + 60, gy - 160), (gx + 32, gy - 188), (gx - 2, gy - 150)])   # heart
wax = np.zeros((H, W), np.uint8); done = [0] * len(ST); page = paper.copy(); last = [-99.]
def lay(p0, i, n0, n1):                 # add part of a stroke, with waxy grain
    t0, t1, col, w, p = ST[i]; seg = p[max(0, n0 - 1):n1 + 1]
    if len(seg) < 2: return
    x0, y0 = np.maximum(seg.min(0).astype(int) - w - 4, 0); x1, y1 = seg.max(0).astype(int) + w + 5; x1, y1 = min(x1, W), min(y1, H); m = np.zeros((y1 - y0, x1 - x0), np.uint8)
    cv2.polylines(m, [np.int32((seg - (x0, y0)) * 16)], False, 255, w, cv2.LINE_AA, 4); a = (m.astype(f32) / 255 * tooth[y0:y1, x0:x1] * .93)[..., None]; q = p0[y0:y1, x0:x1]; q[:] = q * (1 - a) + (f32(col) * (1 + .05 * fib[y0:y1, x0:x1, None])) * a
def frame(t):
    global page
    if t < last[0]: page = paper.copy(); done[:] = [0] * len(ST)
    last[0] = t
    for i, (t0, t1, col, w, p) in enumerate(ST):
        n = int(len(p) * min(1, max(0, (t - t0) / (t1 - t0))))
        if n > done[i]: lay(page, i, done[i], n); done[i] = n
    q = sm((t - .9) / 4.4); z = 1.95 * (1 - q) + (1.0 + .02 * t / T) * q; px, py = 400 * (1 - q) + 540 * q, 1010 * (1 - q) + 1300 * q; sx, sy = 540, 1165 * (1 - q) + 1300 * q      # starts close on the face, pulls back as she draws
    im = cv2.warpAffine(page, f32([[z, 0, sx - px * z], [0, z, sy - py * z]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return words(sb.end(im, t, C['end'], T, cover, .93), t, C)
sys.exit(run(frame, C, sys.argv))
