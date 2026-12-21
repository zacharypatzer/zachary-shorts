#!/usr/bin/env python3
"""People Rebuild Short, realistic look: a bare plaster wall with the pale mark where a picture hung; days of window light cross it, then it gets painted. scene_wall.py CFG.json"""
import sys, json
from scene_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); rng = np.random.default_rng(17); G = lambda s, a=1.: cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(f32), (0, 0), s) * s * 3.5 * a * .5
ho = G(1.6, .5) + G(5, .9) + G(16, 1.5) + G(60, 2.4); hn = G(2.6, .8) + G(6, .7) + G(16, .5) + G(60, 1.2); grad = lambda h: (cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) / 8); OX, OY = grad(ho); NX_, NY_ = grad(hn)
tone = G(120, .020) + G(30, .012) + G(3, .016); GX0, GY0, GX1, GY1 = 335, 860, 745, 1390
def box(x0, y0, x1, y1, s): return np.clip((XG - x0) / s, 0, 1) * np.clip((x1 - XG) / s, 0, 1) * np.clip((YG - y0) / s, 0, 1) * np.clip((y1 - YG) / s, 0, 1)
gh = box(GX0, GY0, GX1, GY1, 7); edge = cv2.GaussianBlur(box(GX0 - 8, GY0 - 8, GX1 + 8, GY1 + 8, 10) - box(GX0 + 4, GY0 + 4, GX1 - 4, GY1 - 4, 10), (0, 0), 4)
old = f32([148, 164, 172])[None, None] * (1 + tone * 1.0 + gh * .17 - edge * .13)[..., None]; old = old * (1 - gh[..., None] * f32([-.02, .0, .02])); cr = np.zeros((H, W), f32); p = np.array([1080., 1010.])
for _ in range(70): q = p + [-rng.uniform(4, 11), rng.normal(3, 6)]; cv2.line(cr, tuple(np.int32(p * 8)), tuple(np.int32(q * 8)), 1, 1, cv2.LINE_AA, 3); p = q
cr = cv2.GaussianBlur(cr, (0, 0), .8); old *= (1 - .42 * cr)[..., None]; new = f32([142, 138, 58])[None, None] * (1 + G(90, .012) + G(3, .012))[..., None]
ST = 5; BW = 238; P0, P1 = C['paint']; eg = [G(9, .56)[:, 5] + G(2, .5)[:, 9] for _ in range(ST + 1)]; nap = G(1.3, 1.) + G(4, .6)
RW, RH = 246, 104; ry = np.linspace(-1, 1, RH, dtype=f32)[:, None]; ROLL = np.repeat((.30 + .85 * np.sqrt(np.clip(1 - ry ** 2, 0, 1)) * np.clip(.95 - .5 * ry, .3, 1.2)), RW, 1) * (1 + cv2.GaussianBlur(rng.normal(0, 1, (RH, RW)).astype(f32), (0, 0), 1.1) * .34 + cv2.GaussianBlur(rng.normal(0, 1, (RH, RW)).astype(f32), (0, 0), 4) * .5)
RC = ROLL[..., None] * f32([134, 130, 55]); RA = np.zeros((RH, RW), f32); cv2.rectangle(RA, (4, 4), (RW - 5, RH - 5), 1, -1); RA = np.clip(cv2.GaussianBlur(RA, (0, 0), 3.2) * 1.5 - .2 + cv2.GaussianBlur(rng.normal(0, 1, (RH, RW)).astype(f32), (0, 0), 1.4) * .5 * (np.abs(cv2.GaussianBlur(RA, (0, 0), 3.2) - .5) < .4), 0, 1)
def wire(im, x, y, li):                # the steel arm and wooden grip, out of focus because it is closer to us
    m = np.zeros((H, W, 3), f32); a = np.zeros((H, W), f32); pts = [(x + 118, y), (x + 158, y), (x + 158, y + 150), (x + 6, y + 214), (x + 6, y + 330)]
    for i in range(4): cv2.line(m, tuple(np.int32(np.array(pts[i]) * 8)), tuple(np.int32(np.array(pts[i + 1]) * 8)), (150, 152, 154), 15, cv2.LINE_AA, 3); cv2.line(a, tuple(np.int32(np.array(pts[i]) * 8)), tuple(np.int32(np.array(pts[i + 1]) * 8)), 1, 15, cv2.LINE_AA, 3)
    for k in range(-19, 20): c = np.sqrt(max(0, 1 - (k / 20) ** 2)) * (1 - k / 60); cv2.line(m, (int(x + 6 + k), int(y + 330)), (int(x + 6 + k), int(y + 700)), (30 * c + 10, 31 * c + 11, 33 * c + 12), 2)
    cv2.rectangle(a, (int(x - 13), int(y + 326)), (int(x + 25), int(y + 700)), 1, -1); y0, y1 = max(0, int(y - 40)), min(H, int(y + 760))
    if y1 - y0 < 8: return im
    a2, m2 = cv2.GaussianBlur(a[y0:y1], (0, 0), 2.6), cv2.GaussianBlur(m[y0:y1], (0, 0), 2.6); s = cv2.GaussianBlur(np.roll(np.roll(a, 46, 1), 40, 0)[y0:y1], (0, 0), 17)[..., None]; im[y0:y1] *= 1 - .42 * s; im[y0:y1] = im[y0:y1] * (1 - a2[..., None]) + m2 * li; return im
def sunlight(t):
    c0, c1 = C['days']; n = C['ndays']; ph = np.clip((t - c0) / (c1 - c0), 0, 1) * n + .22; k = ph % 1 if t < c1 else .22 + .13 * (1 - np.exp(-(t - c1) * n / (c1 - c0) / .13)); day = np.clip(np.sin(np.pi * np.clip(k / .78, 0, 1)), 0, 1) ** .7
    low = 1 - day; col = f32([.62 + .33 * day, .86 + .12 * day, 1.12]); x = -520 + 1500 * k / .78; y = 700 + 260 * np.sin(np.pi * min(1, k / .78)); return k, day, col, x, y
def frame(t):
    k, day, col, wx, wy = sunlight(t); an = -.9 + 1.8 * k; lx, ly = np.cos(an + 1.2), .55
    u = np.zeros((H, W), f32); wet = np.zeros((H, W), f32); v0 = (t - P0) / (P1 - P0) * ST; ro = None
    for i in range(ST):
        v = v0 - i
        if v <= 0: break
        vv = min(1, v); y = -140 + (H + 280) * (vv if i % 2 else 1 - vv); x0 = i * (BW - 27) - 12; m = np.clip((XG - x0 - eg[i][:, None]) / 4 + nap * .5, 0, 1) * np.clip((x0 + BW - XG + eg[i + 1][:, None]) / 4 + nap * .5, 0, 1); m *= np.clip((YG - y) / 12 + nap, 0, 1) if i % 2 == 0 else np.clip((y - YG) / 12 + nap, 0, 1); u = np.maximum(u, m); age = (v - vv) * (P1 - P0) / ST; wet = np.maximum(wet * (m < .5), m * np.exp(-age / 1.6))
        if v < 1: ro = (x0 + BW / 2, y)
    uu = u[..., None]; sx, sy = OX * (1 - u) + NX_ * u, OY * (1 - u) + NY_ * u; bump = (sx * lx + sy * ly)[..., None]; alb = old * (1 - uu) + new * uu
    a = XG + (YG - wy) * .34; b = YG + (XG - wx) * .16; pw, phh = 520, 900; X, Y = (a - wx) / pw, (b - wy + 80) / phh; so = .022; pane = np.clip(X / so, 0, 1) * np.clip((1 - X) / so, 0, 1) * np.clip(Y / so * .6, 0, 1) * np.clip((1 - Y) / so * .6, 0, 1) * np.clip((np.abs(X - .5) - .022) / so + .1, 0, 1) * np.clip(np.minimum(np.abs(Y - .333), np.abs(Y - .667)) / so * .6 - .35, 0, 1)
    pane = cv2.resize(cv2.GaussianBlur(cv2.resize(pane.astype(f32), (W // 2, H // 2)), (0, 0), 3.5), (W, H))[..., None]; amb = f32([.40, .30, .24]) * (1 - day) + f32([.60, .575, .55]) * day; bounce = np.exp(-((XG - wx - 260) / 700) ** 2 - ((YG - wy - 350) / 800) ** 2)[..., None]
    L = amb * (1 + bump * .7) + (pane * .78 * col + bounce * .13 * col) * day * (1 + bump * 2.1); im = alb * np.clip(L, .02, 1.6); im += (wet[..., None] * np.clip(bump * 3.2 - .10, 0, 1) * (.25 + pane) * 120 + wet[..., None] * pane * 9) * day
    if u[840, 540] < .5:               # the nail that is still in the wall
        L_ = 26 + 46 * abs(k - .39); dx, dy = np.cos(an + 1.2) * -L_, 30; cv2.line(im, (540 * 8, 838 * 8), (int((540 + dx) * 8), int((838 + dy) * 8)), tuple(float(q) for q in im[900, 560] * .52), 5, cv2.LINE_AA, 3); cv2.circle(im, (540 * 8, 836 * 8), 7 * 8, tuple(float(q) for q in f32([92, 98, 104]) * (amb + .4 * day)), -1, cv2.LINE_AA, 3); cv2.circle(im, (538 * 8, 834 * 8), 2 * 8, tuple(float(q) for q in f32([200, 206, 210]) * (amb + .3 * day)), -1, cv2.LINE_AA, 3)
    if ro is not None:
        x, y = ro; s = np.zeros((H // 4, W // 4), f32); cv2.rectangle(s, (int((x - 100) / 4), int((y - 22) / 4)), (int((x + 150) / 4), int((y + 78) / 4)), 1, -1); im *= 1 - .5 * cv2.resize(cv2.GaussianBlur(s, (0, 0), 6), (W, H))[..., None]
        off = int((t * 900) % RH); sprite(im, np.roll(RC, off // 3, 1) * (.75 + .35 * day), RA, x, y, 0, 1, .3); im = wire(im, x, y, .95)
    im = zoom(im, 1.02 + .05 * t / T, 540, 1130) * (1 - SHADE * .95) * (1 - .22 * np.clip(np.hypot((XG - 540) / 900, (YG - 1000) / 1250) - .55, 0, 1))[..., None]
    return words(im + rng.normal(0, 1.0, (H, W, 1)).astype(f32), t, C)
sys.exit(run(frame, C, sys.argv))
