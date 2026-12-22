#!/usr/bin/env python3
"""Footprints of Gold: real shoe prints on a path at dusk fill with gold light one after another. scene_photo_gold.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('footprints_path.png'); bh = LIN.shape[0]
PR = [[(455, 1635, 60, 68), (468, 1795, 58, 66)], [(706, 1727, 64, 88), (690, 1890, 68, 84)], [(625, 1388, 41, 50), (612, 1447, 41, 25)], [(507, 1230, 31, 20), (521, 1274, 32, 16)], [(602, 1137, 27, 15), (597, 1165, 25, 10)], [(533, 1076, 23, 11), (543, 1096, 21, 7)], [(602, 1027, 18, 8), (594, 1042, 17, 5)], [(536, 995, 16, 6), (546, 1004, 13, 4)], [(594, 967, 15, 7)], [(537, 944, 16, 5)], [(569, 926, 12, 5)], [(536, 909, 14, 5)], [(573, 894, 11, 4)], [(540, 882, 12, 4)], [(566, 873, 9, 3)], [(540, 863, 9, 3)], [(566, 857, 8, 2.5), (541, 849, 8, 2)], [(561, 841, 7, 2), (543, 833, 7, 2)], [(560, 824, 6, 2), (545, 816, 6, 2)], [(557, 807, 5, 2), (547, 799, 5, 2)], [(553, 790, 5, 2), (550, 780, 5, 2)]]
lg = L_(LIN)[..., 0]; loc = cv2.GaussianBlur(lg, (0, 0), 24); rel = np.clip(lg / (loc + .002), .25, 2.6); u8 = (LIN ** (1 / 2.2) * 255).astype(np.uint8); n = cv2.GaussianBlur(rng.normal(0, 1, (bh, BW)).astype(f32), (0, 0), 5) * 17; MK = []
for i, pr in enumerate(PR):
    m = np.zeros((bh, BW), f32)
    for x, y, a, b in pr: d = ((XI - x) / a) ** 2 + ((YI - y) / b) ** 2; m = np.maximum(m, np.clip((1.04 + .10 * n * min(1, a / 40) - d) / (.22 if a > 25 else .5), 0, 1))
    ys, xs = np.where(m > 0); y0, y1, x0, x1 = max(ys.min() - 4, 0), min(ys.max() + 5, bh), xs.min() - 4, xs.max() + 5; c = pr[0]; MK.append((m[y0:y1, x0:x1], y0, y1, x0, x1, np.mean([p[0] for p in pr]), np.mean([p[1] for p in pr]), c[2]))
t0, t1, t2, dt = C['steps']; WH = [t0, t1]; s_ = t2; g_ = dt
for i in range(2, len(PR)): WH.append(s_); s_ += g_; g_ *= .93
hx, hy = 556., 745.; sky = np.clip((L_(LIN)[..., 0] * 0 + (LIN[..., 0] - LIN[..., 2] * 1.6) * 22), 0, 1) * (YI < 700); sky = cv2.GaussianBlur(cv2.morphologyEx(sky.astype(f32), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)), (0, 0), 1.0)[..., None]
HG = np.exp(-(np.hypot((XI - hx) / 1.5, YI - hy) / 210) ** 1.3)[..., None]; path = np.clip((YI - 760) / 40, 0, 1)[..., None]; GOLD = f32([.10, .62, 1.55]); q = np.random.default_rng(4); SP = [(q.integers(0, len(PR)), q.uniform(-1, 1), q.uniform(0, 1), q.uniform(.5, 1.2), q.uniform(0, 6.28)) for _ in range(120)]
def frame(t):
    gw = sm((t - C['glow'][0]) / (C['glow'][1] - C['glow'][0])); im = LIN * f32([.98, .96, .96]) * (1 + .03 * np.sin(t)); acc = np.zeros((bh // 4 + 1, BW // 4 + 1), f32); G = np.zeros((bh, BW), f32)
    for (m, y0, y1, x0, x1, cx, cy, a), s in zip(MK, WH):
        k = sm((t - s) / .45)
        if k > 0: fl = k * (1 + 1.1 * np.exp(-(t - s) * 2.6)) * (.92 + .08 * np.sin(t * 2.4 + cy)); G[y0:y1, x0:x1] = np.maximum(G[y0:y1, x0:x1], m * fl); cv2.ellipse(acc, (int(cx * R / 4), int(cy * R / 4)), (max(1, int(a * R / 5)), max(1, int(a * R / 6))), 0, 0, 360, float(fl), -1)
    tex = np.clip((rel - .35) * 1.15, .10, 2.4)[..., None]; g = G[..., None]; spec = np.clip(rel - 1.12, 0, 1.4)[..., None]; im = im * (1 - .72 * np.minimum(g, 1)) + g * (GOLD * tex * .40 + f32([.5, 1.2, 1.8]) * spec * .55)
    b = cv2.resize(cv2.GaussianBlur(acc, (0, 0), 9) * 1.0 + cv2.GaussianBlur(acc, (0, 0), 30) * 1.7, (BW, bh))[..., None]; im = im + b * (LIN * 9 + .004) * f32([.22, .78, 1.5]) * path
    im = im + gw * (HG * f32([.03, .15, .40]) * (.45 + .55 * sky) * 1.0 + (LIN * 3.2) * HG * f32([.3, .9, 1.6]) * 1.3 + sky * np.exp(-((700 - YI) / 260) ** 2)[..., None] * f32([.012, .05, .12]) + LIN * f32([.0, .22, .45]) * .55)
    lay = np.zeros((bh, BW), np.uint8)
    for i, ox, p, v, ph in SP:
        s = WH[i]
        if t > s + p: u = ((t - s - p) * .28 * v) % 1; a, cx, cy = MK[i][7], MK[i][5], MK[i][6]; cv2.circle(lay, (int((cx + ox * a * 1.1 + 6 * np.sin(u * 6 + ph)) * R * 8), int((cy - u * a * 3.2) * R * 8)), int(max(.6, a / 34) * R * 8), int(230 * np.sin(np.pi * u) ** .8), -1, cv2.LINE_AA, 3)
    im = im + (cv2.GaussianBlur(lay.astype(f32) / 255, (0, 0), 1.2) * 1.5)[..., None] * f32([.35, .95, 1.6]); return finish(im, t, T, C, None, gain=1.75, push=(.05, .055), cy=.526, near0=.42, drift=8, shade=.6, dy=-20)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
