#!/usr/bin/env python3
"""Book 2 Short: a wind chime swings in the evening light, goes still on 'My wife was', and moves again at the end. scene_chime.py CFG.json"""
import sys, json, numpy as np, cv2
from scene_cover import split, A
from story_text import *
import story_book as sb
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); f32 = np.float32; rng = np.random.default_rng(4); cover = sb.load(2)
raw, _ = split(A + '/out/Who_You_Stay_For_Facebook_Vertical.jpg'); a0, a1 = 236, 878; top, bot = raw[a0 - 14:a0].mean(0), raw[a1:a1 + 14].mean(0); k = np.linspace(0, 1, a1 - a0)[:, None, None]; raw[a0:a1] = top[None] * (1 - k) + bot[None] * k
ev = cv2.GaussianBlur(cv2.resize(raw[60:1270, 70:1000].astype(f32), (1500, 2000), interpolation=cv2.INTER_CUBIC), (0, 0), 15)      # his own cover art's evening sky and trees, out of focus
xg, yg = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32))
bok = [(rng.random() * 1200 - 60, rng.uniform(980, 1800), rng.uniform(16, 52), rng.random() * 6.28, rng.uniform(.4, 1)) for _ in range(26)]
def wind(t): return sum(a * np.exp(-max(0, t - s) / d) * (1 if t >= s else max(0, 1 - (s - t) / .5)) for s, a, d in C['gusts'])
dt = 1 / 120.; N = int((T + 2.5) / dt); PX = 7                                       # pendulums: 5 tubes, the clapper and the sail, pushed by the gusts
Lp = f32([.62, .72, .84, .72, .62, .55, .95]); th = np.zeros(PX); om = np.zeros(PX); TH = np.zeros((N, PX))
for i in range(N):
    t = i * dt - 2.5; g = wind(t) if t > -2.4 else .8; f = g * (1.6 * np.sin(t * 2.6 + np.arange(PX) * .9) + 1.1 * np.sin(t * 5.3 + np.arange(PX) * 1.7) + .6 * np.sin(t * 9.1 + np.arange(PX) * 2.3)); f[6] *= 1.5
    om += (-9.8 / Lp * 1.6 * th - C['damp'] * om * (1.0 + 2.2 * (g < .06)) + f) * dt; th += om * dt; TH[i] = th
K = 1.52; CX, CY = 540, 800; TUB = [(-104 * K, 330 * K), (-54 * K, 392 * K), (0, 448 * K), (54 * K, 392 * K), (104 * K, 330 * K)]       # x offset, length
def tube(im, x0, y0, a, sl, ln, wd, li):
    d = f32([np.sin(a), np.cos(a)]); n = f32([d[1], -d[0]]); s = f32([x0, y0]) + d * sl; e = s + d * ln
    cv2.line(im, (int(x0 * 16), int(y0 * 16)), (int((s + d * 10)[0] * 16), int((s + d * 10)[1] * 16)), (70, 84, 96), 3, cv2.LINE_AA, 4); c = np.array([s + n * wd, e + n * wd, e - n * wd, s - n * wd]); x1, y1 = np.maximum(c.min(0).astype(int) - 3, 0); x2, y2 = c.max(0).astype(int) + 4; x2, y2 = min(x2, W), min(y2, H)
    X, Y = np.meshgrid(np.arange(x1, x2, dtype=f32), np.arange(y1, y2, dtype=f32)); u = ((X - s[0]) * n[0] + (Y - s[1]) * n[1]) / wd; v = (X - s[0]) * d[0] + (Y - s[1]) * d[1]
    al = np.clip((1 - np.abs(u)) * wd + .5, 0, 1) * np.clip(v + .5, 0, 1) * np.clip(ln - v + .5, 0, 1); sh = .20 + .50 * np.exp(-((u + .42) / .20) ** 2) * li + .62 * np.exp(-((u - .50) / .14) ** 2) * (li * .6 + .5) + .22 * (1 - u * u)
    col = f32([168, 196, 214])[None, None] * sh[..., None] + np.exp(-((u + .42) / .09) ** 2)[..., None] * f32([120, 190, 235]) * .55 * li; hole = np.exp(-((v - 20) ** 2 + (u * wd) ** 2) / 14)[..., None]; col = col * (1 - .8 * hole) * (1 - .35 * np.clip(1 - (ln - v) / 9, 0, 1)[..., None]); p = im[y1:y2, x1:x2]; p[:] = p * (1 - al[..., None]) + np.minimum(col, 250) * al[..., None]
def wood(im, cx, cy, rx, ry, th_, c):
    cv2.ellipse(im, (int(cx), int(cy + th_)), (rx, ry), 0, 0, 360, tuple(v * .55 for v in c), -1, cv2.LINE_AA); cv2.rectangle(im, (int(cx - rx), int(cy)), (int(cx + rx), int(cy + th_)), tuple(v * .62 for v in c), -1); cv2.ellipse(im, (int(cx), int(cy)), (rx, ry), 0, 0, 360, c, -1, cv2.LINE_AA); cv2.ellipse(im, (int(cx), int(cy)), (int(rx * .72), int(ry * .70)), 0, 0, 360, tuple(v * .92 for v in c), 2, cv2.LINE_AA)
def chime(im, t):
    A_ = TH[min(N - 1, int((t + 2.5) / dt))]; tilt = A_[:5].mean() * .25; li = 1.0; cx = CX + 40 * tilt
    for s in (-1, 1): cv2.line(im, (CX, 0), (int(cx + s * 96 * K), CY + 6), (74, 92, 108), 4, cv2.LINE_AA)
    cv2.line(im, (CX, 0), (int(cx), CY), (74, 92, 108), 4, cv2.LINE_AA)
    for i in (1, 3): tube(im, cx + TUB[i][0] * .8, CY + 14, A_[i], 64 * K, TUB[i][1], 13 * K, li * .7)
    a = A_[5]; px, py = cx + np.sin(a) * 236 * K, CY + np.cos(a) * 236 * K; cv2.line(im, (int(cx), CY + 20), (int(px), int(py)), (60, 74, 88), 3, cv2.LINE_AA); wood(im, px, py, int(40 * K), int(11 * K), int(13 * K), (58, 98, 142))
    b = A_[6]; sx, sy = px + np.sin(b) * 268 * K, py + np.cos(b) * 268 * K; cv2.line(im, (int(px), int(py + 12)), (int(sx), int(sy)), (60, 74, 88), 3, cv2.LINE_AA)
    for i in (0, 4, 2): tube(im, cx + TUB[i][0], CY + 22, A_[i], 70 * K, TUB[i][1], 15 * K, li)
    d = f32([np.sin(b * 1.3), np.cos(b * 1.3)]); n = f32([d[1], -d[0]]); sail = np.array([f32([sx, sy]), f32([sx, sy]) + d * 60 * K + n * 38 * K, f32([sx, sy]) + d * 128 * K, f32([sx, sy]) + d * 60 * K - n * 38 * K]); cv2.fillPoly(im, [np.int32(sail * 16)], (52, 92, 136), cv2.LINE_AA, 4); cv2.polylines(im, [np.int32(sail * 16)], True, (84, 134, 182), 2, cv2.LINE_AA, 4)
    wood(im, cx, CY, int(138 * K), int(32 * K), int(20 * K), (64, 108, 154))
shade = (np.clip(1 - np.arange(H) / 900, 0, 1) * .42 + np.clip((np.arange(H) - 1500) / 420, 0, 1) * .5)[:, None, None].astype(f32)
def frame(t):
    z = 1.0 + .06 * t / T; im = cv2.warpAffine(ev, f32([[z, 0, 540 - 750 * z + 60], [0, z, 960 - 1000 * z]]), (W, H), borderMode=cv2.BORDER_REFLECT) * f32([.74, .86, 1.02]) * .92
    sun = cv2.resize(np.exp(-((xg[::8, ::8] - 620) ** 2 + (yg[::8, ::8] - 1150) ** 2) / (2 * 330 ** 2)), (W, H))[..., None]; im += sun * f32([40, 105, 165]) * .62
    q = np.zeros((H // 2, W // 2, 3), f32)
    for x, y, r, ph, b in bok: cv2.circle(q, (int(x / 2), int(y / 2)), int(r / 2), tuple(float(v) for v in f32([60, 130, 185]) * b * (.34 + .14 * np.sin(t * .9 + ph))), -1, cv2.LINE_AA)
    im += cv2.resize(cv2.GaussianBlur(q, (0, 0), 1.6), (W, H)); im = im.copy(); chime(im, t)
    return words(sb.end(im * (1 - shade), t, C['end'], T, cover, .92), t, C)
sys.exit(run(frame, C, sys.argv))
