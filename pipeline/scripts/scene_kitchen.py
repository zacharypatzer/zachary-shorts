#!/usr/bin/env python3
"""Who You Stay For Short: a dark kitchen at night; the lamp comes on at 'I know that kitchen light' and shows the drawings on the fridge. scene_kitchen.py CFG.json"""
import sys, json, numpy as np, cv2
from scene_cover import split, him, A
from story_text import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); f32 = np.float32; rng = np.random.default_rng(3)
bg, _ = split(A + '/out/Who_You_Stay_For_Facebook_Vertical.jpg'); face, matte = him()
a0, a1 = 236, 878; top, bot = cv2.GaussianBlur(bg[a0 - 14:a0].mean(0)[None], (0, 0), 5)[0], cv2.GaussianBlur(bg[a1:a1 + 14].mean(0)[None], (0, 0), 5)[0]      # take the title out of the window
k = np.linspace(0, 1, a1 - a0)[:, None, None]; bg[a0:a1] = top[None] * (1 - k) + bot[None] * k; bg = bg.astype(f32)
xg, yg = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32)); lum = lambda a: (a @ f32([.11, .59, .3]))[..., None]
win = np.clip((xg - 62) / 8, 0, 1) * np.clip((1008 - xg) / 8, 0, 1) * np.clip((1312 - yg) / 14, 0, 1); win = win[..., None]
stars = np.zeros((H, W), np.uint8)
for _ in range(120): cv2.circle(stars, (int(rng.random() * W * 8), int(rng.random() * 1010 * 8)), int((.6 + rng.random() ** 3 * 1.7) * 8), int(80 + 150 * rng.random()), -1, cv2.LINE_AA, 3)
stars = stars[..., None].astype(f32) / 255 * win * np.clip((1010 - yg) / 120, 0, 1)[..., None]
LX, LY = 1000, 1540                    # the lamp in the cover art
d = np.hypot(xg - LX, (yg - LY) * 1.05); pool = np.exp(-(d / 620) ** 1.5)[..., None]; near = np.exp(-(d / 150) ** 2)[..., None]
L = lum(bg); night = L * f32([.50, .32, .21]) * (1 - .25 * win) + bg * .035 + win * f32([20, 11, 5]) + stars * f32([210, 200, 190])
lamp0 = np.exp(-((np.abs(xg - LX) / 78) ** 4 + (np.abs(yg - 1535) / 74) ** 4))[..., None]; night *= 1 - .55 * lamp0        # the shade is dark while it's off
lit = bg * f32([.80, .97, 1.10]) * (.50 + .72 * pool) * (1 - .62 * win) + night * .55 * win + stars * 90 + near * f32([40, 95, 140]) * .8
shade = (np.clip(1 - np.arange(H) / 960, 0, 1) * .30 + np.clip((np.arange(H) - 1560) / 360, 0, 1) * .45)[:, None, None].astype(f32)
def frame(t):
    on = C['lamp']; q = sm((t - on) / .28); w = q * (1 + .22 * max(0, 1 - abs(t - on - .3) / .35)); im = night * (1 - q) + lit * w
    z = 1.075 + .035 * t / T; ox, oy = 1080 - 1080 / z - (3 if z > 1.004 else 0), H - H / z
    im = cv2.warpAffine(im, f32([[z, 0, -ox * z], [0, z, -oy * z]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    s = .968 + .045 * t / T; cx, ey = 556 - 6 * t / T, 1312; P = f32([[s, 0, cx - 535 * s], [0, s, ey - 446 * s]])
    f = cv2.warpAffine(face, P, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(f32); m = cv2.warpAffine(matte, P, (W, H), borderMode=cv2.BORDER_REPLICATE)[..., None].astype(f32) / 255
    side = np.clip((xg - cx + 330 * s) / (640 * s), 0, 1)[..., None]; eye = np.exp(-(((xg - cx) / (270 * s)) ** 4 + ((yg - ey) / (105 * s)) ** 4))[..., None]
    n_f = lum(f) * f32([1.06, .80, .62]) * (.84 + .22 * (1 - side)) * (.80 + .75 * eye); l_f = f * f32([.72, .97, 1.20]) * (.62 + .72 * side ** 1.3)
    f = n_f * (1 - q) + l_f * w; mx = f.max(2, keepdims=True); f *= np.where(mx > 160, (160 + 66 * (1 - np.exp(-(mx - 160) / 66))) / np.maximum(mx, 1), 1)
    im = im * (1 - m) + f * m
    return words(im * (1 - shade), t, C)
sys.exit(run(frame, C, sys.argv))
