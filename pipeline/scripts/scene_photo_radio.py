#!/usr/bin/env python3
"""Beautiful Anyway: a gray kitchen; the old radio comes on, color spreads out from it and the sun gets in. scene_photo_radio.py CFG.json"""
import sys, json
import scipy.io.wavfile as wf
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('old_radio.png'); bh = LIN.shape[0]; sr, au = wf.read(C['audio']); au = np.abs(au.astype(f32) / 32768).mean(1); env = np.convolve(au, np.ones(1600) / 1600, 'same')[::800]; env = np.clip(env / np.percentile(env, 92), 0, 1.3)
DIAL = np.clip((1 - (((XI - 607) / 103) ** 2 + ((YI - 1235) / 125) ** 2)) * 14, 0, 1)[..., None]; CLOTH = shape916([(192, 1106), (528, 1088), (500, 1140), (478, 1200), (470, 1270), (492, 1335), (508, 1374), (194, 1406)], R, bh, 3); GLASS = shape916([(872, 1322), (1068, 1322), (1052, 1540), (884, 1540)], R, bh, 5)
WINDOW = shape916([(930, 0), (1152, 0), (1152, 1246), (930, 1228)], R, bh, 2); wall = shape916([(0, 0), (765, 0), (765, 1022), (20, 1005), (0, 1100)], R, bh, 10); count = np.clip((YI - 1400) / 120, 0, 1)[..., None]
u8 = (LIN ** (1 / 2.2) * 255).astype(np.uint8); nm = np.zeros((bh, BW), np.uint8); cv2.line(nm, (int(503 * R), int(1243 * R)), (int(708 * R), int(1225 * R)), 255, 9, cv2.LINE_AA); CLEAN = (cv2.inpaint(u8, nm, 7, cv2.INPAINT_TELEA).astype(f32) / 255) ** 2.2
rr = np.hypot((XI - 607) / 1.0, (YI - 1235) / 1.1); GRAY = L_(LIN) * f32([1.12, 1.0, .92]) * .62; q = np.random.default_rng(8); DUST = [(q.uniform(0, 1050), q.uniform(300, 1500), q.uniform(-9, 9), q.uniform(5, 18), q.uniform(.8, 2.0), q.uniform(0, 6.28)) for _ in range(90)]
beam = sum(np.exp(-((XI + (YI - 200) * 1.25 - c) / w) ** 2) for c, w in ((1050, 90), (1330, 110), (1620, 120)))[..., None] * wall
def frame(t):
    o = sm((t - C['on']) / .25); e = float(np.interp(t * sr / 800, np.arange(len(env)), env)) * o; c0, c1 = C['color']; w = (t - c0) / (c1 - c0); mix = np.clip((w * 1750 - rr) / 330 + .0, 0, 1) if w > 0 else rr * 0; mix = (mix * mix * (3 - 2 * mix))[..., None]
    a = np.radians(-5 + 38 * (1 - sm((t + .3) / 1.0)) + 7 * np.sin(t * .7) * o + 2.0 * e); col = LIN.copy(); lay = np.zeros((bh, BW), np.uint8); cx, cy = 607, 1235; dx, dy = 98 * np.cos(a), 118 * np.sin(a); cv2.line(lay, (int((cx - dx) * R * 16), int((cy - dy) * R * 16)), (int((cx + dx) * R * 16), int((cy + dy) * R * 16)), 255, 3, cv2.LINE_AA, 4); nd = lay.astype(f32)[..., None] / 255
    col = col * (1 - DIAL) + CLEAN * DIAL; col = col * (1 - nd * .75) + nd * f32([.02, .10, .22]) * .75; g = L_(col) * f32([1.12, 1.0, .92]) * .62; s0, s1 = C['sun']; k = sm((t - s0) / (s1 - s0)); im = g * (1 - mix) + col * f32([.86, 1.0, 1.10]) * 1.08 * mix
    fl = o * (.80 + .30 * e); im = im + DIAL * (CLEAN * f32([.18, .62, 1.15]) * .85 + f32([.01, .08, .20])) * fl * (1 - nd * .6); im = im + (1 - DIAL) * spill(LIN.shape[:2], 607, 1235, 175, R) * (LIN * 2.2 + .006) * f32([.25, .85, 1.6]) * fl * .62
    if o > 0: x0, y0, x1, y1 = [int(v * R) for v in (180, 1080, 540, 1415)]; M = f32([[1, 0, .7 * e * np.sin(t * 210)], [0, 1, .6 * e * np.cos(t * 187)]]); m = CLOTH[y0:y1, x0:x1]; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - m) + cv2.warpAffine(im[y0:y1, x0:x1], M, (x1 - x0, y1 - y0), borderMode=cv2.BORDER_REPLICATE) * m * (1 + .10 * e)
    im = im * (1 + k * WINDOW * f32([-.45, .02, .30])) + k * (beam * (LIN * 5.5 + .004) * f32([.30, .85, 1.5]) * (.93 + .07 * np.sin(t * 1.3)) + count * LIN * f32([.1, .45, .85]) * np.clip((XI - 250) / 700, 0, 1)[..., None] + GLASS * LIN * f32([.5, 2.2, 4.5]))
    if k > 0:
        lay = np.zeros((bh, BW), np.uint8)
        for x, y, vx, vy, z, p in DUST: X_, Y_ = (x + vx * t + 14 * np.sin(t * .6 + p)) * R, (300 + (y - 300 - vy * t) % 1200) * R; cv2.circle(lay, (int(X_ * 8), int(Y_ * 8)), int(z * 8), int(120 + 110 * np.sin(t * 1.1 + p)), -1, cv2.LINE_AA, 3)
        im = im + (cv2.GaussianBlur(lay, (0, 0), 1.0).astype(f32) / 255)[..., None] * (.10 + beam) * f32([.10, .28, .45]) * k
    return finish(im, t, T, C, None, gain=1.30, push=(.035, .045), cy=.526, near0=.45, drift=6, shade=.8, dy=10)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
