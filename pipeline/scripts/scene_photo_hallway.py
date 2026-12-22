#!/usr/bin/env python3
"""Nobody Wore a Cape: worn sneakers and a coffee in a hospital hallway; the lights come on toward us, somebody walks by, the sun comes in. scene_photo_hallway.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('sneakers_hallway.png'); bh = LIN.shape[0]
G = lambda x, y, sx, sy: np.exp(-(((XI - x) / sx) ** 2 + ((YI - y) / sy) ** 2))[..., None].astype(f32)
PAN = [G(1057, 986, 34, 9) + G(1052, 961, 34, 9), G(1040, 906, 44, 13), G(1015, 803, 60, 20), 0 * G(0, 0, 1, 1)]; FAR = [G(1060, 1060, 70, 170), G(1010, 1050, 150, 260), G(900, 1080, 330, 420), G(520, 1500, 700, 620)]; tot = sum(FAR) + .15; REF = np.clip((XI - 940) / 30, 0, 1)[..., None] * np.clip((YI - 1260) / 40, 0, 1)[..., None] * np.clip((1690 - YI) / 60, 0, 1)[..., None]
wall = shape916([(0, 0), (500, 0), (512, 1255), (0, 1365)], R, bh, 2); floor = shape916([(0, 1370), (512, 1262), (1152, 1165), (1152, 2048), (0, 2048)], R, bh, 3)
def panes(t, drop):                        # sun through a window we can't see: four panes on the wall, stretched ones on the floor
    W1 = 0
    for i in range(2):
        for j in range(2): x0, y0 = 70 + i * 190, 560 + j * 235 + drop; W1 = W1 + shape916([(x0, y0 + 26), (x0 + 168, y0 - 6), (x0 + 168, y0 + 196), (x0, y0 + 232)], R, bh, 5)
    return W1 * wall
FL = (shape916([(150, 1420), (560, 1330), (1010, 1660), (520, 1900)], R, bh, 26) + shape916([(640, 1312), (900, 1262), (1152, 1420), (1152, 1600)], R, bh, 26)) * floor
def frame(t):
    on = [sm((t - s) / .16) for s in C['lights']]; dn = sm((t - C['dawn'][0]) / (C['dawn'][1] - C['dawn'][0])); lit = (.15 + sum(f * o for f, o in zip(FAR, on))) / tot; im = LIN * (.34 + .72 * lit + .55 * on[3]); 
    for p, o in zip(PAN, on): im = im * (1 - np.minimum(p, 1) * (1 - o) * .93)
    im = im * (1 - REF * .72 * (1 - on[2]))
    for s, dr in C['walkers']:             # somebody walks past between the light and the wall: only their soft shadow
        u = (t - s) / 1.9
        if 0 < u < 1: x = (1010 - 1250 * u) if dr > 0 else (-260 + 1250 * u); st = np.sin(u * 20); sh = G(x, 640, 62, 74) + G(x + 6, 880, 108, 190) + G(x - 30 * st, 1130, 48, 170) + G(x + 34 * st, 1130, 48, 170); im = im * (1 - np.clip(sh, 0, 1) * wall * .62) * (1 - G(x + 90, 1400, 240, 70) * floor * .40)
    if dn > 0: im = im + LIN * (panes(t, -30 + 60 * (1 - dn)) * f32([1.5, 3.3, 5.4]) * np.clip(.35 + XI / 520, .35, 1.15)[..., None] + FL * f32([.35, 1.25, 2.5]) * .85 + f32([.10, .28, .52])) * dn
    im = im + smoke((bh, BW), 885 * R, 1398 * R, t, 330, 34, 3, 62) * f32([.030, .036, .042]) * (.8 + 1.6 * dn)
    return finish(im, t, T, C, None, gain=1.55, push=(.045, .055), cy=.526, near0=.5, drift=10, shade=.55, dy=20)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
