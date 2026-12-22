#!/usr/bin/env python3
"""Hold It Lightly: a real river keeps running over the stones, a leaf goes by, then the evening sun opens up. scene_photo_river.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('river_stones.png'); bh = LIN.shape[0]; dep = np.clip((YI - 808) / 1240, 0, 1)
ST = [(652, 1125, 58, 26), (980, 1008, 28, 13), (957, 1101, 42, 18), (1075, 1088, 44, 24), (1063, 1044, 46, 16), (915, 1012, 28, 9), (1020, 1184, 58, 22), (915, 1236, 48, 24), (1020, 1250, 74, 30), (973, 1305, 58, 27), (1052, 1284, 30, 18), (1115, 1290, 40, 20), (785, 1396, 70, 28), (612, 1240, 36, 12), (495, 1275, 62, 18), (1105, 1518, 82, 46), (790, 1615, 100, 46), (330, 1745, 225, 115), (745, 1882, 98, 62), (985, 1985, 120, 90), (185, 1500, 80, 42), (125, 1432, 84, 32), (240, 1572, 104, 48), (1145, 1632, 34, 42), (150, 1838, 40, 24), (650, 1960, 70, 60), (620, 1720, 60, 40), (770, 1005, 26, 9), (850, 1190, 32, 10), (1125, 980, 40, 10)]
m = np.zeros((bh, BW), np.uint8)
for x, y, a, b in ST: cv2.ellipse(m, (int(x * R), int(y * R)), (int(a * R * 1.02), int(b * R * 1.04)), 0, 0, 360, 255, -1, cv2.LINE_AA)
STONE = cv2.GaussianBlur(m.astype(f32) / 255, (0, 0), 5)[..., None]; WAT = np.clip((YI - 812) / 26, 0, 1)[..., None] * (1 - STONE)
k9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 7)); low = np.stack([cv2.GaussianBlur(cv2.erode(cv2.GaussianBlur(LIN[..., i], (0, 0), 1.0), k9), (0, 0), 5) for i in range(3)], -1); low = np.minimum(low * 1.15, LIN); HI = (LIN - low)*(1 - STONE)
fx, fy = -.34 * (.25 + dep) * np.where(XI > 500, 1, .75), 1.0 * (.10 + 1.0 * dep); LEN = 78.
yy, xx = np.mgrid[0:bh // 4, 0:BW // 4].astype(f32); nz = [cv2.resize(cv2.GaussianBlur(rng.normal(0, 1, (bh // 4 + 400, BW // 4)).astype(f32), (0, 0), sigmaX=9, sigmaY=4), (BW, bh + 1600)) * 20 for _ in range(2)]
lf = cv2.imread(A + '/assets/plates/leaf_0.png', cv2.IMREAD_UNCHANGED); LA = lf[..., 3].astype(f32) / 255; LF = (lf[..., :3].astype(f32) / 255) ** 2.2; LX = [(0, 860, 960), (.15, 815, 1020), (.35, 735, 1125), (.55, 700, 1250), (.75, 610, 1440), (.9, 610, 1640), (1.0, 640, 1800), (1.15, 660, 2060)]
MIP = [(cv2.resize(LA, None, fx=1 / d, fy=1 / d, interpolation=cv2.INTER_AREA), cv2.resize(LF * LA[..., None], None, fx=1 / d, fy=1 / d, interpolation=cv2.INTER_AREA), d) for d in (1, 2, 4, 8, 16)]          # small versions, so the leaf keeps clean edges
def phase(t, p): u = (t / 1.7 + p) % 1; d = (u - .5) * LEN; return cv2.remap(HI, (X - fx * d).astype(f32), (Y - fy * d).astype(f32), cv2.INTER_LINEAR), 1 - abs(2 * u - 1)
SUN = np.exp(-(((XI - 905) / 420) ** 2 + ((YI - 900) / 620) ** 2))[..., None]; SKY = np.exp(-(((XI - 860) / 380) ** 2 + ((YI - 690) / 170) ** 2))[..., None] * (YI < 830)[..., None]
def frame(t):
    a, wa = phase(t, 0); b, wb = phase(t, .5); o = int(t * 96); n0, n1 = nz[0][1590 - o:1590 - o + bh], nz[1][1590 - int(o * .7):1590 - int(o * .7) + bh]
    base = cv2.remap(low, (X + n0 * 5 * dep).astype(f32), (Y + n1 * 3 * dep).astype(f32), cv2.INTER_LINEAR); hi = (a * wa + b * wb) * np.clip(1 + .55 * (n0 + n1), .25, 2.2)[..., None]; w = LIN * STONE + (1 - STONE) * (base + hi * 1.12); im = LIN * (1 - WAT) + w * WAT
    s0, s1 = C['sun']; k = sm((t - s0) / (s1 - s0)); im = im * (1 + k * SUN * f32([.35, 1.0, 1.7])) + k * SKY * f32([.004, .035, .10]) * (.7 + .3 * np.sin(t)) + k * hi * WAT * f32([.1, .5, 1.0]) * .6
    u = (t - C['leaf'][0]) / (C['leaf'][1] - C['leaf'][0])
    if 0 <= u <= 1.14:
        x = np.interp(u, [p[0] for p in LX], [p[1] for p in LX]) + 9 * np.sin(t * 1.9); y = np.interp(u, [p[0] for p in LX], [p[2] for p in LX]); z = (44 + 190 * np.clip((y - 900) / 1100, 0, 1)) * R / max(LA.shape); la, lf_, d_ = [m for m in MIP if m[2] * z <= 1.0 or m[2] == 1][-1]; M = cv2.getRotationMatrix2D((la.shape[1] / 2, la.shape[0] / 2), 40 * np.sin(t * .9) + t * 34, z * d_); S_ = f32([[1, 0, 0], [0, .52, 0], [0, 0, 1]]); M = (S_ @ np.vstack([M, [0, 0, 1]]))[:2]; c = M @ [la.shape[1] / 2, la.shape[0] / 2, 1]; M[0, 2] += x * R - c[0]; M[1, 2] += y * R - c[1]
        al = cv2.warpAffine(la, M, (BW, bh), flags=cv2.INTER_LINEAR)[..., None] * sm((u + .03) / .05); sh = cv2.GaussianBlur(np.roll(al[..., 0], int(6 * z * 20), 0), (0, 0), 5)[..., None]; im = im * (1 - .45 * sh * (1 - al)); im = im * (1 - al) + cv2.warpAffine(lf_, M, (BW, bh), flags=cv2.INTER_LINEAR) * f32([.6, .8, 1.0]) * sm((u + .03) / .05) * 1.25
    return finish(im, t, T, C, None, gain=1.75, push=(.04, .05), cy=.526, near0=.42, drift=8, shade=.45, dy=-60)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
