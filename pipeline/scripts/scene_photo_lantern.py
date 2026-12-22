#!/usr/bin/env python3
"""Light One, Let It Go: one paper lantern outside a rainy window, then another, then a hundred, till the sky catches. scene_photo_lantern.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('lantern_window.png'); bh = LIN.shape[0]; q = np.random.default_rng(12)
GL = np.maximum(shape916([(287, 508), (1160, 392), (1160, 1500), (1072, 1866), (286, 1692)], R, bh, 1.6), shape916([(285, 352), (1160, 208), (1160, 322), (284, 450)], R, bh, 1.6)); FR = 1 - GL
u8 = (LIN ** (1 / 2.2) * 255).astype(np.uint8); m = np.zeros((bh, BW), np.uint8); cv2.ellipse(m, (int(710 * R), int(1000 * R)), (int(40 * R), int(46 * R)), 0, 0, 360, 255, -1); BG = (cv2.inpaint(u8, m, 9, cv2.INPAINT_TELEA).astype(f32) / 255) ** 2.2
gl0 = np.exp(-(((XI - 710) / 150) ** 2 + ((YI - 1000) / 130) ** 2))[..., None]; BG = BG * (1 - .35 * gl0 * f32([0, .3, 1]))
drops = np.clip((L_(LIN) - cv2.GaussianBlur(L_(LIN)[..., 0], (0, 0), 7)[..., None]) * 14, 0, 1) * GL * (1 - gl0)
def lantern(n=200):                        # paper lantern, lit from the flame at the bottom
    y, x = np.mgrid[0:n, 0:n].astype(f32) / n; v = (y - .06) / .86; vv = np.clip(v, 0, 1); hw = .40 * np.sqrt(np.clip(1 - ((vv - .40) / .62) ** 2, 0, 1)) * (1 - .10 * vv) * np.where(vv < .4, np.clip(1 - ((.4 - vv) / .42) ** 3.2, 0, 1) ** .5, 1); d = np.abs(x - .5) / np.maximum(hw, 1e-3); a = np.clip((1 - d) * 14, 0, 1) * (v > 0) * (v < .985)
    rib = 1 - .16 * np.exp(-((np.abs(x - .5) / np.maximum(hw, 1e-3) - .52) / .05) ** 2) - .10 * np.exp(-((x - .5) / .012) ** 2); sh = (.30 + 1.15 * np.exp(-((vv - .92) / .40) ** 2)) * (1 - .35 * d ** 2) * rib; fl = np.exp(-(((x - .5) / .075) ** 2 + ((vv - .93) / .075) ** 2))
    return (f32([.10, .46, 1.35]) * sh[..., None] + f32([.7, 1.6, 2.2]) * fl[..., None]) * a[..., None], a
SP, SA = lantern(); SM = {z: (cv2.resize(SP, (z, z), interpolation=cv2.INTER_AREA), cv2.resize(SA, (z, z), interpolation=cv2.INTER_AREA)[..., None]) for z in range(4, 200)}
MAIN = [(0, 742, 985, 52), (1.8, 726, 1000, 60), (3.7, 690, 1040, 78), (7.6, 600, 1130, 122), (11.4, 560, 1100, 142), (16.1, 520, 1010, 150)]; key_ = lambda t: [np.interp(t, [k[0] for k in MAIN], [k[i] for k in MAIN]) for i in (1, 2, 3)]
MANY = []
for i in range(150): z = 4 + 78 * q.random() ** 3.2; t0 = C['more'][0] + .1 if i == 0 else C['more'][1] + 3.2 * q.random() ** 1.1; MANY.append((t0, z, 330 + 800 * q.random(), 1170 + 1.3 * z + 60 * q.random(), (26 + 1.25 * z) * q.uniform(.9, 1.5), q.uniform(0, 6.28), q.uniform(.6, 1.1)))
MANY[0] = (C['more'][0] + .05, 74, 905, 1150, 34, 1., 1.); MANY.sort(key=lambda l: l[1])
RUN = [(330 + 780 * q.random(), 560 + 500 * q.random(), q.uniform(0, 14), q.uniform(50, 150), q.uniform(4, 7.5)) for _ in range(26)]
def put(im, x, y, z, k):                   # x, y in picture pixels; z size
    z = int(np.clip(z * R, 4, 199)); s, a = SM[z]; X0, Y0 = int(x * R - z / 2), int(y * R - z / 2); x0, y0, x1, y1 = max(X0, 0), max(Y0, 0), min(X0 + z, BW), min(Y0 + z, bh)
    if x1 > x0 and y1 > y0: A_ = a[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] * k; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - A_ * .9) + s[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] * k
def frame(t):
    warm = sm((t - C['sky'][0] + 1.2) / (C['sky'][1] - C['sky'][0] + 1.2)); out = BG * 1.0; hz = np.exp(-((YI - 1080) / 330) ** 2)[..., None]; out = out * (1 + warm * f32([.5, 1.8, 3.6]) * (.4 + hz)) + warm * hz * f32([.006, .020, .050]); g = np.zeros((bh // 8 + 1, BW // 8 + 1), f32); ls = []
    for t0, z, x, y, v, p, w in MANY:
        if t < t0: continue
        u = t - t0; ls.append((x + 16 * np.sin(u * w + p) + 8 * u, y - v * u * (1 + .05 * u), z, sm(u / .7) * (.86 + .14 * np.sin(t * 3 * w + p))))
    x, y, z = key_(t); ls.append((x + 7 * np.sin(t * 1.1), y + 5 * np.sin(t * .8 + 1), z, .93 + .07 * np.sin(t * 5.1)))
    for x, y, z, k in ls: put(out, x, y, z, k); cv2.circle(g, (int(x * R / 8), int((y + z * .15) * R / 8)), max(1, int(z * R / 26)), float(k), -1) if 0 < y * R / 8 < g.shape[0] else None
    b = cv2.resize(cv2.GaussianBlur(g, (0, 0), 3) * 1.1 + cv2.GaussianBlur(g, (0, 0), 12) * 3.2, (BW, bh))[..., None]; out = out + b * f32([.020, .10, .27]) * (.55 + .0 * warm); out = out + drops * (b * f32([.05, .22, .5]) + warm * f32([.02, .07, .15]))
    for x, y, p, v, s in RUN:              # drops that let go and slide down the glass
        yy = y + max(0, ((t + p) % 7.0) - 1.2) ** 1.6 * v * .55
        if yy < 1650: cx, cy, r_ = int((x + 3 * np.sin(yy * .05)) * R), int(yy * R), int(s * R) + 2; bx = out[max(cy - r_ * 5, 0):cy, cx - 1:cx + 1]; bx *= 1.25; pt = out[cy - r_:cy + r_, cx - r_:cx + r_]; yy_, xx_ = np.mgrid[-1:1:pt.shape[0] * 1j, -1:1:pt.shape[1] * 1j]; a = np.clip((1 - np.hypot(xx_, yy_)) * 3, 0, 1)[..., None].astype(f32); src = out[cy - r_ - 30:cy + r_ - 30, cx - r_:cx + r_][::-1]; pt[:] = pt * (1 - a) + (src[:pt.shape[0]] * 1.5 + f32([.02, .018, .015]) * (yy_ < -.2)[..., None]) * a
    k = .10 + .12 * sm(t / 7) + 1.0 * warm; fr = LIN * (1 + k * f32([2.2, 8.5, 18.]) * spill_f) + 0; im = out * GL + fr * FR
    return finish(im, t, T, C, None, gain=2.05, push=(.05, .04), cy=.526, near0=.4, drift=9, shade=.35, dy=6)
spill_f = np.clip(1.25 - np.abs(XI - 700) / 900, .2, 1)[..., None]
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
