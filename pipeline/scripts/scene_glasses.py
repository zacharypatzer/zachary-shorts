#!/usr/bin/env python3
"""People Rebuild Short: glasses left folded on the kitchen table. Shadows of people stand around, the phone rings, then the light warms. scene_glasses.py CFG.json"""
import sys, json
from scene_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); rng = np.random.default_rng(9); BW_, BH_ = 1188, 2112
L = np.fromfile(C['layers'], np.float32).reshape(4, BH_, BW_, 3)[..., ::-1].copy()
for i in range(4):                     # take out stray bright pixels, keep the grain of the wood
    m = cv2.medianBlur(L[i], 5); d = np.abs(L[i] - m).max(2, keepdims=True); L[i] = np.where(d > .16 * m.max(2, keepdims=True) + .008, m, L[i])
for cx, cy, rx, ry in ((196, 1462, 58, 60), (588, 1361, 34, 28), (695, 1285, 150, 70)):      # leftover render specks on the wood
    x0, y0, x1, y1 = cx - rx, cy - ry, cx + rx, cy + ry; yy, xx = np.mgrid[y0:y1, x0:x1]; k = np.clip(1.6 - 1.6 * np.hypot((xx - cx) / rx, (yy - cy) / ry), 0, 1)[..., None].astype(f32)
    for i in range(4): q = L[i][y0:y1, x0:x1]; o = cv2.GaussianBlur(cv2.morphologyEx(cv2.GaussianBlur(q, (0, 0), 1.2), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))), (0, 0), 2); hot_ = np.clip((q.max(2, keepdims=True) / (o.max(2, keepdims=True) + 1e-4) - 1.12) / .2, 0, 1); q[:] = q * (1 - k * hot_) + o * 1.06 * k * hot_
SUN, AMB, PHO, LMP = L; SC = 4         # shadows are drawn on the table in cm, then seen through the same camera
cam, at = np.array([0, 21., 28.]), np.array([.5, 0, -6.6]); fw = at - cam; fw /= np.linalg.norm(fw); rt = np.cross(fw, [0, 1, 0]); rt /= np.linalg.norm(rt); up = np.cross(rt, fw)
def proj(x, z): p = np.array([x, 0, z]) - cam; k = p @ fw; return (p @ rt / k / .298 + 1) * BW_ / 2, BH_ / 2 - (p @ up / k / .298) * BW_ / 2
TB = [(-40, -90), (40, -90), (18, 14), (-18, 14)]; S0 = 60; MAPW, MAPH = 120 * SC, 130 * SC
HM = cv2.getPerspectiveTransform(f32([[(x + 60) * SC, (z + 100) * SC] for x, z in TB]), f32([proj(x, z) for x, z in TB]))
def shadows(t):
    m = np.zeros((MAPH, MAPW), np.uint8); dr = np.array([.84, .54]); nr = np.array([-dr[1], dr[0]])
    for t0, ex, ez, wd, far, sw, lv in C['people']:      # arrives at t0, head ends at (ex, ez) on the table, walks off at lv
        a = sm((t - t0) / 1.3); out = sm((t - lv) / 1.5); q = a * (1 - out)
        if q <= 0: continue
        e = np.array([ex, ez]) + nr * (sw * np.sin(t * 1.1 + ex) + (1 - a) * 11 - out * 17) - dr * ((1 - a) * 9 + out * 9); p = e - dr * far; k = int(255 * min(1, q * 1.7))
        pts = np.array([p + nr * wd * .72, e - dr * wd * 2.2 + nr * wd * .62, e - dr * wd * 1.15 + nr * wd * .56, e - dr * wd * .85 + nr * wd * .22, e - dr * wd * .5 + nr * wd * .19, e - dr * wd * .5 - nr * wd * .19, e - dr * wd * .85 - nr * wd * .22, e - dr * wd * 1.15 - nr * wd * .56, e - dr * wd * 2.2 - nr * wd * .62, p - nr * wd * .72])
        n = np.zeros_like(m); cv2.fillPoly(n, [np.int32((pts + [60, 100]) * SC * 16)], k, cv2.LINE_AA, 4); h = (e + [60, 100]) * SC; cv2.ellipse(n, (int(h[0] * 16), int(h[1] * 16)), (int(wd * .46 * SC * 16), int(wd * .33 * SC * 16)), np.degrees(np.arctan2(dr[1], dr[0])), 0, 360, k, -1, cv2.LINE_AA, 4); m = np.maximum(m, n)
    y = np.linspace(0, 1, MAPH, dtype=f32)[:, None]; m = m.astype(f32) / 255; m = cv2.GaussianBlur(m, (0, 0), .62 * SC)
    w = np.zeros((MAPH, MAPW), f32); u0 = -26 + 13 * min(1, t / 7) + 3 * max(0, t - 7) / 8                      # the patch of window light creeps across the table
    for k in range(3):
        for j in range(3): a0, b0 = u0 + k * 15.5, -40 + j * 24; q = np.array([[a0, b0], [a0 + 14.3, b0], [a0 + 14.3, b0 + 22.4], [a0, b0 + 22.4]]); q = np.stack([q[:, 0] + q[:, 1] * .42, q[:, 1] * .94 + q[:, 0] * .10], 1); cv2.fillPoly(w, [np.int32((q + [60, 100]) * SC * 16)], 1., cv2.LINE_AA, 4)
    w = cv2.GaussianBlur(w, (0, 0), .55 * SC); return cv2.warpPerspective(np.clip(.14 + 1.0 * w, 0, 1.1) * (1 - .93 * m), HM, (BW_, BH_), borderMode=cv2.BORDER_REPLICATE)[..., None]
def frame(t):
    r0, r1 = C['ring']; on = sm((t - r0) / .12); buzz = .62 + .38 * (np.sin((t - r0) * 2 * np.pi / .62) > -.2) if t < r1 else 1; call = sm((t - r1) / .5); warm_ = sm((t - r1 - .1) / 2.2); room = .85 - .38 * on * (1 - warm_)
    im = SUN * shadows(t) * (2.25 * room * (1 - .15 * warm_) + .9 * warm_) + AMB * (.36 * room + .03) + PHO * on * (buzz * (1 - call) + .20 * call) * 1.75 + LMP * warm_ * 1.05
    im = 255 * np.clip(1 - np.exp(-im * 1.75), 0, 1) ** (1 / 2.12); g_ = im @ f32([.11, .59, .30]); im = im + (im - g_[..., None]) * .12
    z = .912 + .060 * t / T; cx, cy = 594 + 10 * t / T, 1190; M = f32([[z, 0, 545 - cx * z], [0, z, 1075 - cy * z]]); M[0, 2] = min(0, max(W - BW_ * z, M[0, 2])); M[1, 2] = min(0, max(H - BH_ * z, M[1, 2])); im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC)
    im = im * (1 - SHADE * .9) * (1 - .30 * np.clip(np.hypot((XG - 540) / 900, (YG - 1040) / 1250) - .5, 0, 1))[..., None]
    return words(im + rng.normal(0, 1.0, (H, W, 1)).astype(f32), t, C)
sys.exit(run(frame, C, sys.argv))
