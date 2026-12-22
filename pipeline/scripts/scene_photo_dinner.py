#!/usr/bin/env python3
"""Say It Like a Kid Would: a family dinner with one empty chair; the room goes quiet and dim, then the light finds the chair. scene_photo_dinner.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('dinner_empty_chair.png'); bh = LIN.shape[0]; Gs = lambda x, y, a, b: np.exp(-(((XI - x) / a) ** 2 + ((YI - y) / b) ** 2))[..., None].astype(f32)
lum = L_(LIN); CA = [(606, 1296, 1.0), (610, 1548, .9), (610, 1492, .55)]; FL = [Gs(605, 1292, 17, 30), Gs(610, 1545, 40, 46)]; hot = np.clip(LIN[..., 2:3] * 2.2 - .35, 0, 1)
bulb = shape916([(476, 178), (678, 178), (668, 206), (486, 206)], R, bh, 3); NEAR = [1 / (1 + (np.hypot(XI - x, (YI - y) * 1.15) / 150) ** 2)[..., None] for x, y in ((605, 1290), (610, 1540))]
cone = np.exp(-((XI - 575) / (120 + .36 * np.clip(YI - 200, 0, 2000))) ** 2)[..., None] * np.clip((YI - 190) / 60, 0, 1)[..., None]; CHAIR = Gs(572, 1110, 235, 250); PLATE = Gs(577, 1225, 175, 62); wall = np.clip((1200 - YI) / 60, 0, 1)[..., None] * (1 - np.clip(lum * 60 - .9, 0, 1)); ns = cv2.GaussianBlur(rng.normal(0, 1, (bh // 8, BW // 8)).astype(f32), (0, 0), 14) * 48; HZ = cv2.resize(ns, (BW, bh))[..., None] * .25 + 1
q = np.random.default_rng(2); DU = [(q.uniform(330, 820), q.uniform(620, 1300), q.uniform(.5, 1.3), q.uniform(0, 6.28)) for _ in range(60)]
def frame(t):
    hu = sm((t - C['hush'][0]) / (C['hush'][1] - C['hush'][0])); li = sm((t - C['light'][0]) / (C['light'][1] - C['light'][0])); lo = sm((t - C['loud']) / 1.1); fk = lambda p: 1 + .10 * np.sin(t * 7.3 + p) * np.sin(t * 2.9 + p * 2) + .05 * np.sin(t * 12.1 + p); amb = 1.05 - .46 * hu + .34 * li + .22 * lo; im = LIN * amb * (1 - .30 * bulb * (hu - li))
    for i, (f, n) in enumerate(zip(FL, NEAR)): k = fk(i * 1.7) * (1 - .35 * hu + .75 * li + .4 * lo); im = im + LIN * n * f32([.25, .75, 1.25]) * k * .95 + f * hot * f32([.12, .55, 1.2]) * k * .55
    im = im + li * ((LIN * 2.6) * cone * f32([.45, .85, 1.25]) * (CHAIR * 1.5 + PLATE * .22) * (1 + .5 * lo) + wall * cone * CHAIR * HZ * f32([.006, .020, .044]) * (1.2 + .9 * lo) + bulb * f32([.10, .42, .85]) * .55 + cone * np.clip((1000 - YI) / 500, 0, 1)[..., None] * HZ * f32([.0010, .0032, .0068]) * 1.5); lay = np.zeros((bh, BW), np.uint8)
    for x, y, r, p in DU: cv2.circle(lay, (int((x + 26 * np.sin(t * .4 * r + p)) * R * 8), int((y - ((t * 13 * r) % 160)) * R * 8)), int(1.5 * r * R * 8), int(170 * li * (.6 + .4 * np.sin(t * 1.7 + p))), -1, cv2.LINE_AA, 3)
    im = im + cv2.GaussianBlur(lay.astype(f32) / 255, (0, 0), 1.3)[..., None] * cone * f32([.25, .55, .85]) * .55; z = 1.05 + .17 * sm(t / T); im = cv2.warpAffine(im, f32([[z, 0, (572 - 572 * z) * R], [0, z, (1150 - 1150 * z) * R]]), (BW, bh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return finish(im, t, T, C, None, gain=1.62, push=(.01, .02), cy=.526, near0=.5, drift=0, shade=.45, dy=-30)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
