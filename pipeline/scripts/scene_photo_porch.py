#!/usr/bin/env python3
"""The Sunrise Kind, photo version: two chairs on a porch before dawn; the neighbour's light comes on, a phone glows on the blanket, each text lifts the sun. scene_photo_porch.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('porch_dawn.png'); bh = LIN.shape[0]
g8 = LIN ** (1 / 2.2) * 255; B, G, Rr = g8[..., 0], g8[..., 1], g8[..., 2]
sky = ((B - Rr > 12) & (YI < 760) | (YI > 640) & (YI < 872) & (g8.max(2) > 74)) & (XI > 172); sky = cv2.morphologyEx(sky.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lb, stt, _ = cv2.connectedComponentsWithStats(sky); sky = (lb == 1 + stt[1:, 4].argmax()).astype(np.uint8); sky = cv2.morphologyEx(sky, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)); sky = cv2.dilate(sky, np.ones((3, 3), np.uint8)); up = cv2.dilate(sky, np.ones((9, 9), np.uint8)) * (YI < 640); sky = np.maximum(sky, up).astype(np.uint8); SKY = cv2.GaussianBlur(sky.astype(f32), (0, 0), 1.3)[..., None]
hz = 868.; e = np.clip((hz - YI) / 868, 0, 1)[..., None]; low = np.exp(-e * 868 / 170); det = np.clip(LIN / (cv2.GaussianBlur(LIN, (0, 0), 30) + .01), .5, 1.6)
DAYSKY = (f32([.74, .47, .17]) * (1 - low) + f32([.20, .56, 1.22]) * low) * det * (.72 + .28 * e ** .4)
base = np.minimum(LIN, .5); farw = np.clip((1190 - YI) / 260, 0, 1)[..., None] * (1 - SKY); DAY = base ** .80 * f32([1.75, 2.2, 2.45]) + farw * f32([.055, .075, .10]) * np.exp(-((YI - 905) / 120) ** 2)[..., None]
lampm = np.exp(-(((XI - 232) / 190) ** 2 + ((YI - 500) / 330) ** 2))[..., None]; tube = np.exp(-(((XI - 233) / 24) ** 2 + ((YI - 500) / 34) ** 2))[..., None]
WIN = [((610, 1044), 5, 6), ((806, 1060), 5, 6), ((330, 1008), 5, 4)]
def win(p, w, h): m = np.zeros((bh, BW), f32); c = np.array(p) * R; cv2.rectangle(m, (int(c[0] - w), int(c[1] - h)), (int(c[0] + w), int(c[1] + h)), 1., -1); m[:, int(c[0])] *= .35; return (cv2.GaussianBlur(m, (0, 0), 1.5) * f32([.22, .80, 1.5])[:, None, None] + cv2.GaussianBlur(m, (0, 0), 20) * f32([.35, 1.9, 4.4])[:, None, None]).transpose(1, 2, 0)
WIN = [win(*w) for w in WIN]
px, py = 372., 1545.; pd = np.hypot((XI - px), (YI - py) * 1.05); PH = (1 / (1 + (pd / 120) ** 2.4))[..., None] * np.clip((YI - 1130) / 90, 0, 1)[..., None]; PH = PH * np.clip((690 - XI) / 120, 0, 1)[..., None]
lum0 = L_(LIN); tops = np.clip((lum0 - cv2.GaussianBlur(lum0[..., 0], (0, 0), 16)[..., None]) * 7, 0, 1) * np.clip((YI - 1150) / 60, 0, 1)[..., None]
def frame(t):
    q = sum(a * sm((t - s) / 2.0) for s, a in C['rise']); sx, sy = 640., 915 - 158 * q; im = LIN * (1 - q) + (LIN * (1 - SKY) * 0 + DAY * (1 - SKY) + DAYSKY * SKY) * q
    im = im - LIN * lampm * (1 - SKY) * (.45 * q) - LIN * tube * .75 * q; d = np.hypot(XI - sx, YI - sy); pre = .25 + .75 * q
    gl = np.exp(-(d / (150 + 330 * q)) ** 1.15)[..., None]; im = im + gl * f32([.05, .34, .95]) * (SKY * .85 + .15) * q * (1.25 - .75 * np.clip((sy - YI) / 420, 0, 1)[..., None])
    ray = np.exp(-((XI - sx) / 520) ** 2)[..., None]; im = im * (1 + (1 - SKY) * f32([.10, .42, .85]) * ray * q * .55) + tops * ray * f32([.05, .17, .32]) * q
    disc = np.clip((33 - d) / 5, 0, 1)[..., None] * SKY * min(1, q * 6); im = im * (1 - disc) + f32([1.1, 2.5, 3.6]) * disc; im = im + cv2.resize(cv2.GaussianBlur(cv2.resize(disc, (BW // 8, bh // 8), interpolation=cv2.INTER_AREA), (0, 0), 6), (BW, bh))[..., None] * f32([.16, .85, 1.7])
    for m, s in zip(WIN, C['windows']): im = im + m * sm((t - s) / .28) * (1 - .55 * q)
    p = sum(sm((t - s) / .25) * (1 - .72 * sm((t - s - 2.6) / 1.4)) for s in C['phone']); im = im + (LIN * 9 + .012) * PH * f32([1.45, 1.08, .78]) * p * (1 - .45 * q)
    im = im + smoke((bh, BW), 655 * R, 1194 * R, t, 330, 30, 2, 62) * (f32([.050, .055, .062]) * (1 - q) + f32([.10, .19, .30]) * q)
    return finish(im, t, T, C, None, gain=1.42 - .12 * q, push=(.035, .045), cy=.526, near0=.55, drift=7, shade=.7, dy=-112)
_w = words
def words2(im, t, C, top=None):           # sung words that are a text message sit in a message bubble
    c = [c for c in C['cards'] if c['at'] <= t][-1]
    if c.get('from'):
        p = sm((t - c['at']) / .22); g = .90 + .10 * p; y1 = 276 + sum(int(r['z'] * 1.08) + 6 for r in c['rows']); im = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)); d_ = ImageDraw.Draw(im); w_ = 510 * g; col = (214, 124, 30); yb = 262 + (y1 - 236) * g
        d_.rounded_rectangle([540 - w_, 262, 540 + w_, yb], 54, fill=col); d_.polygon([(540 - w_ + 70, yb - 6), (540 - w_ + 30, yb + 46), (540 - w_ + 150, yb - 6)], fill=col); im = np.asarray(im).astype(f32)
    return _w(im, t, C, top)
import photo_kit; photo_kit.words = words2
sys.exit(run(frame, C, sys.argv))
