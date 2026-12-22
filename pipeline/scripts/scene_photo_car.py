#!/usr/bin/env python3
"""How You Come Back: sitting in a parked car, phone face down and buzzing, a car goes by, then the door opens and the light comes on. scene_photo_car.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('car_porch_light.png'); bh = LIN.shape[0]; Gs = lambda x, y, a, b: np.exp(-(((XI - x) / a) ** 2 + ((YI - y) / b) ** 2))[..., None].astype(f32)
LIN = LIN * np.clip(YI / 260, 0, 1)[..., None] ** 1.5       # the roof edge fades out, so nothing is mirrored at the top
OUT = shape916([(0, 0), (480, 0), (1152, 208), (1152, 872), (915, 1056), (640, 1056), (300, 1062), (0, 1076)], R, bh, 2.0); INS = 1 - OUT; PH = shape916([(456, 1716), (480, 1692), (524, 1664), (540, 1664), (820, 1722), (838, 1746), (818, 1800), (795, 1832), (768, 1838), (470, 1762), (452, 1742)], R, bh, 1.4)
gx, gy = (XI - 640), (YI - 1752); c_, s_ = np.cos(.235), np.sin(.235); u, v = (gx * c_ + gy * s_) / 188, (-gx * s_ + gy * c_) / 52; rr = np.maximum(np.abs(u) ** 3 + np.abs(v) ** 3, 1e-4) ** (1 / 3); LEAK = (1 / (1 + (np.maximum(rr - .92, 0) / .30) ** 2))[..., None] * (1 - PH) * INS; RIM = np.exp(-((rr - 1.02) / .07) ** 2)[..., None] * (1 - PH) * np.clip((YI - 1712 - (XI - 456) * .10) / 26, 0, 1)[..., None]
SW = [(0., 0), (.0, 1)]; lum0 = L_(LIN); rel = np.clip(LIN / (cv2.GaussianBlur(LIN, (0, 0), 26) + .0025), .3, 3.2); LAMP = Gs(739, 820, 13, 11); DOOR = Gs(716, 850, 150, 100) * OUT; WIN = shape916([(583, 810), (622, 808), (622, 868), (583, 868)], R, bh, 1.3); bar = 1 - .7 * (np.abs(XI - 602) < 1.6)[..., None]
up = np.clip((1750 - YI) / 700, 0, 1)[..., None]; DOME = (LIN * 9 / (1 + LIN * 12) + .0035 * rel) * (.35 + .65 * np.exp(-(((XI - 760) / 620) ** 2 + ((YI - 1500) / 520) ** 2)))[..., None]; cab = [cv2.GaussianBlur(rng.normal(0, 1, (bh // 4, BW // 4)).astype(f32), (0, 0), 22) * 78 for _ in range(1)][0]; HAZE = (cv2.resize(cab, (BW, bh))[..., None] * .3 + 1)
def frame(t):
    fl = 1 + .03 * np.sin(t * 9) * np.sin(t * 2.3); wn = sm((t - C['window']) / .25); dm = sm((t - C['dome']) / .30); im = LIN * (1.0 + .0 * t); im = im + (LIN * 2.2 + .0012) * DOOR * f32([.35, .8, 1.25]) * fl + LAMP * f32([.35, 1.2, 1.9]) * fl
    im = im + (WIN * bar * f32([.05, .20, .62]) + Gs(602, 845, 70, 60) * OUT * f32([.003, .012, .042])) * wn
    b = sum(sm((t - s) / .10) * (1 - sm((t - s - 1.05) / .5)) * (.72 + .28 * np.sin((t - s) * 26)) for s in C['buzz']); im = im + (LEAK * (LIN * 34 + .010 * rel) * f32([1.25, 1.02, .72]) * 1.15 + RIM * f32([.75, .62, .45])) * b
    w = (t - C['sweep']) / 1.5                              # headlights of a passing car slide across the inside
    if -.2 < w < 1.2: x = -260 + 1650 * w; k = np.sin(np.pi * np.clip((w + .2) / 1.4, 0, 1)); im = im + np.exp(-((XI - x - (YI - 1400) * .35) / 170) ** 2)[..., None] * INS * (LIN * 16 / (1 + LIN * 10) + .012 * rel) * f32([1.0, 1.0, .92]) * k * .95 + np.exp(-((XI - x) / 330) ** 2)[..., None] * OUT * np.clip((YI - 700) / 260, 0, 1)[..., None] * (LIN * 5 + .001) * k
    im = im + INS * DOME * f32([.62, .95, 1.25]) * dm * 1.35 + OUT * f32([.0012, .0018, .0022]) * dm
    if b > .02: x0, y0, x1, y1 = [int(q * R) for q in (430, 1640, 860, 1860)]; M = f32([[1, 0, 1.3 * np.sin(t * 150)], [0, 1, .9 * np.cos(t * 131)]]); a = PH[y0:y1, x0:x1]; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - a) + cv2.warpAffine(im[y0:y1, x0:x1], M, (x1 - x0, y1 - y0), borderMode=cv2.BORDER_REPLICATE) * a
    return finish(im, t, T, C, None, gain=3.0, push=(.045, .05), cy=.526, near0=.45, drift=7, shade=.2, dy=-95)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
