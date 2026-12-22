#!/usr/bin/env python3
"""Only The Strong Survive, photo version: a mended mug. The cracks show, hide behind the smile, then open and light pours out. scene_photo_mug.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('mended_mug.png'); bh = LIN.shape[0]
REAL = [([(428, 1272), (448, 1325), (466, 1368), (480, 1418), (497, 1470), (508, 1520), (518, 1590), (530, 1670)], 0, .75), ([(503, 1286), (487, 1335), (468, 1370)], .1, .35), ([(530, 1670), (470, 1684), (420, 1682), (370, 1672)], .7, 1), ([(530, 1670), (590, 1700), (680, 1712), (755, 1690)], .7, 1)]
NEW = [([(497, 1470), (560, 1440), (640, 1395), (700, 1330), (724, 1274)], .15, .75), ([(518, 1590), (590, 1568), (680, 1590), (752, 1556), (794, 1528)], .3, .9), ([(640, 1395), (692, 1455), (698, 1520), (680, 1590)], .45, .9), ([(480, 1418), (430, 1456), (380, 1470), (340, 1462)], .1, .5), ([(380, 1470), (396, 1560), (420, 1682)], .4, .9)]
def rough(p, amp, q): 
    p = np.array(p, float)
    for _ in range(3): m = (p[1:] + p[:-1]) / 2; L = np.hypot(*(p[1:] - p[:-1]).T)[:, None]; m += q.normal(0, 1, m.shape) * L * amp; o = np.empty((len(p) + len(m), 2)); o[::2] = p; o[1::2] = m; p = o
    return p
def draw(ls, w, amp, q):                  # returns (line 0..1, when each point is reached 0..1)
    m = np.zeros((bh, BW), f32); w0 = np.full((bh, BW), 9., f32)
    for p, a, b in ls:
        p = rough(p, amp, q) * R; n = len(p) - 1
        for i in range(n):
            k = a + (b - a) * i / n; one = np.zeros((bh, BW), np.uint8) if 0 else None; P, Q = [tuple(np.int32(v * 16)) for v in p[i:i + 2]]; cv2.line(w0, P, Q, float(k), int(w * 5), cv2.LINE_8, 4); cv2.line(m, P, Q, 1., max(1, int(round(w * (1.15 - .4 * i / n)))), cv2.LINE_AA, 4)
    return cv2.GaussianBlur(m, (0, 0), .7), w0
poly_ = np.int32(np.array([(336, 1262), (420, 1274), (570, 1279), (720, 1271), (799, 1258), (797, 1500), (780, 1640), (740, 1720), (660, 1755), (560, 1766), (440, 1745), (375, 1690), (346, 1560)]) * R); body = np.zeros((bh, BW), np.uint8); cv2.fillPoly(body, [poly_], 1)
g = np.full(body.shape, cv2.GC_BGD, np.uint8); g[cv2.dilate(body, np.ones((25, 25), np.uint8)) > 0] = cv2.GC_PR_BGD; g[body > 0] = cv2.GC_PR_FGD; g[cv2.erode(body, np.ones((21, 21), np.uint8)) > 0] = cv2.GC_FGD; cv2.grabCut((LIN ** (1 / 2.2) * 255).astype(np.uint8), g, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
body = ((g == 1) | (g == 3)).astype(np.uint8) * (YI > 1262 + 17 * np.clip(1 - ((XI - 568) / 232) ** 2, 0, 1)) * (XI < 797); pm = np.zeros((bh, BW), f32); cv2.fillPoly(pm, [poly_], 1.); pm = cv2.GaussianBlur(pm, (0, 0), 14) > .5; body = cv2.morphologyEx(body.astype(np.uint8), cv2.MORPH_OPEN, np.ones((31, 31), np.uint8)); body = np.where(YI > 1560, pm, body).astype(np.uint8); BODY = cv2.GaussianBlur(body.astype(f32), (0, 0), 1.2)
q = np.random.default_rng(3); band, wr = draw(REAL, 17, 0, q); 
wide = cv2.dilate((band > .1).astype(np.uint8), np.ones((25, 25), np.uint8)); ok = (body * (1 - wide)).astype(f32); num, den = 0, 0
for s_ in (16, 34, 70): k_ = 1. / s_ ** 2; num = num + cv2.GaussianBlur(LIN * ok[..., None], (0, 0), s_) * k_; den = den + cv2.GaussianBlur(ok, (0, 0), s_) * k_
SMO = num / (den[..., None] + 1e-7) * (1 + rng.normal(0, .012, (bh, BW, 1)).astype(f32)); mix = (cv2.GaussianBlur(wide.astype(f32), (0, 0), 9) * 1.5).clip(0, 1)[..., None] * BODY[..., None]; CLEAN = LIN * (1 - mix) + SMO * mix
near = cv2.GaussianBlur((band > .3).astype(f32), (0, 0), 2); lg = L_(LIN)[..., 0]; dk = (cv2.morphologyEx(lg, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)) - lg) / (lg + .01) * near * (body > 0); dk = np.clip(cv2.GaussianBlur(dk, (0, 0), .6) * 2.1, -.5, .92)

def snap(p):                              # move a rough line onto the real dark crack in the photo
    p = np.array(p, float) * R; d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); u = np.arange(0, d[-1], 5.); Q = np.stack([np.interp(u, d, p[:, i]) for i in (0, 1)], 1); tn = np.gradient(Q, axis=0); tn /= np.hypot(*tn.T)[:, None]; nn = np.stack([-tn[:, 1], tn[:, 0]], 1); o = np.arange(-13, 14)
    pts = (Q[:, None] + nn[:, None] * o[None, :, None]).astype(f32); v = cv2.remap(cv2.GaussianBlur(dk.astype(f32), (0, 0), 1), pts[..., 0], pts[..., 1], cv2.INTER_LINEAR) - .004 * np.abs(o); k = o[v.argmax(1)].astype(float); k = np.array([np.median(k[max(0, i - 3):i + 4]) for i in range(len(k))]); k = np.convolve(np.pad(k, 1, 'edge'), [.25, .5, .25], 'valid'); return (Q + nn * k[:, None]) / R
def rline(ls):
    m = np.zeros((bh, BW), f32)
    for p, *_ in ls: cv2.polylines(m, [np.int32(snap(p) * R * 16)], False, 1., 2, cv2.LINE_AA, 4)
    return cv2.GaussianBlur(m, (0, 0), .7) * (body > 0)
rl = rline(REAL); nl, wn = draw(NEW, 2.0, .05, q)
nl *= BODY
side = np.exp(-((XI - 560) / 330) ** 2 - np.clip((YI - 1740) / 170, 0, 9) ** 2)[..., None] * np.clip((YI - 1762) / 26, 0, 1)[..., None] * (1 - BODY[..., None])
inner = np.exp(-(((XI - 568) / 200) ** 2 + ((YI - 1252) / 20) ** 2) ** 3)[..., None]; steam0 = f32([.10, .15, .20]); right = np.clip((XI - 380) / 700, 0, 1)[..., None]; GOLD = f32([.18, .95, 2.3])
key = lambda t, k: sm((t - C[k][0]) / (C[k][1] - C[k][0]))
lin = lambda t, k: min(max((t - C[k][0]) / (C[k][1] - C[k][0]), 0), 1)
def frame(t):
    op = lin(t, 'open'); a = np.clip((lin(t, 'show') * 1.08 - wr) / .05, 0, 1) * np.clip((wr - lin(t, 'hide') * 1.1 + .04) / .05, 0, 1) if t < C['open'][0] else np.clip((op * 1.9 - wr) / .05, 0, 1); b = np.clip((op * 1.08 - wn) / .04, 0, 1) if op > 0 else 0 * wn; g = key(t, 'gold'); w = key(t, 'warm'); hid = key(t, 'hide') * (1 - key(t, 'open'))
    im = CLEAN * (1 - (dk * a)[..., None]) * (1 - .86 * (nl * b)[..., None]); wind = 1 + .10 * np.sin(t * .9) - .30 * hid; im = im * wind * (1 + w * right * f32([.5, 1.5, 2.6]) * 2.0)
    if g > 0:
        pul = 1 + .06 * np.sin(t * 2.4); ln = np.maximum(rl * a, nl * b) * g; s = cv2.resize(ln, (BW // 4, bh // 4), interpolation=cv2.INTER_AREA); bl = cv2.resize(cv2.GaussianBlur(s, (0, 0), 2.2) * 1.0 + cv2.GaussianBlur(s, (0, 0), 9) * 1.6 + cv2.GaussianBlur(s, (0, 0), 34) * 3.0, (BW, bh))[..., None]
        im = im * (1 + bl * GOLD * 1.5) + bl * GOLD * .30 * pul; im = im * (1 - ln[..., None]) + ln[..., None] * f32([.75, 2.0, 3.2]) * pul; im = im + side * (LIN * 9 + .02) * GOLD * g * .75 * pul + inner * GOLD * g * .32
    im = im + smoke((bh, BW), 560 * R, 1262 * R, t, 560, 85, 4, 80) * steam0 * (.5 + .8 * w) * (1 - .7 * hid)
    return finish(im, t, T, C, None, gain=1.45, push=(.07, .02), cy=.526, near0=.5, drift=8, shade=.5, dy=20)
sys.exit(run(frame, C, sys.argv))
