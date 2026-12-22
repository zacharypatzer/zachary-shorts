#!/usr/bin/env python3
"""Tough On Me: dad's gloves and lunchbox on a tailgate before dawn; the house light comes on, the brake light glows, the sun comes up. scene_photo_tailgate.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('gloves_tailgate.png'); bh = LIN.shape[0]; g8 = LIN ** (1 / 2.2) * 255; B, G, Rr = g8[..., 0], g8[..., 1], g8[..., 2]
cab = shape916([(0, 893), (62, 896), (68, 934), (84, 962), (96, 1040), (106, 1120), (120, 1230), (0, 1250)], R, bh, .5)[..., 0] > .4; sky = ((YI < 880) | (YI < 1088) & (g8.max(2) > 62)) & ~cab; sky = cv2.morphologyEx(sky.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lb, st, _ = cv2.connectedComponentsWithStats(sky); sky = (lb == 1 + st[1:, 4].argmax()).astype(np.uint8); SKY = cv2.GaussianBlur(cv2.dilate(sky, np.ones((3, 3), np.uint8)).astype(f32), (0, 0), 1.)[..., None]
hz = 1075.; e = np.clip((hz - YI) / hz, 0, 1)[..., None]; low = np.exp(-e * hz / 190); det = np.clip(LIN / (cv2.GaussianBlur(LIN, (0, 0), 30) + .01), .6, 1.5); DS = (f32([.66, .43, .19]) * (1 - low) + f32([.20, .54, 1.18]) * low) * det * (.70 + .3 * e ** .4); base = np.minimum(LIN, .5); farw = np.clip((1330 - YI) / 230, 0, 1)[..., None] * (1 - SKY) * np.clip((XI - 300) / 40, 0, 1)[..., None]
DAY = base ** .84 * f32([1.7, 2.2, 2.6]) + farw * f32([.05, .075, .11]) * np.exp(-((YI - 1110) / 90) ** 2)[..., None]; lum0 = L_(LIN); tops = np.clip((lum0 - cv2.GaussianBlur(lum0[..., 0], (0, 0), 14)[..., None]) * 8, 0, 1) * np.clip((YI - 1280) / 40, 0, 1)[..., None]
lens = shape916([(0, 1236), (98, 1220), (100, 1512), (0, 1566)], R, bh, 2.0); rib = np.clip(LIN[..., 2:3] * 9, 0, 1); RED = spill(LIN.shape, 70, 1400, 260, R, 1.6, 1.0) * (1 - SKY) * np.clip((YI - 1050) / 160, 0, 1)[..., None]
Gs = lambda x, y, a, b: np.exp(-(((XI - x) / a) ** 2 + ((YI - y) / b) ** 2))[..., None].astype(f32); WINS = np.clip(LIN[..., 2:3] * 14 - .25, 0, 1) * (Gs(945, 1130, 22, 18) + Gs(885, 1132, 26, 18)) * (1 - SKY); LAMP = Gs(962, 1118, 5, 5); PORCH = Gs(935, 1140, 95, 60) * (1 - SKY)
fog = [cv2.GaussianBlur(rng.normal(0, 1, (bh // 4 + 1, BW // 2)).astype(f32), (0, 0), sigmaX=46, sigmaY=9) * 60 for _ in range(2)]
def frame(t):
    q = .92 * sm((t - C['dawn'][0]) / (C['dawn'][1] - C['dawn'][0])); sx, sy = 560., 1112 - 122 * q; im = LIN * (1 - q) * .95 + (DAY * (1 - SKY) + DS * SKY) * q; d = np.hypot(XI - sx, YI - sy)
    p = sm((t - C['porch']) / .18); im = im * (1 - .55 * WINS * (1 - p)) + (WINS * f32([.10, .52, 1.1]) * .9 + LAMP * f32([.5, 1.6, 2.4]) + (LIN * 6 + .004) * PORCH * f32([.25, .75, 1.2]) * .55) * p * (1 - .55 * q)
    a = int(30 + t * 26); f = (cv2.resize(fog[0][:, a:a + BW // 4], (BW, bh)) + 1.4)[..., None]; im = im + farw * np.exp(-((YI - 1200) / 70) ** 2)[..., None] * f * (f32([.0045, .004, .0035]) * (1 - q) + f32([.016, .034, .055]) * q)
    im = im + np.exp(-(d / (150 + 330 * q)) ** 1.15)[..., None] * f32([.05, .32, .92]) * (SKY * .85 + .15) * q * (1.15 - .7 * np.clip((sy - YI) / 420, 0, 1)[..., None]); ray = np.exp(-((XI - sx) / 480) ** 2)[..., None]; im = im * (1 + (1 - SKY) * f32([.08, .36, .75]) * ray * q * .5) + tops * ray * f32([.05, .17, .32]) * q
    di = np.clip((33 - d) / 5, 0, 1)[..., None] * SKY * min(1, q * 5); im = im * (1 - di) + f32([1.1, 2.5, 3.6]) * di; im = im + cv2.resize(cv2.GaussianBlur(cv2.resize(di, (BW // 8, bh // 8), interpolation=cv2.INTER_AREA), (0, 0), 6), (BW, bh))[..., None] * f32([.16, .85, 1.7])
    b = sm((t - C['brake'][0]) / .14) * (1 - sm((t - C['brake'][1]) / .5)) * (1 - .5 * q); im = im + (lens * (.25 + 1.6 * rib) * f32([.03, .05, 1.7]) + (LIN * 26 + .003) * RED * f32([.04, .06, 1.0])) * b
    return finish(im, t, T, C, None, gain=1.55 - .22 * q, push=(.04, .055), cy=.526, near0=.55, drift=8, shade=.6, dy=30)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
