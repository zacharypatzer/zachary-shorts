#!/usr/bin/env python3
"""Giving Time More Life: one birthday candle, blown out on "no"; on "yes" all five catch and the patio lights come on. scene_photo_cake.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('birthday_cake.png'); bh = LIN.shape[0]; WK = [(424, 1115), (496, 1100), (574, 1094), (650, 1104), (722, 1124)]; ORD = [2, 1, 3, 0, 4]; q = np.random.default_rng(2)
rel = np.clip(L_(LIN) / (cv2.GaussianBlur(L_(LIN)[..., 0], (0, 0), 22)[..., None] + .002), .4, 2.2); OBJ = np.maximum(shape916([(300, 1250), (420, 1235), (580, 1232), (740, 1240), (836, 1300), (850, 1430), (1012, 1520), (1005, 1610), (860, 1720), (560, 1760), (260, 1700), (142, 1560), (200, 1470), (298, 1430)], R, bh, 3), sum(shape916([(x - 9 + dx, y + 8), (x + 9 + dx, y + 8), (x + 13 + ex, y + 215), (x - 6 + ex, y + 215)], R, bh, 1.5) for (x, y), dx, ex in zip(WK, (0, 0, 0, 0, 0), (12, 5, 1, -4, -8)))); TB = np.clip((YI - 1150) / 90, 0, 1)[..., None]
GL = [spill(LIN.shape[:2], x, y - 14, 150, R) for x, y in WK]; NEAR = [spill(LIN.shape[:2], x, y - 16, 26, R) for x, y in WK]
def flame(im, x, y, k, t, p):               # a real candle shape: blue foot, bright body, soft tip that leans
    if k <= .01: return
    h, w = 74 * k * (1 + .06 * np.sin(t * 13 + p)), 15.0 * (.6 + .4 * k); x0, y0, x1, y1 = [int(v * R) for v in (x - 40, y - 100, x + 40, y + 14)]; xx, yy = XI[y0:y1, x0:x1], YI[y0:y1, x0:x1]; u = (y + 4 - yy) / h; ln = 5 * np.sin(t * 5.1 + p) * np.clip(u, 0, 1.2) ** 2 + 2.2 * np.sin(t * 17 + p * 2) * np.clip(u, 0, 1.2) ** 2; uu = np.clip(u, 0, 1); wd = w * np.sqrt(np.clip(uu, 1e-4, 1)) * (1 - uu) ** .62 * 1.85; d = np.abs(xx - x - ln) / np.maximum(wd, .35); m = np.clip((1.08 - d) * 3.2, 0, 1) * np.clip(u * 9, 0, 1) * np.clip((1.02 - u) * 8, 0, 1)
    c = f32([.10, .95, 2.3]) * (.55 + .8 * np.clip(1 - d, 0, 1))[..., None] + f32([.9, 1.5, 1.4]) * np.exp(-((d / .55) ** 2 + ((u - .42) / .28) ** 2))[..., None]; c = c * (1 - .7 * np.exp(-(((xx - x) / 4.5) ** 2 + ((u - .13) / .10) ** 2)))[..., None] + f32([1.0, .25, .05]) * (np.exp(-((u - .05) / .07) ** 2) * (d < 1.2))[..., None] * .55; m = cv2.GaussianBlur(m.astype(f32), (0, 0), .9)[..., None] * min(1, k * 1.6); im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - m) + c * m
def cat(x0, y0, x1, y1, sag, n): return [(x0 + (x1 - x0) * i / (n - 1), y0 + (y1 - y0) * i / (n - 1) + sag * 4 * (i / (n - 1)) * (1 - i / (n - 1))) for i in range(n)]
BK = [(x, y, r) for L in ((cat(-30, 560, 760, 470, 130, 9), 20), (cat(700, 480, 1200, 640, 100, 6), 22), (cat(-30, 790, 1190, 760, 100, 13), 13)) for x, y in L[0] for r in [L[1]]]; BP = [q.uniform(0, 1) for _ in BK]; TREE = (np.exp(-((YI - 1010) / 190) ** 2) * np.clip((1125 - YI) / 130, 0, 1) ** 1.5)[..., None]
def frame(t):
    ks = [0.] * 5; f0, o = C['first'], C['blow']; ks[2] = sm((t - f0) / .35) * (1 - sm((t - o) / .22)) * (1 - .45 * np.exp(-((t - o + .12) / .14) ** 2)); 
    for i, s in zip(ORD, C['lit']): ks[i] = max(ks[i], sm((t - s) / .30) * (1 + .35 * np.exp(-max(t - s, 0) * 4) * (t > s)))
    sg = sm((t - C['sing'] + .3) / .8); im = LIN * f32([1.05, .96, .88]) * .80; l0, l1 = C['lights']; lk = sm((t - l0) / (l1 - l0))
    for i, k in enumerate(ks):
        if k > .01: f = k * (.94 + .06 * np.sin(t * 11 + i * 2) + .03 * np.sin(t * 23 + i)); im = im + (LIN * 9 + .004 * rel) * GL[i] * f32([.18, .58, 1.10]) * f * (.17 + .06 * sg) + NEAR[i] * f32([.010, .050, .13]) * f
    if lk > 0:
        im = im + TREE * f32([.030, .022, .016]) * lk * (1 - OBJ); lay = np.zeros((bh, BW), f32)
        for (x, y, r), p in zip(BK, BP):
            a = float(np.clip((lk * 1.5 - p * .5) * 1.5, 0, 1) * (.88 + .12 * np.sin(t * 1.6 + p * 9)))
            if a > 0: cv2.circle(lay, (int((x + 6 * np.sin(t * .5)) * R * 8), int(y * R * 8)), int(r * R * 8), a, -1, cv2.LINE_AA, 3)
        b = cv2.GaussianBlur(lay, (0, 0), 3)[..., None]; hz = cv2.resize(cv2.GaussianBlur(cv2.resize(lay, (BW // 8, bh // 8), interpolation=cv2.INTER_AREA), (0, 0), 9), (BW, bh))[..., None]; im = im + (b * f32([.06, .27, .58]) + hz * f32([.05, .22, .48])) * (1 - OBJ) * (.75 + .35 * sg) + TB * LIN * f32([.2, .8, 1.4]) * lk * .8
    d = t - o
    if 0 < d < 3.6: x, y = WK[2]; im = im + smoke((bh, BW), x * R, (y - 6) * R, t, 430 * R * sm(d / 1.3 + .12), 26 * R, 2.0, rise=120) * f32([.17, .16, .155]) * sm(d / .25) * (1 - sm((d - 1.4) / 2.0)) * 1.0 + NEAR[2] * f32([.0, .02, .16]) * np.exp(-d * 1.6)
    for i, (x, y) in enumerate(WK): flame(im, x, y, ks[i], t, i * 1.9)
    return finish(im, t, T, C, None, gain=1.75, push=(.045, .055), cy=.526, near0=.5, drift=6, shade=.5, dy=20)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
