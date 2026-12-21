#!/usr/bin/env python3
"""Lion's Heart Short: a whole night passes in the hospital window behind him, clock running, until morning. scene_window.py CFG.json [--stills ...]"""
import sys, json, numpy as np, cv2
from scene_cover import split, him, A
from story_text import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); rng = np.random.default_rng(5)
bg, _ = split(A + '/out/Lions_Heart_Facebook_Vertical.jpg'); face, matte = him(); f32 = np.float32
col = cv2.GaussianBlur(bg[900:916].mean(0)[None], (0, 0), 3)[0]; yy = np.arange(H, dtype=f32)[:, None, None]; up = col[None] * np.clip(.42 + .58 * (yy / 900), 0, 1)   # window and curtain carry on upward
k = np.clip((yy - 890) / 60, 0, 1); bg = (up * (1 - k) + bg * k).astype(f32)
xg, yg = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32))
glass = np.clip((xg - 288) / 10, 0, 1) * np.clip((1046 - xg) / 10, 0, 1); sky = (glass * np.clip((1010 - yg) / 60, 0, 1))[..., None]; glass = (glass * np.clip((1560 - yg) / 60, 0, 1))[..., None]
stars = np.zeros((H, W), np.uint8)
for _ in range(150): cv2.circle(stars, (int(rng.random() * W * 8), int(rng.random() * 1000 * 8)), int((.7 + rng.random() ** 3 * 1.9) * 8), int(90 + 165 * rng.random()), -1, cv2.LINE_AA, 3)
stars = stars.astype(f32)[..., None] / 255
def moon():
    n = 124; g = np.linspace(-1, 1, n, dtype=f32); X, Y = np.meshgrid(g, g); r = np.hypot(X, Y); ns = sum(cv2.GaussianBlur(rng.random((n, n)).astype(f32), (0, 0), q) * q * w for q, w in ((5, 1), (12, 1.3))); ns = (ns - ns.min()) / (ns.max() - ns.min())
    return (np.array([225, 238, 245], f32) * (.62 + .38 * ns[..., None])), np.clip((.94 - r) / .03, 0, 1)[..., None]
MO, MA = moon()
def blob(cx, cy, r): X, Y = np.meshgrid(np.arange(0, W, 6, dtype=f32), np.arange(0, H, 6, dtype=f32)); return cv2.resize(np.exp(-((X - cx) ** 2 + (Y - cy) ** 2) / (2 * r * r)), (W, H))[..., None]
def rays(t, cx, cy):                   # soft sunbeams from the horizon
    X, Y = np.meshgrid(np.arange(0, W, 4, dtype=f32), np.arange(0, H, 4, dtype=f32)); a = np.arctan2(Y - cy, X - cx); d = np.hypot(X - cx, Y - cy)
    r = (.5 + .5 * np.sin(a * 9 + t * .22)) * (.5 + .5 * np.sin(a * 17 - t * .15 + 1)); return cv2.resize((r * np.exp(-d / 620)).astype(f32), (W, H))[..., None]
shade = (np.clip(1 - np.arange(H) / 860, 0, 1) * .38 + np.clip((np.arange(H) - 1480) / 440, 0, 1) * .5)[:, None, None].astype(f32)
def lum(a): return (a @ np.array([.11, .59, .3], f32))[..., None]
def frame(t):
    d0, d1 = C['dawn']; q = sm((t - d0) / (d1 - d0)); pre = sm((t - d0 + 2.2) / 2.6) * (1 - q)
    L = lum(bg); night = L * np.array([.46, .30, .20], f32) * (1 - .35 * glass) + L * glass * np.array([.10, .06, .03], f32); night = night + bg * .05
    ng = night + sky * (np.array([34, 18, 8], f32) + stars * 200)
    u = t / C['dawn'][1]; mx, my = 862 + 120 * u, 952 + 118 * u ** 1.5; ng += blob(mx, my, 190) * np.array([60, 42, 28], f32) * glass
    x0, y0 = int(mx) - 62, int(my) - 62; x1 = min(W, x0 + 124); w_ = x1 - x0; ma = MA[:, :w_] * sky[y0:y0 + 124, x0:x1]; ng[y0:y0 + 124, x0:x1] = ng[y0:y0 + 124, x0:x1] * (1 - ma) + MO[:, :w_] * ma
    ng += blob(960, 1120, 420) * np.array([70, 62, 120], f32) * .55 * pre * glass      # first light
    day = bg * np.array([.92, 1.0, 1.07], f32) * 1.06; im = ng * (1 - q) + day * q
    if q > 0: im += rays(t, 960, 1010) * np.array([70, 150, 215], f32) * .85 * q + blob(960, 1000, 210) * np.array([90, 175, 240], f32) * .75 * q
    z = 1.12 + .06 * t / T; im = cv2.warpAffine(im, f32([[z, 0, 540 - 540 * z - 58], [0, z, H - H * z]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    s = 1.14 + .05 * t / T; cx, ey = 462 - 14 * t / T, 1212; P = f32([[s, 0, cx - 535 * s], [0, s, ey - 446 * s]])
    f = cv2.warpAffine(face, P, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(f32); m = cv2.warpAffine(matte, P, (W, H), borderMode=cv2.BORDER_REPLICATE)[..., None].astype(f32) / 255
    side = np.clip((xg - cx + 330 * s) / (620 * s), 0, 1)[..., None]                   # window side
    n_f = lum(f) * np.array([1.02, .78, .60], f32) * (.38 + .62 * side ** 1.4) + f * .10; eye = np.exp(-(((xg - cx) / (270 * s)) ** 4 + ((yg - ey) / (100 * s)) ** 4))[..., None]; n_f *= .80 + .55 * eye
    d_f = f * np.array([.84, 1.0, 1.14], f32) * (.94 + .34 * side); f = n_f * (1 - q) + d_f * q; mxv = f.max(2, keepdims=True); f *= np.where(mxv > 165, (165 + 65 * (1 - np.exp(-(mxv - 165) / 65))) / np.maximum(mxv, 1), 1)
    im = im * (1 - m) + f * m
    mins = 20 * 60 + 600 * min(1, max(0, t / C['six_at'])); mins = int(mins // 5 * 5) % 1440; hh, mm = divmod(mins, 60); clock = f"{(hh - 1) % 12 + 1}:{mm:02d} {'PM' if hh >= 12 else 'AM'}"
    return words(im * (1 - shade), t, C, (clock, '#bfd9ff' if q < .5 else C['accent']))
sys.exit(run(frame, C, sys.argv))
