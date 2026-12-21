#!/usr/bin/env python3
"""Only The Strong Survive Short: he's inside a grey stone shell; light shows through the cracks, then the pieces fall away. scene_shell.py CFG.json"""
import sys, json
from scene_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); rng = np.random.default_rng(12)
bg, _ = split(A + '/out/Only_The_Strong_Survive_Facebook_Vertical.jpg'); a0, a1 = 260, 860; t0, b0 = cv2.GaussianBlur(bg[a0 - 14:a0].mean(0)[None], (0, 0), 30)[0], cv2.GaussianBlur(bg[a1:a1 + 14].mean(0)[None], (0, 0), 30)[0]; k = np.linspace(0, 1, a1 - a0)[:, None, None]; bg[a0:a1] = t0 * (1 - k) + b0 * k; bg = cv2.GaussianBlur(bg.astype(f32), (0, 0), 5)
S, CX, EY = 1.06, 540, 1262; F, M = place(S, CX, EY); M1 = M[..., 0]
nz = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(f32), (0, 0), 1.3) * 26 + cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(f32), (0, 0), 14) * 150
L = cv2.GaussianBlur(lum(F), (0, 0), 2.2); stone = (np.clip(L * .72 + 46, 0, 190)[..., None] + nz[..., None] * .55) * f32([1.03, 1.0, .97])      # his own portrait, turned to stone
N = 74; pts = np.stack([rng.uniform(190, 890, N * 6), rng.uniform(880, 1920, N * 6)], 1); keep = [pts[0]]
for p in pts:
    if len(keep) < N and min(np.hypot(*(p - q)) for q in keep) > 82: keep.append(p)
keep = np.array(keep); wob = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(f32), (0, 0), 12) * 330 for _ in range(2)]
D = np.stack([np.hypot(XG + wob[0] - p[0], YG + wob[1] - p[1]) for p in keep]); lab = D.argmin(0); ds = np.partition(D, 1, axis=0); gap = ds[1] - ds[0]; del D
core = np.clip((5.5 - gap) / 4, 0, 1) * M1; glow = cv2.GaussianBlur(core, (0, 0), 9) * 2.2
ox, oy = 640, 1010; far = np.hypot(XG - ox, YG - oy) + wob[0] * .8                      # cracks spread from here
order = np.array([np.hypot(p[0] - 560, (p[1] - 1262) * .8) for p in keep]); order = (order - order.min()) / np.ptp(order)
pc = []
for i in range(len(keep)):
    m = ((lab == i) * M1).astype(f32); ys, xs = np.nonzero(m > .02)
    if len(ys) < 60: continue
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; e = np.clip((gap[y0:y1, x0:x1] - 2) / 3, .45, 1)[..., None]
    pc.append((C['fall'][0] + order[i] * (C['fall'][1] - C['fall'][0]) + rng.uniform(0, .12), (x0 + x1) / 2, (y0 + y1) / 2, stone[y0:y1, x0:x1] * e, m[y0:y1, x0:x1], rng.uniform(-150, 150) + (((x0 + x1) / 2) - 540) * .5, rng.uniform(-170, 170), y0, y1, x0, x1))
def frame(t):
    R = np.interp(t, *zip(*C['crack'])); q = sm((t - C['fall'][0]) / (C['fall'][1] - C['fall'][0] + .7)); im = lum(bg) * f32([.62, .52, .48]) * .62 * (1 - q) + bg * f32([.72, .92, 1.15]) * 1.0 * q
    im = im * (1 - M) + warm(F, 1.0) * M; show = np.clip((R - far) / 26, 0, 1); hold = np.zeros((H, W), f32); st = np.zeros((H, W, 3), f32)
    for t0, cx, cy, s, m, vx, w_, y0, y1, x0, x1 in pc:
        if t < t0: hold[y0:y1, x0:x1] += m; st[y0:y1, x0:x1] += s * m[..., None]
    h = hold[..., None]; im = im * (1 - np.clip(h, 0, 1)) + st
    ck = (core * show * np.clip(cv2.GaussianBlur(hold, (0, 0), 3) * 1.4, 0, 1))[..., None]; gk = (glow * show * np.clip(hold * 1.2, 0, 1))[..., None]; pu = .85 + .15 * np.sin(t * 2.6); im = im * (1 - ck) + f32([120, 214, 255]) * ck; im += gk * f32([40, 120, 220]) * pu
    for t0, cx, cy, s, m, vx, w_, y0, y1, x0, x1 in pc:
        u = t - t0
        if 0 <= u < 1.3: sprite(im, s, m * (1 - sm((u - .7) / .6)), cx + vx * u, cy - 60 * u + 1050 * u * u, w_ * u, 1 - .1 * u, .35)
    return words(zoom(im, 1.0 + .055 * t / T, 540, 1262) * (1 - SHADE), t, C)
sys.exit(run(frame, C, sys.argv))
