#!/usr/bin/env python3
"""Floor of Shadows Short: the elevator climbs 1 to 4 behind him, then the doors open on the hallway. scene_elevator.py CFG.json"""
import sys, json
from scene_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); rng = np.random.default_rng(6)
hall, _ = split(A + '/out/Floor_of_Shadows_Facebook_Vertical.jpg'); hall = cv2.warpAffine(hall.astype(f32), f32([[1, 0, 0], [0, 1, 62]]), (W, H), borderMode=cv2.BORDER_REPLICATE) * 1.25
TOP = 884; br = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(f32), (0, 0), sigmaX=.6, sigmaY=60) * 60
def panel(flip):
    x = np.arange(560, dtype=f32) / 560; x = x[::-1] if flip else x; g = 78 + 34 * np.exp(-((x - .32) / .16) ** 2) + 18 * np.exp(-((x - .78) / .08) ** 2) - 16 * x; return (g[None, :, None] + br[:, :560, None]) * f32([1.10, 1.02, .95])
PL, PR = panel(False), panel(True); wall = (54 + 14 * np.exp(-((XG - 540) / 420) ** 2) + br * .4)[..., None] * f32([1.08, 1.0, .94]); frame_ = np.zeros((H, W, 1), f32); frame_[TOP - 22:TOP] = 1; frame_[TOP:, :34] = 1; frame_[TOP:, -34:] = 1
wall = wall * (1 - frame_) + frame_ * f32([122, 116, 110])
def plate(n, glow):                    # 1 2 3 4 lights over the doors
    def fn(d, k, im):
        d.rounded_rectangle([0, 0, 620 * k - 1, 116 * k - 1], 24 * k, fill=(10, 11, 13, 255), outline=(120, 124, 130, 255), width=3 * k)
        for i in range(4):
            x, on = (92 + 145 * i) * k, i + 1 == n; d.ellipse([x - 42 * k, 16 * k, x + 42 * k, 100 * k], fill=(255, 178, 60, 255) if on else (34, 36, 40, 255), outline=(255, 214, 140, 255) if on else (84, 88, 94, 255), width=3 * k)
            d.text((x, 58 * k), str(i + 1), font=font(54 * k), fill=(30, 16, 0, 255) if on else (130, 134, 140, 255), anchor='mm')
    return drawn(620, 116, fn)
PLATES = [plate(i, 1) for i in range(1, 5)]
SIGN = drawn(620, 116, lambda d, k, im: (d.rounded_rectangle([0, 0, 620 * k - 1, 116 * k - 1], 24 * k, fill=(236, 240, 244, 255), outline=(60, 110, 160, 255), width=5 * k), d.text((310 * k, 58 * k), '4  ·  ONCOLOGY', font=font(62 * k), fill=(22, 66, 112, 255), anchor='mm')))
def frame(t):
    n = sum(t >= x for x in C['floors']); o = sm((t - C['open']) / 1.7); w_ = 506; im = wall.copy(); sh = int(round(o * w_ * .93)); D = np.zeros((H, W, 3), f32)
    if o > 0: D[:] = hall * f32([1.06, 1.0, .97]) * (.55 + .75 * o) + 34 * o
    for P, x0, x1, dx in ((PL, 34, 540, -sh), (PR, 540, 1046, sh)):
        a, b = max(34, x0 + dx), min(1046, x1 + dx)
        if b > a: D[:, a:b] = P[:, a - x0 - dx + 20:b - x0 - dx + 20]
    if o < 1:                          # light slides down the steel as each floor goes by
        l = sum(np.exp(-((YG - (TOP - 260 + 1500 * (t - x + .75) / 1.5)) / 120) ** 2) for x in C['floors'][1:] if -.9 < t - x < 1.0)
        if not np.isscalar(l): D += (l * 64)[..., None] * f32([1.05, 1.0, .92]) * (1 - o)
        D[:, 537 - sh:540 - sh] *= .3; D[:, 540 + sh:543 + sh] *= .3
    im[TOP:, 34:1046] = D[TOP:, 34:1046]; im = zoom(im, 1.0 + .03 * t / T, 540, 830); f, m = place(.93 + .05 * t / T, 540, 1352)
    z = sm((t - C['zap']) / .25) * (1 - sm((t - C['zap'] - 2.6) / .8)); rim = np.clip(m - cv2.erode(m, np.ones((25, 25), np.uint8))[..., None], 0, 1); rim = cv2.GaussianBlur(rim, (0, 0), 7)[..., None]
    f = cool(f, .90) * (1 - .35 * o) + f * f32([1.02, 1.0, 1.0]) * .62 * o; im = im * (1 - m) + f * m; im += rim * f32([255, 190, 110]) * z * (.55 + .25 * np.sin(t * 17) * np.sin(t * 7.3)); im += rim * f32([235, 225, 215]) * .55 * o
    p, a = SIGN if t > C['open'] + .55 else PLATES[min(max(n, 1), 4) - 1]; im *= 1 - SHADE; sprite(im, p, a, 540, 800, 0, 1, .5); return words(im, t, C)
sys.exit(run(frame, C, sys.argv))
