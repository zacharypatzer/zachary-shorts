#!/usr/bin/env python3
"""Remember Me, photo version: a real match burns down with the 12 second countdown, goes out, and the room stays warm. scene_photo_match.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('match.png'); bh = LIN.shape[0]; T1 = C['timer'][1]
# empty background behind the match (straight blend between the two sides)
BG = LIN.copy(); a, b = int(536 * R), int(626 * R); y0, y1 = int(880 * R), int(1462 * R); k = np.linspace(0, 1, b - a)[None, :, None]; l = cv2.blur(LIN[y0:y1, a - 8:a], (1, 15)).mean(1, keepdims=True); r = cv2.blur(LIN[y0:y1, b:b + 8], (1, 15)).mean(1, keepdims=True); BG[y0:y1, a:b] = l * (1 - k) + r * k; k = np.clip((YI - 1428) / 10, 0, 1)[..., None]; BG = BG * (1 - k) + LIN * k
st = np.clip((np.abs(LIN - BG).max(2) - .006) / .02, 0, 1) * (np.abs(XI - 581) < 30) * (YI > 900) * (YI < 1480); st = cv2.morphologyEx(st.astype(f32), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); st = np.maximum(st, np.clip(16.5 - np.abs(XI - 581), 0, 1) * (YI > 925) * (YI < 1480)).astype(f32); ST = cv2.GaussianBlur(st, (0, 0), .7); CX = 581.
rim = np.clip((YI - 1462) / 4, 0, 1)[..., None]                      # the cup in front of the stick
char = cv2.GaussianBlur(rng.normal(0, 1, (bh, BW)).astype(f32), (0, 0), 2.2) * 5
lamp = np.exp(-(((XI - 40) / 170) ** 2 + ((YI - 1160) / 190) ** 2)) + np.exp(-(((XI - 1125) / 150) ** 2 + ((YI - 1160) / 180) ** 2)); lamp = lamp[..., None].astype(f32); far = np.exp(-(((XI - 40) / 620) ** 2 + ((YI - 1160) / 560) ** 2)) + np.exp(-(((XI - 1125) / 600) ** 2 + ((YI - 1160) / 560) ** 2)); far = far[..., None].astype(f32)
table = np.clip((YI - 1340) / 260, 0, 1)[..., None]; HOT = f32([.30, .92, 1.9])
def flame(im, x, y, t, s, base):          # x, y: heart of the burning edge; s: size 0..1.3
    x0, x1, Y0, Y1 = max(int(x - 190), 0), int(x + 190), max(int(y - 430), 0), int(y + 70); xx, yy = X[Y0:Y1, x0:x1], Y[Y0:Y1, x0:x1]; h = 285 * s * (1 + .05 * np.sin(t * 7.1) + .04 * np.sin(t * 11.3 + 1)); v = (y + 26 - yy) / h; vv = np.clip(v, 0, 1)
    cx = x + (9 * np.sin(vv * 3.0 - t * 6.0) + 5 * np.sin(vv * 6.5 - t * 10.5 + 1.3)) * vv ** 1.5 + 9 * np.sin(t * 1.3) * vv ** 2; w = 47 * s ** .6 * 2.05 * (vv + .015) ** .52 * (1 - vv) ** .78 + .6; d = np.abs(xx - cx) / w; body = np.clip((1.06 - d) / .42, 0, 1) * (v > 0) * (v < 1); body = body * body * (3 - 2 * body)
    hot = np.clip(1.02 - d * 1.02, 0, 1) ** .55 * np.clip((vv - .10) / .26, 0, 1) * np.clip((1.02 - vv) / .28, 0, 1) * (v < 1); dark = np.exp(-(((xx - x) / (17 * s + 4)) ** 2 + ((vv - .15) / .13) ** 2)); blue = body * np.clip(1 - vv / .22, 0, 1)
    col = f32([.015, .24, 1.35]) * body[..., None] * (.55 + .45 * vv[..., None]) + f32([1.0, 1.75, 2.1]) * hot[..., None] ** 1.35 * (1 - .62 * dark[..., None]) + f32([.55, .16, .03]) * blue[..., None] * .7
    al = np.clip(body * (.30 + .65 * hot), 0, .93)[..., None]; im[Y0:Y1, x0:x1] = im[Y0:Y1, x0:x1] * (1 - al) + col * min(1, s * 1.6)
    g = np.zeros((bh // 8, BW // 8), f32); cv2.circle(g, (int(x / 8), int((y - 105 * s) / 8)), max(2, int(8 * s)), 1., -1); g = cv2.GaussianBlur(g, (0, 0), 7) * 9 + cv2.GaussianBlur(g, (0, 0), 24) * 26; return cv2.resize(g, (BW, bh))[..., None] * f32([.010, .055, .15]) * s
def frame(t):
    u = min(1, max(0, t / T1)) ; yb = 962 + 458 * u ** .94; out = 1 - sm((t - T1) / .5); fl = out * (1 + .45 * np.exp(-t * 3.2)) * (1 + .035 * np.sin(t * 6.3) + .025 * np.sin(t * 9.7 + 2)); s = fl * (.90 + .16 * sm((t - 6.5) / 3)); stay = sm((t - 7.8) / 6) * .45 + sm((t - T1 + .2) / 1.9) * .75
    # the stick: wood below the burning edge, a thin bent black curl above it
    im = BG.copy(); q = np.clip((yb - YI) / 1, 0, 600); L = (yb - 905) * .62; bend = 40 * u * (q / 190) ** 1.7; sx = (XI - bend - CX) / (1 - .30 * np.clip(q / 60, 0, 1) * u) + CX; sy = yb - q * ((yb - 908) / max(L, 1)); mx, my = np.where(YI < yb, sx, XI).astype(f32) * R, np.where(YI < yb, sy, YI).astype(f32) * R
    m = cv2.remap(ST, mx, my, cv2.INTER_LINEAR)[..., None]; stk = cv2.remap(LIN, mx, my, cv2.INTER_LINEAR); bn = np.clip((yb + 26 - YI + char * 7) / 34, 0, 1)[..., None]; ash = (.0022 + .0030 * np.clip(char, -.6, 1.6))[..., None] * f32([.9, 1, 1.1]); emb = np.exp(-((YI - yb + char * 4) / 9) ** 2)[..., None] * (.35 + .65 * out) * np.clip(1 - (t - T1) / 2.2, 0, 1)
    stk = stk * (1 - bn) + ash * bn + emb * f32([.02, .22, 1.3]); im = im * (1 - m) + stk * m; im = im * (1 - rim) + LIN * rim
    fy = yb - 95 * s; d = np.hypot((XI - CX), (YI - fy) * .9); fall = 1 / (1 + (d / 210) ** 2)[..., None]; lit = 9.5 * fall * fl; near = np.clip((YI - fy) / 200, 0, 1)[..., None]
    pool = np.exp(-(((XI - CX) / 420) ** 2 + ((YI - 1660) / 210) ** 2))[..., None] * table * fl * (.7 + .5 * u); im = im * (.42 + .5 * stay * table + HOT * (lit * .55 + 2.6 * pool + stay * (1.6 + 5.5 * table * far) + 0 * near)) + (lamp * f32([.05, .28, .80]) + far * f32([.005, .030, .098])) * stay * 1.15 * (1 - .92 * m * bn)
    if s > .02: im = im + flame(im, CX * R + (3 * np.sin(t * 2.1)), yb * R, t, max(s, .05), 0)
    if t > T1: k = sm((t - T1) / .5) * np.clip(1 - (t - T1 - 1.6) / 2.6, .25, 1); im = im + smoke((bh, BW), (CX + 26) * R, (yb - 60) * R, t, 900, 62, 1, 130) * f32([.12, .17, .24]) * k
    c = [c for c in C['cards'] if c['at'] <= t][-1]; left = int(np.ceil(min(12, max(0, T1 - t)) - 1e-6)); return finish(im, t, T, C, None if c.get('notimer') else (f'0:{left:02d}', '#ffffff'), gain=1.30, push=(.05, .03), cy=.526, near0=.5, drift=0, shade=.45, dy=-172)
sys.exit(run(frame, C, sys.argv))
