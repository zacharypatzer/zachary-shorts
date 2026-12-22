#!/usr/bin/env python3
"""No Complaints: a fish tank seen from bed. The fish in the photo really swim, then come over to look. scene_photo_fish.py CFG.json"""
import sys, json
from photo_kit import *
from scipy.ndimage import gaussian_filter
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('fish_tank.png'); bh = LIN.shape[0]; u8 = (LIN ** (1 / 2.2) * 255).astype(np.uint8)
F = [((340, 1160, 412, 1202), 1), ((426, 1196, 484, 1222), 1), ((404, 1237, 463, 1263), 1), ((558, 1202, 616, 1228), 1), ((685, 1214, 732, 1243), -1), ((746, 1218, 812, 1246), 1), ((642, 1262, 687, 1284), 1), ((694, 1302, 742, 1324), -1), ((524, 1230, 572, 1250), 1), ((618, 1184, 664, 1206), 1)]
hole = np.zeros((bh, BW), np.uint8); SPR = []
for (x0, y0, x1, y1), f in F:              # cut every fish out of the photo
    a, b, c, d = [int(v * R) for v in (x0 - 5, y0 - 5, x1 + 5, y1 + 5)]; crop = u8[b:d, a:c]; g = np.full(crop.shape[:2], cv2.GC_PR_BGD, np.uint8); h, w = g.shape; cv2.ellipse(g, (w // 2, h // 2), (int(w * .44), int(h * .36)), 0, 0, 360, cv2.GC_PR_FGD, -1); cv2.ellipse(g, (w // 2 + int(f * w * .06), h // 2), (int(w * .30), int(h * .17)), 0, 0, 360, cv2.GC_FGD, -1); g[:2] = g[-2:] = 0; g[:, :2] = g[:, -2:] = 0
    big = cv2.resize(crop, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC); g3 = cv2.resize(g, None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST); cv2.grabCut(big, g3, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK); m = ((g3 == 1) | (g3 == 3)).astype(np.uint8); n, l, s, _ = cv2.connectedComponentsWithStats(m); m = (l == 1 + s[1:, 4].argmax()).astype(np.uint8) * 255; m = cv2.GaussianBlur(m, (0, 0), 2.2); hole[b:d, a:c] = np.maximum(hole[b:d, a:c], cv2.dilate(cv2.resize(m, (w, h)), np.ones((7, 7), np.uint8)))
    im = (big.astype(f32) / 255) ** 2.2; m = m.astype(f32) / 255
    if f < 0: im, m = im[:, ::-1], m[:, ::-1]
    SPR.append((im * 1.12, m))
CL = (cv2.inpaint(u8, (hole > 25).astype(np.uint8) * 255, 6, cv2.INPAINT_TELEA).astype(f32) / 255) ** 2.2
TANK = shape916([(326, 1118), (936, 1096), (938, 1402), (326, 1480)], R, bh, 2); WATER = shape916([(200, 1108), (944, 1090), (944, 1420), (326, 1500), (204, 1440)], R, bh, 4)[..., 0]; SURF = shape916([(268, 1058), (940, 1062), (930, 1104), (330, 1124), (216, 1100)], R, bh, 3)[..., 0]
plant = np.clip((1330 - YI) / 220, 0, 1) * WATER * np.clip((CL[..., 1] - CL[..., 0]) * 9 + .15, 0, 1); plant = cv2.GaussianBlur(plant.astype(f32), (0, 0), 7); BED = shape916([(470, 2048), (500, 1960), (660, 1700), (850, 1580), (1152, 1525), (1152, 2048)], R, bh, 10)[..., 0]
WALLG = np.exp(-(((XI - 500) / 420) ** 2 + ((YI - 930) / 210) ** 2)) * np.clip((1025 - YI) / 20, 0, 1); ns = [gaussian_filter(rng.normal(0, 1, (bh // 4, BW // 4)), s, mode='wrap').astype(f32) * s * 3.5 for s in (9, 9, 5)]
q = np.random.default_rng(8); BUB = [(q.uniform(752, 792), q.uniform(0, 1), q.uniform(.9, 2.6), q.uniform(.28, .5)) for _ in range(60)] + [(q.uniform(880, 905), q.uniform(0, 1), q.uniform(.8, 2.), q.uniform(.28, .5)) for _ in range(18)]
class Fish:
    def __init__(s, i): (x0, y0, x1, y1), f = F[i]; r = np.random.default_rng(40 + i); s.i, s.x, s.y, s.f = i, (x0 + x1) / 2, (y0 + y1) / 2, f; s.w = r.uniform(.42, .75); s.p = r.uniform(0, 6.28); s.a = r.uniform(52, 105) if i < 10 else 26; s.bob = r.uniform(5, 13); s.tx, s.ty = [(560, 1190), (640, 1165), (600, 1235), (690, 1205), (735, 1175), (775, 1225), (665, 1265), (725, 1290), (560, 1290), (810, 1180), (690, 1452)][i]; s.g = r.uniform(0, .9); s.sz = r.uniform(1.12, 1.38) if i < 10 else 1.08
    def pos(s, t): k = sm((t - C['gather'][0] - s.g) / 1.9); x = s.x + s.f * s.a * (np.sin(t * s.w + s.p * 0) if 1 else 0); y = s.y + s.bob * np.sin(t * .9 + s.p); return x * (1 - k) + (s.tx + 7 * np.sin(t * 1.1 + s.p)) * k, y * (1 - k) + (s.ty + 4 * np.sin(t * 1.3 + s.p)) * k, k
FS = [Fish(i) for i in range(len(F))]; face = [f[1] * 1.0 for f in F]; last = {'t': -1}
def heading(s, t): v = (s.pos(t + .12, )[0] - s.pos(t - .12)[0]) / .24; return np.tanh(v / 9)
def fish(im, s, t):
    x, y, k = s.pos(t); sp, a = SPR[s.i]; h, w = a.shape; hd = heading(s, t) if k < .98 else 1.0; hd = hd * (1 - k) + k; hd = np.sign(hd) * max(abs(hd), .22); sc = R / 3 * (1 + (s.sz * 1.12 - 1) * k); vx = abs(s.pos(t + .1)[0] - s.pos(t - .1)[0]) * 5; W2, H2 = int(w * sc) + 14, int(h * sc) + 18; yy, xx = np.mgrid[0:H2, 0:W2].astype(f32); u = (xx - W2 / 2) / (sc * hd) + w / 2; tail = np.clip(1 - u / w, 0, 1); wag = np.sin(t * (9 + vx * .06) + s.p - tail * 2.4) * tail ** 1.6 * h * .13; vv = (yy - H2 / 2) / sc + h / 2 + wag
    c = cv2.remap(sp, u.astype(f32), vv.astype(f32), cv2.INTER_AREA if 0 else cv2.INTER_LINEAR); m = cv2.remap(a, u.astype(f32), vv.astype(f32), cv2.INTER_LINEAR); X0, Y0 = int(x * R - W2 / 2), int(y * R - H2 / 2); x0, y0, x1, y1 = max(X0, 0), max(Y0, 0), min(X0 + W2, BW), min(Y0 + H2, bh)
    if x1 > x0 and y1 > y0: A_ = (m[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0])[..., None] * TANK[y0:y1, x0:x1]; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - A_) + c[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] * A_
def up(a, dx, dy): h, w = a.shape; return cv2.resize(cv2.warpAffine(a, f32([[1, 0, dx], [0, 1, dy]]), (w, h), borderMode=cv2.BORDER_WRAP), (BW, bh))
def frame(t):
    n0, n1 = up(ns[0], t * 9, 0), up(ns[1], -t * 7, t * 3); br = np.sin(t * 1.55) * BED; dx = plant * (5.0 * np.sin(t * 1.15 + YI / 70 + n0 * .5)) + SURF * 3 * np.sin(t * 3 + XI / 16 + n0); dy = SURF * 2.2 * np.sin(t * 3.6 + XI / 23 + n1) + br * 2.6 * np.clip((1900 - YI) / 380, 0, 1); im = cv2.remap(CL, (X + dx).astype(f32), (Y + dy).astype(f32), cv2.INTER_LINEAR)
    c = cv2.GaussianBlur(np.exp(-np.abs(n0 + n1 * .9) * 1.9), (0, 0), 5)[..., None]; im = im * (1 + (WALLG[..., None] * (c * 1.5 - .45)) + (SURF[..., None] + WATER[..., None] * .5) * (c * .5 - .15) + BED[..., None] * (c * .28 - .08)) + WALLG[..., None] * c * f32([.014, .014, .004])
    for i in np.argsort([-F[i][0][3] for i in range(len(F))]): fish(im, FS[i], t)
    ov = np.zeros((bh, BW), np.uint8)
    for x, p, r, v in BUB: u = (p + t * v) % 1; yb = 1290 - 185 * u; cv2.circle(ov, (int((x + 4 * np.sin(u * 14 + p * 9)) * R * 16), int(yb * R * 16)), int(r * (.7 + .5 * u) * R * 16), 150, 1 if r > 1.7 else -1, cv2.LINE_AA, 4)
    im = im + (ov.astype(f32) / 255)[..., None] * TANK * f32([.55, .48, .36]) * .8; z = 1.17 + .16 * sm(t / T); im = cv2.warpAffine(im, f32([[z, 0, (590 - 575 * z) * R], [0, z, (1235 - 1210 * z) * R]]), (BW, bh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); return finish(im, t, T, C, None, gain=1.45, push=(.01, .01), cy=.526, near0=.5, drift=0, shade=.45, dy=0)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
