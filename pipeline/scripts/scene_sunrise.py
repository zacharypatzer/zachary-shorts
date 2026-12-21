#!/usr/bin/env python3
"""The Sunrise Kind Short: it's night; each text from next door lifts the sun a little higher behind him. scene_sunrise.py CFG.json"""
import sys, json
from scene_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); rng = np.random.default_rng(4)
bg, _ = split(A + '/out/The_Sunrise_Kind_Facebook_Vertical.jpg')
a0, a1 = 236, 900; t0, b0 = cv2.GaussianBlur(bg[a0 - 14:a0].mean(0)[None], (0, 0), 9)[0], cv2.GaussianBlur(bg[a1:a1 + 14].mean(0)[None], (0, 0), 9)[0]; k = np.linspace(0, 1, a1 - a0)[:, None, None]; bg[a0:a1] = t0 * (1 - k) + b0 * k; bg = bg.astype(f32)
HZ = 1420; sky = np.clip((HZ - YG) / 30, 0, 1)[..., None] * np.clip((XG - 300) / 60, 0, 1)[..., None]
stars = np.zeros((H, W), np.uint8)
for _ in range(150): cv2.circle(stars, (int(rng.uniform(300, W) * 8), int(rng.random() * 1250 * 8)), int((.7 + rng.random() ** 3 * 1.8) * 8), int(80 + 150 * rng.random()), -1, cv2.LINE_AA, 3)
stars = stars[..., None].astype(f32) / 255 * sky; night = lum(bg) * f32([.50, .30, .19]) * .72 + sky * f32([26, 12, 5]) + stars * f32([225, 215, 205])
day = bg * f32([.82, .98, 1.10])
def frame(t):
    q = sum(g * sm((t - s) / 1.6) for s, g in C['rise']); sx, sy = 858, HZ + 90 - 330 * q; d = np.hypot(XG - sx, YG - sy)
    im = night * (1 - q) + day * q; gl = np.exp(-(d / (240 + 420 * q)) ** 1.3)[..., None] * (.25 + .95 * q) * (.35 + .65 * sky) * min(1, q * 5); im = im + gl * f32([34, 104, 205]) * .62
    disc = np.clip((78 - d) / 2.5, 0, 1)[..., None] * np.clip((HZ - YG) / 5, 0, 1)[..., None]; im = im * (1 - disc) + f32([150 + 85 * q, 226 + 26 * q, 255]) * disc
    im = zoom(im, 1.03 + .05 * t / T, 540, 1420); f, m = place(1.0 + .05 * t / T, 500, 1330)
    side = np.clip((XG - 270) / 560, 0, 1)[..., None]; f = cool(f, .92) * (1 - q) + warm(f, .72 + .42 * side) * q + f * side ** 2 * f32([.10, .30, .55]) * q * .5; im = im * (1 - m) + f * m
    im *= 1 - SHADE; c = [c for c in C['cards'] if c['at'] <= t][-1]
    if c.get('from'):                  # a text message: the sung words sit in a chat bubble
        p = sm((t - c['at']) / .22); g = .90 + .10 * p; y1 = 276 + sum(int(r['z'] * 1.08) + 6 for r in c['rows']); im = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)); d_ = ImageDraw.Draw(im); w_ = 510 * g; col = (214, 124, 30)
        d_.rounded_rectangle([540 - w_, 262, 540 + w_, 262 + (y1 - 236) * g], 54, fill=col); yb = 262 + (y1 - 236) * g; d_.polygon([(540 - w_ + 70, yb - 6), (540 - w_ + 30, yb + 46), (540 - w_ + 150, yb - 6)], fill=col); im = np.asarray(im).astype(f32)
    return words(im, t, C)
sys.exit(run(frame, C, sys.argv))
