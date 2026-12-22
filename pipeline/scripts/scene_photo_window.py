#!/usr/bin/env python3
"""Lion's Heart, photo version: a visitor's chair, a whole night in the window, headlights arriving, the nurse in the hallway, then sunrise."""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); P = plate('visitor_chair.jpg'); L = L_(P)
GL = poly([(152, 524), (1020, 566), (1020, 1372), (960, 1382), (938, 1412), (166, 1428)], 1.2); cup = poly([(262, 1384), (324, 1384), (318, 1476), (272, 1476)], 1.2); GL = GL * (1 - cup)
sat = P[..., 0] / (P.sum(2) + 1e-4); sky = GL * np.clip((sat - .60) / .10, 0, 1) * np.clip((1185 - YI) / 40, 0, 1); sky = np.maximum(cv2.GaussianBlur(sky, (0, 0), 1.2), GL * np.clip((1120 - YI) / 20, 0, 1))[..., None]; GL = GL[..., None]; h = np.clip((1165 - YI) / 620, 0, 1)[..., None]
cl = cv2.GaussianBlur(np.random.default_rng(4).normal(0, 1, (BH, BW + 500)).astype(f32), (0, 0), sigmaX=95, sigmaY=9) * 60 + cv2.GaussianBlur(np.random.default_rng(6).normal(0, 1, (BH, BW + 500)).astype(f32), (0, 0), sigmaX=34, sigmaY=4) * 13; cl = np.clip(cl * .55 + .12, 0, 1)
stars = np.zeros((BH, BW), np.uint8); r = np.random.default_rng(8)
for _ in range(75): cv2.circle(stars, (int(r.uniform(160, 1010) * K * 8), int(r.uniform(540, 1060) * K * 8)), int((.5 + r.random() ** 3 * 1.2) * 8), int(60 + 150 * r.random()), -1, cv2.LINE_AA, 3)
stars = stars[..., None].astype(f32) / 255 * sky; mix = lambda a, b, u: f32(a) * (1 - u) + f32(b) * u
warmth = np.clip((P[..., 2:3] - P[..., 0:1]) / (L + 1e-4), 0, 1); hall = np.exp(-(np.hypot((XI - 1455) / 520, (YI - 1950) / 760)) ** 1.6)[..., None] * (1 - GL)
cu = poly([(0, 455), (148, 470), (166, 1490), (0, 1492)], 2)[..., None]; pat = poly([(470, 1660), (1010, 1700), (1200, 2230), (650, 2330), (430, 2100)], 34)[..., None] * .8 + poly([(860, 1390), (1320, 1400), (1290, 1760), (860, 1660)], 26)[..., None] * .55 + poly([(60, 2020), (430, 2060), (640, 2520), (120, 2560)], 40)[..., None] * .85
GR = np.clip(L / (cv2.GaussianBlur(L[..., 0], (0, 0), 70)[..., None] + .003), 0, 5)
def frame(t):
    a, b = C['dawn']; q = sm((t - a + 1.0) / (b - a + 1.0)); s = np.clip((t - a) / (b - a), 0, 1); s = s * s * (3 - 2 * s); eve = 1 - sm(t / 2.6); k = .62 + .38 * eve
    top_ = mix([.120, .040, .012], [.55, .33, .20], s); bot = mix([.135, .055, .030], [.16, .42, 1.05], s) + f32([.03, .05, .16]) * eve; S = f32(bot)[None, None] * (1 - h ** .72) + top_[None, None] * h ** .72; S = S * (.55 + .45 * max(eve, q)); c = cl[:, int(t * 7):int(t * 7) + BW][..., None] * np.clip(1.25 - h, 0, 1); S = S * (1 - c * .35) + c * mix([.10, .05, .03], [.34, .48, 1.15], s) * (.35 + .9 * s)
    sx, sy = 640, 1190 - 46 * s; d = np.hypot(XI - sx, YI - sy)[..., None]; S += (np.exp(-(d / 330) ** 1.3) * .75 * s + np.exp(-(d / 44) ** 4) * 2.6 * s) * f32([.30, .72, 1.25]); S = S + stars * (1 - q) * (1 - eve) * .5 * (.75 + .25 * np.sin(XI * .7 + t * 5)[..., None])
    im = P * (k * .92) * (1 - q * .55); town = GL * (1 - sky); im = im * (1 - sky) + S * sky; im += town * L * f32([.35, .62, 1.0]) * 3.0 * s
    im += (L * f32([.55, .80, 1.05]) * 1.7 * q + L * f32([.30, .72, 1.30]) * 3.4 * s * (.35 + pat)) * (1 - GL) + GR * pat * f32([.028, .078, .150]) * s * (1 - GL) + cu * L * f32([.4, .8, 1.3]) * 2.6 * s
    for t0, du, yo in C['cars']:       # a car pulls up on the street below
        u = (t - t0) / du
        if 0 < u < 1.25:
            v = min(1, u) ** 1.5; x, y = 552 - 26 * v, 1310 + 78 * v + yo; o = min(1, u * 6) * (1 - sm((u - 1.02) / .2))
            for dx in (-1, 1): e = np.hypot(XI - x - dx * (4 + 9 * v), YI - y); im += ((np.exp(-(e / (3.2 + 4.5 * v)) ** 3) * 2.4 + np.exp(-(e / (18 + 34 * v)) ** 1.3) * .22) * o)[..., None] * f32([.75, .92, 1.0]) * GL
    n0, n1 = C['nurse']; o = sm((t - n0) / .8) * (1 - sm((t - n1) / 1.0)); u = (t - n0) / (n1 - n0 + .6); px = 1560 - 330 * min(max(u, 0), 1); shp = np.exp(-(np.abs(XI - px - (YI - 1900) * .10) / 62) ** 3) * np.clip((YI - 900) / 120, 0, 1) * np.clip((2330 - YI) / 160, 0, 1) + np.exp(-np.hypot((XI - px + 100) / 46, (YI - 850) / 58) ** 4)      # hallway light opens up and a shadow goes by
    im += hall * L * f32([.22, .72, 1.25]) * 5.5 * o * (1 - .88 * np.clip(shp, 0, 1)[..., None]) + hall * f32([.0025, .010, .018]) * o * (1 - .88 * np.clip(shp, 0, 1)[..., None])
    mins = 20 * 60 + 600 * min(1, max(0, t / C['six_at'])); mins = int(mins // 5 * 5) % 1440; hh_, mm = divmod(mins, 60)
    return finish(im, t, T, C, (f"{(hh_ - 1) % 12 + 1}:{mm:02d} {'PM' if hh_ >= 12 else 'AM'}", '#bfd9ff' if s < .5 else C['accent']), gain=1.55, push=(.045, .03), drift=5, shade=.6)
sys.exit(run(frame, C, sys.argv))
