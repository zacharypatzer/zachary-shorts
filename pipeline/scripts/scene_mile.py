#!/usr/bin/env python3
"""A Mile An Hour Short: he walks slowly toward us, a roadside radar sign reads 1, and leaves pass him. scene_mile.py CFG.json [--stills ...]"""
import sys, json, numpy as np, cv2
from scene_cover import split, him, A
from story_text import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); rng = np.random.default_rng(11)
bg, _ = split(A + '/out/A_Mile_An_Hour_Facebook_Vertical.jpg'); face, matte = him()
# sky above the scene: carry the night up from the first clean rows, with stars, and melt the join
base = cv2.GaussianBlur(bg[930:990].mean(0)[None], (0, 0), 60)[0]; base = base * .5 + base.mean(0) * .5
yy = np.arange(H, dtype=np.float32)[:, None, None]; sky = base[None] * np.clip(.16 + .84 * (yy / 1000) ** 1.6, 0, 1); sky[..., 0] += 9
for _ in range(330):
    x, y = rng.random() * W, rng.random() * 1010; r = .6 + rng.random() ** 4 * 2; cv2.circle(sky, (int(x * 8), int(y * 8)), int(r * 8), tuple(float(v) for v in np.array([255, 235, 215]) * (.25 + .6 * rng.random())), -1, cv2.LINE_AA, 3)
k = np.clip((yy - 885) / 150, 0, 1); k = k * k * (3 - 2 * k); bg = (sky * (1 - k) + bg * k).astype(np.float32); pad = np.vstack([sky[:200][::-1], bg])

def leaf_sprite(hue, n=300):           # golden cottonwood leaf: heart-ish, veined, serrated, stem
    g = np.linspace(-1, 1, n, dtype=np.float32); X, Y = np.meshgrid(g, g); th = np.arctan2(X, -(Y - .18)); r = np.hypot(X, Y - .18)
    a = np.abs(th) / np.pi; R = .60 * (1 - .10 * a) * (1 + .42 * np.exp(-(a / .10) ** 1.2)) * (1 - .20 * np.exp(-((1 - a) / .06) ** 2)); R = R * (1 + .016 * np.sin(th * 46))
    al = np.clip((R - r) / .012, 0, 1); vein = np.exp(-(X / .011) ** 2) * (Y < .62)
    for s_ in (-1, 1):
        for j in range(6): y0 = .52 - j * .17; d = np.abs((Y - y0) + (s_ * X) * .85) ; vein = np.maximum(vein, np.exp(-(d / .010) ** 2) * (s_ * X > 0) * .7)
    ns = cv2.GaussianBlur(rng.random((n, n)).astype(np.float32), (0, 0), 9); ns = (ns - ns.min()) / (ns.max() - ns.min())
    c = np.array(hue, np.float32)[None, None] * (.72 + .42 * ns[..., None]) * (1 - .30 * np.clip(r / np.maximum(R, 1e-3), 0, 1)[..., None] ** 5); c = c * (1 - .22 * vein[..., None]) + np.array([90, 190, 235], np.float32) * .22 * vein[..., None]
    st = np.exp(-((X - .05 * (Y - .7) * 4) / .017) ** 4) * (Y > .60) * (Y < .97); al2 = np.maximum(al, st)
    return np.dstack([c * al[..., None] + np.array([40, 85, 130], np.float32) * (1 - al[..., None]), al2])
SP = [leaf_sprite(h) for h in ((28, 150, 242), (22, 118, 232), (40, 178, 240), (24, 86, 205))]
def draw_leaf(im, spr, x, y, size, rz, fx, fy, light, blur):
    if size < 5: return
    c, s = np.cos(rz), np.sin(rz); sx, sy = size / 300 * fx, size / 300 * fy
    M = np.float32([[c * sx, -s * sy, x - 150 * (c * sx - s * sy)], [s * sx, c * sy, y - 150 * (s * sx + c * sy)]])
    h = int(size * .75) + 6; x0, x1, y0, y1 = max(0, int(x) - h), min(W, int(x) + h), max(0, int(y) - h), min(H, int(y) + h)
    if x1 - x0 < 3 or y1 - y0 < 3: return
    M[0, 2] -= x0; M[1, 2] -= y0; o = cv2.warpAffine(spr, M, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA if size < 200 else cv2.INTER_LINEAR)
    if blur > .6: o = cv2.GaussianBlur(o, (0, 0), blur)
    a = o[..., 3:]; p = im[y0:y1, x0:x1]; p[:] = p * (1 - a) + (o[..., :3] * light) * (a if blur <= .6 else np.minimum(a, 1))
LV = []                                # each: start time, life, lane x/y, sprite, spins
def add(t0, life, X, Y, sz): LV.append((t0, life, X, Y, sz, int(rng.integers(4)), rng.random() * 6, rng.uniform(1.5, 4) * rng.choice([-1, 1]), rng.uniform(2, 5), rng.random() * 6, rng.uniform(1.5, 4)))
for q in C['leaves']: add(*q)
for i in range(C['swarm'][1]):
    sd = rng.choice([-1, 1], p=[.42, .58]); add(C['swarm'][0] + rng.random() * (T - C['swarm'][0] - .1) * .85, rng.uniform(1.5, 2.6), sd * rng.uniform(260, 640), rng.uniform(-430, 330), rng.uniform(150, 250))
def leaves(im, t, front, vp):
    L = []
    for t0, life, X, Y, sz, sp, rz, vz, vf, ph, vg in LV:
        u = (t - t0) / life
        if not 0 <= u <= 1: continue
        z = 4.6 * (1 - u) ** 1.5 + .55
        if (z < 1.0 and abs(X) > 430) != front: continue      # only the wide ones come in front, so his eyes stay clear
        x = vp[0] + (X + 40 * np.sin(t * 2.2 + ph)) / z; y = vp[1] + (Y + 34 * np.sin(t * 2.9 + ph) - 60 * u) / z; L.append((z, x, y, sz / z, sp, rz + vz * (t - t0), t, vf, ph, vg, u))
    for z, x, y, size, sp, r_, t_, vf, ph, vg, u in sorted(L, reverse=True):
        fx = np.cos(t_ * vf + ph); fx = np.sign(fx + 1e-6) * max(.16, abs(fx)); lt = .62 + .5 * abs(np.cos(t_ * vg + ph)); draw_leaf(im, SP[sp], x, y, size, r_, fx, 1, lt * min(1, u * 8), 0 if z > .95 else 2 + (1 - z) * 9)
DIG = {'0': '01110 10001 10011 10101 11001 10001 01110', '1': '00100 01100 00100 00100 00100 00100 01110', '2': '01110 10001 00001 00110 01000 10000 11111', '3': '11110 00001 00001 01110 00001 00001 11110', '4': '00010 00110 01010 10010 11111 00010 00010', '5': '11111 10000 11110 00001 00001 10001 01110', '6': '01110 10000 10000 11110 10001 10001 01110', '7': '11111 00001 00010 00100 01000 01000 01000', '8': '01110 10001 10001 01110 10001 10001 01110', '9': '01110 10001 10001 01111 00001 00001 01110'}
def sign(num):
    p = Image.new('RGB', (440, 520), (232, 236, 236)); d = ImageDraw.Draw(p); d.rounded_rectangle([8, 8, 431, 511], 26, outline=(20, 20, 22), width=9)
    d.text((220, 62), 'YOUR', font=font(76), fill=(18, 18, 20), anchor='mm'); d.text((220, 134), 'SPEED', font=font(84), fill=(18, 18, 20), anchor='mm'); d.rounded_rectangle([40, 190, 399, 476], 14, fill=(10, 10, 12))
    s = str(num); x0 = 220 - (len(s) * 5 + (len(s) - 1)) * 27 / 2 + 13; gl = Image.new('L', p.size, 0); e = ImageDraw.Draw(gl)
    for r in range(7):
        for c in range(13): d.ellipse([220 + (c - 6) * 27 - 8, 230 + r * 34 - 8, 220 + (c - 6) * 27 + 8, 230 + r * 34 + 8], fill=(30, 26, 22))
    for i, ch in enumerate(s):
        for r, row in enumerate(DIG[ch].split()):
            for c, b in enumerate(row):
                if b == '1': x, y = x0 + (i * 6 + c) * 27, 230 + r * 34; d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(255, 190, 60)); e.ellipse([x - 14, y - 14, x + 14, y + 14], fill=255)
    a = np.asarray(p)[..., ::-1].astype(np.float32); g = cv2.GaussianBlur(np.asarray(gl).astype(np.float32) / 255, (0, 0), 16)[..., None]
    lit = np.maximum(a * np.array([.60, .52, .48], np.float32), (a.max(2, keepdims=True) > 200) * (a[..., :1] < 120) * a); return lit + g * np.array([25, 110, 200], np.float32) * .9
SG = {}; _r = Image.new('L', (440, 520), 0); ImageDraw.Draw(_r).rounded_rectangle([4, 4, 435, 515], 30, fill=255); RM = np.asarray(_r).astype(np.float32) / 255
def draw_sign(im, t, x, y, s):
    n_ = [q for q in C['speed'] if q[0] <= t][-1][1]; g = SG.setdefault(n_, sign(n_)); w, h = 440 * s, 520 * s
    im[int(y + h):, int(x + w / 2 - 9):int(x + w / 2 + 9)] = np.linspace(.6, 1, 18)[None, :, None] * np.array([62, 58, 56])
    src = np.float32([[0, 0], [440, 0], [440, 520], [0, 520]]); dst = np.float32([[x, y + 5], [x + w, y - 5], [x + w, y + h + 7], [x, y + h - 5]]); M = cv2.getPerspectiveTransform(src, dst)
    o = cv2.warpPerspective(g, M, (W, H), flags=cv2.INTER_AREA); m = cv2.warpPerspective(RM, M, (W, H))[..., None]; im[:] = im * (1 - m) + o * m
shade = (np.clip(1 - np.arange(H) / 820, 0, 1) * .25 + np.clip((np.arange(H) - 1480) / 440, 0, 1) * .55)[:, None, None].astype(np.float32)
def frame(t):
    st = t / 1.15 * np.pi; bob = 9 * abs(np.sin(st)); sway = 9 * np.sin(st); z = 1.12 + .10 * t / T
    M = np.float32([[z, 0, 540 - 540 * z - sway * .35 - 26], [0, z, H - 2120 * z + bob * .3]]); im = cv2.warpAffine(pad, M, (W, H), borderMode=cv2.BORDER_REFLECT); vp = (510, 1260)
    draw_sign(im, t, 836 - sway * .35, 742 - 8 * t / T, .50 + .025 * t / T); leaves(im, t, False, vp)
    s = 1.27 + .05 * t / T; cx, ey = 392 - 8 * t / T + sway, 1172 - bob
    P = np.float32([[s, 0, cx - 535 * s], [0, s, ey - 446 * s]]); f = cv2.warpAffine(face, P, (W, H + 0), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); m = cv2.warpAffine(matte, P, (W, H), borderMode=cv2.BORDER_REPLICATE)[..., None].astype(np.float32) / 255
    f = f * np.array([1.06, .98, .98], np.float32); im = im * (1 - m) + f * m; leaves(im, t, True, vp)
    return words(im * (1 - shade), t, C)
sys.exit(run(frame, C, sys.argv))
