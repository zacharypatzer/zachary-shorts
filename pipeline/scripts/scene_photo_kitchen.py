#!/usr/bin/env python3
"""Who You Stay For, photo version: a dark kitchen, car headlights cross the kids' drawings, then the lamp comes on."""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); P = plate('night_kitchen.jpg'); L = L_(P)[..., 0]
ill = cv2.GaussianBlur(L, (0, 0), 55) * .7 + cv2.GaussianBlur(L, (0, 0), 160) * .3; REF = np.clip(P / (ill[..., None] + .0045), 0, 5.5); g = cv2.GaussianBlur(REF, (0, 0), 1.4); REF = np.where(ill[..., None] < .006, g, REF)     # the room with the lamp's light divided out
lamp = poly([(1318, 1404), (1455, 1404), (1455, 1655), (1245, 1618)], 2.0)[..., None]; base_ = poly([(1330, 1640), (1455, 1650), (1455, 1825), (1320, 1800), (1305, 1720)], 3)[..., None]; REF = REF * (1 - lamp * .55 - base_ * .45)
win = poly([(500, 790), (1225, 790), (1225, 1335), (500, 1340)], 3)[..., None]; moon = (.30 + .9 * np.exp(-((XI - 860) / 520) ** 2 - ((YI - 1500) / 620) ** 2) + .55 * np.clip(1 - XI / 420, 0, 1) * np.exp(-((YI - 1300) / 700) ** 2))[..., None]
NIGHT = (L_(REF) * f32([1.22, .92, .70]) * .92 + REF * f32([.10, .10, .09])) * moon * .046 * (1 - .4 * win) + win * (f32([.0135, .0078, .0045]) * (1.3 - (YI - 790) / 700)[..., None] + L_(cv2.GaussianBlur(REF, (0, 0), 3)) * f32([.012, .009, .007]))
glow = np.exp(-(np.hypot(XI - 1390, YI - 1530) / 300) ** 1.6)[..., None]; far = np.exp(-(np.hypot(XI - 1390, (YI - 1600) * .9) / 1150) ** 2)[..., None]; LIT = P * f32([1.12, 1.04, 1.0]) * (1.55 + 2.3 * (1 - glow) * far) + REF * f32([.30, .55, .84]) * .020 * far
fr = poly([(0, 630), (350, 660), (410, 800), (410, 2230), (0, 2350)], 6)
def frame(t):
    on = C['lamp']; q = sm((t - on) / .16); fl = 1 + .32 * max(0, 1 - abs(t - on - .20) / .22) - .35 * max(0, 1 - abs(t - on - .10) / .05); im = NIGHT * (1 - q) + LIT * q * fl
    for t0, du, a in C['cars']:        # headlights through the window: a bright slanted patch slides over the room
        u = (t - t0) / du
        if 0 < u < 1: c = 1500 - 2050 * u; e = np.sin(np.pi * u) ** .6 * a * (1 - q * .8); xx = XI + (YI - 1300) * .22; b = 1 / (1 + np.exp(-(xx - c + 210) / 26)) * (1 - 1 / (1 + np.exp(-(xx - c - 210) / 26))) * (.25 + .75 / (1 + np.exp(-(YI - 760) / 40))) / (1 + np.exp((YI - 1960) / 70)); bar = 1 - .72 * np.exp(-((xx - c) / 15) ** 2); im += REF * (b * bar * e * (.45 + .75 * fr))[..., None] * (1 - win) * f32([.090, .118, .135])
    return finish(im, t, T, C, gain=1.42, push=(.035, .035), drift=9, shade=.55)
sys.exit(run(frame, C, sys.argv))
