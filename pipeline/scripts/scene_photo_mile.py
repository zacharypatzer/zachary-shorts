#!/usr/bin/env python3
"""A Mile An Hour, photo version: his buggie on the sidewalk; wind moves the trees; real leaves (cut from the photo) tumble past it. scene_photo_mile.py CFG.json"""
import sys, json
import photo_kit as pk
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); R = BW / 1152; P = cv2.imread(A + '/assets/plates/rollator_leaves.png'); BH = int(round(P.shape[0] * R)); P = cv2.resize(P, (BW, BH), interpolation=cv2.INTER_CUBIC).astype(f32); LIN = (np.clip(P, 0, 255) / 255) ** 2.2
X, Y = np.meshgrid(np.arange(BW, dtype=f32), np.arange(BH, dtype=f32)); XI, YI = X / R, Y / R; HZ, FC, CH = 985, 1350, 85.
LEAF = []
for k in range(3): q = cv2.imread(A + f'/assets/plates/leaf_{k}.png', -1).astype(f32); a = q[..., 3] / 255; h, w = a.shape; s = max(h, w); pad = lambda z: np.pad(z, [((s - h) // 2, s - h - (s - h) // 2), ((s - w) // 2, s - w - (s - w) // 2)] + [(0, 0)] * (z.ndim - 2)); c = (pad(q[..., :3]) / 255) ** 2.2; LEAF.append((cv2.resize(c, (150, 150), interpolation=cv2.INTER_AREA), cv2.resize(pad(a), (150, 150), interpolation=cv2.INTER_AREA)))
# the buggie, so leaves can pass behind it
L = L_(LIN)[..., 0]; bug = (cv2.GaussianBlur(L, (0, 0), 1.0) < .024).astype(np.uint8); box = np.zeros_like(bug); cv2.fillPoly(box, [np.int32(np.array([(170, 1540), (205, 1300), (215, 1090), (300, 995), (665, 995), (670, 1090), (600, 1180), (665, 1480), (665, 1590), (580, 1590), (460, 1470), (375, 1560), (375, 1680), (290, 1680), (290, 1560), (215, 1560)]) * R)], 1); bug = cv2.morphologyEx(bug * box, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); BUG = cv2.GaussianBlur(bug.astype(f32), (0, 0), .9)
# trees that can sway, and shade that can shift
tree = np.clip((900 - YI) / 160, 0, 1) * np.clip((860 - XI) / 60, 0, 1) * np.clip(np.hypot((XI - 185) / 1.0, (YI - 1000) / 3.2) / 90 - .6, 0, 1); tree = np.maximum(tree, np.clip((960 - YI) / 60, 0, 1) * np.clip((YI - 700) / 60, 0, 1) * np.clip((XI - 520) / 60, 0, 1) * .25); tree = cv2.GaussianBlur(tree, (0, 0), 14)
ns = [cv2.GaussianBlur(rng.normal(0, 1, (BH, BW)).astype(f32), (0, 0), s) * s * 3.5 for s in (34, 34, 13, 13)]; wet = lambda t: .45 + .25 * np.sin(t * .9) + C['gust'] * sm((t - C['wind'] + .8) / 1.6)
gnd = np.clip((YI - 1010) / 70, 0, 1); dn = [cv2.GaussianBlur(rng.normal(0, 1, (BH, BW * 2)).astype(f32), (0, 0), sigmaX=46, sigmaY=20) * 100 for _ in range(2)]
proj = lambda p: np.stack([(576 + FC * p[..., 0] / p[..., 2]) * R, (HZ + FC * (CH - p[..., 1]) / p[..., 2]) * R], -1)
class Lf:
    def __init__(s, t0, z, sp, sz, hop, sd):
        q = np.random.default_rng(sd); s.t0, s.z, s.sp, s.sz, s.hop, s.k = t0, z, sp, sz, hop, q.integers(3); s.ax = q.normal(0, 1, 3); s.ax[1] *= .4; s.ax /= np.linalg.norm(s.ax); s.w = q.uniform(5, 9) * q.choice([-1, 1]); s.ph = q.uniform(0, 6.28, 4); s.dz = q.uniform(-16, 10); s.br = q.uniform(.85, 1.35); s.x0 = -(576 / FC) * z * 1.18 - 14
    def at(s, t):
        u = t - s.t0; x = s.x0 + s.sp * (u + .16 * np.sin(u * 2.6 + s.ph[0])); y = s.sz * .30 + s.hop * abs(np.sin(u * 2.1 + s.ph[1])) ** 1.4 * (.5 + .5 * np.sin(u * .9 + s.ph[2])); z = s.z + s.dz * np.sin(u * .8 + s.ph[3]); a = s.w * u + s.ph[0]; c, d = np.cos(a), np.sin(a); ax = s.ax; Kx = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); M = np.eye(3) + d * Kx + (1 - c) * Kx @ Kx
        q = np.array([[-1, -1, 0], [1, -1, 0], [1, 1, 0], [-1, 1, 0]]) * s.sz / 2; return np.array([x, y, z]), q @ M.T, (M @ [0, 0, 1])
LS = [Lf(*l) for l in C['leaves']]; q = np.random.default_rng(5); t0, n = C['swarm']
for i in range(n): z = 1 / q.uniform(1 / 560, 1 / 92); LS.append(Lf(t0 + 3.6 * q.random() ** .85, z, q.uniform(85, 150) * (.7 + z / 400), q.uniform(9, 14.5), q.choice([10, 26, 60, 110]), 100 + i))
def draw(im, l, t, front):
    if t < l.t0: return
    p, qd, nr = l.at(t)
    if (p[2] < C['bug_z']) != front: return
    c = proj(p + qd).astype(f32); m = c.mean(0); r = np.ptp(c, 0).max() / 2 + 6
    if not (-r < m[0] < BW + r) or r > 900: return
    gx = proj(np.array([p[0] + p[1] * 1.25, 0, p[2] - p[1] * .55])); sr = max(2., l.sz * .42 * FC / p[2] * R); sx, sy = int(gx[0]), int(gx[1]); w = int(sr * 2.2 + 8); x0, y0, x1, y1 = max(sx - w, 0), max(sy - w, 0), min(sx + w, BW), min(sy + w, BH)
    if x1 > x0 and y1 > y0: g = np.exp(-(((X[y0:y1, x0:x1] - sx) / sr) ** 2 + ((Y[y0:y1, x0:x1] - sy) / (sr * .42)) ** 2) ** (1.0 if p[1] > 14 else 1.8)); k = .62 / (1 + p[1] / 22); im[y0:y1, x0:x1] *= 1 - k * (g * (1 - BUG[y0:y1, x0:x1] * (not front)))[..., None]
    x0, y0 = np.maximum(np.floor(c.min(0)).astype(int) - 8, 0); x1 = min(int(c[:, 0].max()) + 9, BW); y1 = min(int(c[:, 1].max()) + 9, BH)
    if x1 <= x0 or y1 <= y0: return
    if cv2.contourArea(c) < 6: return
    M = cv2.getPerspectiveTransform(f32([[0, 0], [150, 0], [150, 150], [0, 150]]), c - f32([x0, y0])); co, al = LEAF[l.k]; a = cv2.warpPerspective(al, M, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA); s = cv2.warpPerspective(co, M, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA)
    vx = l.sp * FC / p[2] * R / 30 * .24; bl = int(min(max(vx, 1), 31)) | 1; f = abs(p[2] - 190) / 190 * (2.2 if front else 1.1)
    if bl > 1: a = cv2.blur(a, (bl, 1)); s = cv2.blur(s * 1., (bl, 1))
    if f > .5: a = cv2.GaussianBlur(a, (0, 0), f); s = cv2.GaussianBlur(s, (0, 0), f)
    li = l.br * (.55 + .95 * abs(nr[0] * -.55 + nr[1] * .5 + nr[2] * .45)); s = s * f32([.95, 1.0, 1.06]) * li + (s * f32([.25, .6, 1.0]) * .7 * max(0, -nr[2]))
    if not front: a = a * (1 - BUG[y0:y1, x0:x1])
    im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - a[..., None]) + np.minimum(s, 1.3) * (a > 0)[..., None] * np.where(a > 0, 1, 0)[..., None] * a[..., None]
def frame(t):
    w = wet(t); dx = tree * w * (3.2 * np.sin(t * 1.5 + ns[0] * .7) + 1.1 * np.sin(t * 4.3 + ns[2] * 2.2)); dy = tree * w * (1.6 * np.sin(t * 1.9 + ns[1] * .7) + .9 * np.sin(t * 5.2 + ns[3] * 2.2)); im = cv2.remap(LIN, (X + dx).astype(f32), (Y + dy).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    o = int(60 + 26 * np.sin(t * .8) + 12 * np.sin(t * 2.3) * w); sh = np.clip(dn[0][:, o:o + BW] * .5 + dn[1][:, 140 - o // 2:140 - o // 2 + BW] * .5, -1.4, 1.4); im *= (1 + .20 * gnd * sh * (1 - BUG))[..., None] * f32([.97, 1.0, 1.02])
    for l in sorted(LS, key=lambda l: -l.z): draw(im, l, t, False)
    for l in sorted(LS, key=lambda l: -l.z): draw(im, l, t, True)
    return finish(im, t, T, C, ('MY SPEED: 1 MPH', '#ffffff') if t < C['swap'] else ('LEAVES: 9 MPH', '#ffb23e'), gain=1.22, push=(.050, .055), cy=.531, near0=.47, drift=8, shade=.8)
sys.exit(run(frame, C, sys.argv))
