#!/usr/bin/env python3
"""From Where I Stand: a number is drawn in the dirt, and the view walks around it: 6, 9, 6. scene_photo_dirt.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('dirt_stick.png'); bh = LIN.shape[0]
# even out the light, cover the stick with clean dirt, then carry the ground on past every edge
low = cv2.resize(cv2.GaussianBlur(cv2.resize(LIN, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), (0, 0), 10, borderType=cv2.BORDER_REFLECT), (BW, bh)); ref = low[int(1250 * R), int(500 * R)]; flat = LIN / (low + .004) * ref; keep = cv2.GaussianBlur((XI > 905).astype(f32), (0, 0), 16)[..., None]; flat = flat * (1 - keep) + np.roll(flat[:, ::-1], 0, 1)[::-1] * keep if 0 else flat * (1 - keep) + flat[:, ::-1] * keep
E_, V_ = 620, 420; G_ = np.pad(flat, ((V_, V_), (E_, E_), (0, 0)), mode='reflect'); GH, GW = G_.shape[:2]
cx, cy_ = E_ + 560 * R, V_ + 1215 * R; gy, gx = np.mgrid[0:GH, 0:GW].astype(f32); n1 = cv2.resize(cv2.GaussianBlur(rng.normal(0, 1, (GH // 3, GW // 3)).astype(f32), (0, 0), 3) * 10, (GW, GH)); n2 = cv2.GaussianBlur(rng.normal(0, 1, (GH, GW)).astype(f32), (0, 0), 2.0) * 7
th = np.linspace(-.62, 2 * np.pi * .985, 90); ST = [(150 - 0 * i, -330 - 0 * i) for i in ()]
arc = [(.0 + 178 * np.cos(a), 118 + 170 * np.sin(a)) for a in np.linspace(np.pi, np.pi * 3, 70)]; tail = [(-178 + 26 * (1 - q) ** 0 * 0 + 330 * q ** 2.1, 118 - 455 * q ** .92) for q in np.linspace(1, 0, 46)]; P = np.array(tail + arc[1:]) * R * 1.12 + [cx, cy_]; d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); d /= d[-1]
when = np.full((GH, GW), 9., f32); dist = np.full((GH, GW), 1e3, f32)
for i in range(len(P) - 1):
    a, b = P[i], P[i + 1]; x0, x1, y0, y1 = int(min(a[0], b[0]) - 90), int(max(a[0], b[0]) + 90), int(min(a[1], b[1]) - 90), int(max(a[1], b[1]) + 90); xx, yy = gx[y0:y1, x0:x1], gy[y0:y1, x0:x1]; v = b - a; k = np.clip(((xx - a[0]) * v[0] + (yy - a[1]) * v[1]) / (v @ v), 0, 1); q = np.hypot(xx - a[0] - k * v[0], yy - a[1] - k * v[1]); m = q < dist[y0:y1, x0:x1]; dist[y0:y1, x0:x1][m] = q[m]; when[y0:y1, x0:x1][m] = (d[i] + (d[i + 1] - d[i]) * k)[m]
wd = 27 * R * (1 + .10 * n1); hgt = -np.clip(1 - (dist / wd) ** 2, 0, 1) ** .7 * 15 + 6.5 * np.exp(-((dist - wd * 1.32) / (wd * .30)) ** 2) * (1 + .5 * n2 + .4 * n1); hgt = hgt + (dist < wd * .95) * n2 * .9
def shaded(p):                             # light comes in low from the left, so the groove has a dark left wall and a bright right one
    on = np.clip((p - when) / .012, 0, 1); h = cv2.GaussianBlur((hgt * on).astype(f32), (0, 0), 1.3); sx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) / 8; sy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) / 8; s = np.clip(1 + (sx * .95 + sy * .28) * .85, .20, 1.9); s = s * (1 - .26 * np.clip(-h / 14, 0, 1)); sh = cv2.warpAffine(np.clip(h, 0, 9), f32([[1, 0, 9], [0, 1, 3]]), (GW, GH)); s = s * (1 - np.clip((sh - h) / 16, 0, .42)); return G_ * s[..., None]
DONE = shaded(2.); DUST = [(rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(.5, 1.6), rng.uniform(0, 6.28)) for _ in range(70)]
def frame(t):
    p = (t - C['draw'][0]) / (C['draw'][1] - C['draw'][0]); p = min(max(p, 0), 1); g = DONE if p >= 1 else shaded(p); spin = lambda s: sm((t - s[0]) / (s[1] - s[0])); a = np.pi * sum(spin(s) for s in C['spins']); mid = sum(np.sin(np.pi * spin(s)) for s in C['spins']); z = (W / BW) * (1.03 + .05 * t / T + .10 * mid); c, s = np.cos(a), np.sin(a)
    ox, oy = XG - 540, (YG - 1235) * 1.0; per = 1 + (oy / 1900) * .16; ux, uy = ox / z / per, oy / z / per; mx, my = cx + c * ux + s * uy, cy_ - s * ux + c * uy; im = cv2.remap(g, mx.astype(f32), my.astype(f32), cv2.INTER_LINEAR if mid > .05 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    lx, ly = c * -1 + 0, -s * -1 * -1; sun = np.exp(-(((XG - 540 - 430 * -np.cos(a)) / 900) ** 2 + ((YG - 1230 - 300 * np.sin(a)) / 760) ** 2))[..., None]; top = np.clip((YG - 180) / 760, 0, 1)[..., None]; im = im * (.30 + .85 * sun) * (.42 + .58 * top) * f32([.94, 1, 1.03])
    if 0 < p < 1: i = int(np.searchsorted(d, p)); q = P[min(i, len(P) - 1)]; dx, dy = q[0] - cx, q[1] - cy_; X0, Y0 = 540 + z * dx, 1235 + z * dy; pf = np.exp(-(((XG - X0 + 24) / 62) ** 2 + ((YG - Y0 + 16) / 40) ** 2))[..., None]; im = im + pf * f32([.10, .17, .27]) * .55
    lay = np.zeros((H, W), np.uint8)
    for x, y, r, ph in DUST: cv2.circle(lay, (int((540 + 560 * np.sin(x * 9 + t * .22 * r + ph)) * 8), int((1150 + 800 * y - 26 * t * r) * 8)), int(r * 2.1 * 8), int(120 + 80 * np.sin(t * 2 + ph)), -1, cv2.LINE_AA, 3)
    im = im + cv2.GaussianBlur(lay.astype(f32) / 255, (0, 0), 1.6)[..., None] * f32([.25, .5, .8]) * .28; im = im * (1 + .18 * im) / (1 + im * .55) * 1.30; im = 255 * np.clip(im, 0, 1) ** (1 / 2.2) + rng.normal(0, 2., (H, W, 1)).astype(f32); return words(im, t, C, None)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
