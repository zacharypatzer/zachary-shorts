#!/usr/bin/env python3
"""Just a Nod Short: the whole picture nods, like the person watching just nodded, and the room warms up on 'I made it back'. scene_nod.py CFG.json"""
import sys, json, numpy as np, cv2
from scene_cover import split, him, A
from story_text import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); f32 = np.float32; rng = np.random.default_rng(8)
bg, _ = split(A + '/out/Just_a_Nod_Facebook_Vertical.jpg'); face, matte = him()
a0, a1 = 236, 880; top, bot = cv2.GaussianBlur(bg[a0 - 14:a0].mean(0)[None], (0, 0), 5)[0], cv2.GaussianBlur(bg[a1:a1 + 14].mean(0)[None], (0, 0), 3)[0]
k = np.linspace(0, 1, a1 - a0)[:, None, None] ** 1.2; bg[a0:a1] = top[None] * (1 - k) + bot[None] * k; bg = bg.astype(f32)
xg, yg = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32)); lum = lambda a: (a @ f32([.11, .59, .3]))[..., None]
beam = np.exp(-(np.abs(xg - 550 - (yg - 1000) * .10) / (150 + np.clip(yg - 900, 0, None) * .30)) ** 2.4) * np.clip((yg - 500) / 500, 0, 1); beam = beam[..., None]
dust = [(rng.random() * W, rng.random() * H, rng.uniform(8, 30), rng.uniform(1.2, 3.6), rng.random() * 6.28) for _ in range(70)]
shade = (np.clip(1 - np.arange(H) / 900, 0, 1) * .30 + np.clip((np.arange(H) - 1480) / 440, 0, 1) * .5)[:, None, None].astype(f32)
def nod(t):                            # down quick, up soft: one natural nod (0..1)
    v = 0
    for n, a in C['nods']:
        u = t - n + .07
        if 0 <= u < .62: v = max(v, a * (sm(u / .17) if u < .17 else 1 - sm((u - .17) / .45)))
    return v
def frame(t):
    q = min(1, sum(g * sm((t - s_) / .9) for s_, g in C['warm']));      # every nod warms the room a little more
    cold = lum(bg) * f32([.92, .80, .70]) * .62 + bg * .12; warm = bg * f32([.70, .98, 1.24]) * 1.02 + beam * f32([48, 104, 150]) * .85; im = cold * (1 - q) + warm * q
    for x, y, v, r, ph in dust: cv2.circle(im, (int((x + 20 * np.sin(t * .7 + ph)) * 8), int(((y - v * t) % H) * 8)), int(r * 8), tuple(float(c) for c in (im[int((y - v * t) % H) % H, int(x) % W] * 1.0 + f32([26, 40, 52]) * (.35 + .75 * q))), -1, cv2.LINE_AA, 3)
    z = 1.10 + .05 * t / T; im = cv2.warpAffine(im, f32([[z, 0, 540 - 540 * z - 10], [0, z, H - H * z]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    s = 1.17 + .07 * t / T; cx, ey = 530, 1186; P = f32([[s, 0, cx - 535 * s], [0, s, ey - 446 * s]])
    f = cv2.warpAffine(face, P, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(f32); m = cv2.warpAffine(matte, P, (W, H), borderMode=cv2.BORDER_REPLICATE)[..., None].astype(f32) / 255
    f = (lum(f) * f32([.98, .88, .80]) * .80 + f * .14) * (1 - q) + f * f32([.84, 1.0, 1.16]) * 1.02 * q; im = im * (1 - m) + f * m
    fr = words(im * (1 - shade), t, C); n = nod(t); a = np.asarray(fr); g = 1.035        # a touch oversize so the nod never shows an edge
    dy, kx = 46 * n, .030 * n; src = f32([[0, 0], [W, 0], [W, H], [0, H]]); w0, w1 = W * g * (1 + kx), W * g * (1 - kx * .2); y0 = -H * (g - 1) * .55 + dy * .55; y1 = y0 + H * g + dy * .5
    dst = f32([[540 - w0 / 2, y0 if y0 <= 0 else y0], [540 + w0 / 2, y0], [540 + w1 / 2, y1], [540 - w1 / 2, y1]])
    return Image.fromarray(cv2.warpPerspective(a, cv2.getPerspectiveTransform(src, dst), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
sys.exit(run(frame, C, sys.argv))
