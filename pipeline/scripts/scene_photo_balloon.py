#!/usr/bin/env python3
"""Good for It: a red balloon with a promise on it tugs at its string, slips off the fence and goes; others follow. scene_photo_balloon.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('red_balloon.png'); bh = LIN.shape[0]; u8 = (LIN ** (1 / 2.2) * 255).astype(np.uint8)
bm = np.zeros((bh, BW), np.uint8); cv2.ellipse(bm, (int(355 * R), int(1125 * R)), (int(84 * R), int(94 * R)), 0, 0, 360, 255, -1); cv2.fillPoly(bm, [np.int32(np.array([(275, 1140), (437, 1140), (400, 1262), (330, 1262)]) * R)], 255); BG8 = u8.copy()
for y in range(int(1020 * R), int(1236 * R)): BG8[y] = np.stack([np.interp(np.arange(BW), np.where(bm[y] == 0)[0], cv2.GaussianBlur(u8[y][None], (1, 1), 0)[0][bm[y] == 0, c]) for c in range(3)], -1)
yb = int(1236 * R); xs0, xs1, off = int(325 * R), int(412 * R), int(125 * R); BG8[yb:int(1262 * R), xs0:xs1] = u8[yb:int(1262 * R), xs0 + off:xs1 + off]         # the tree line, from right next to it
sm_ = np.zeros((bh, BW), np.uint8); SX = [(1238, 372), (1300, 379), (1400, 397), (1500, 411), (1600, 425), (1650, 433), (1716, 440)]; cv2.polylines(sm_, [np.int32([(x * R, y * R) for y, x in SX])], False, 255, 9); sm_[:int(1262 * R)] = 0; BG8 = cv2.inpaint(BG8, sm_, 4, cv2.INPAINT_TELEA)
n = rng.normal(0, 1.1, BG8.shape); BG = np.clip((BG8 + n * (bm > 0)[..., None]) / 255, 0, 1).astype(f32) ** 2.2
x0, y0, x1, y1 = 266, 1026, 444, 1252; pts = [(355, 1039), (330, 1042), (306, 1055), (289, 1077), (281, 1104), (281, 1131), (290, 1160), (306, 1187), (327, 1210), (347, 1224), (364, 1229), (364, 1242), (380, 1242), (377, 1229), (393, 1212), (411, 1184), (424, 1154), (430, 1124), (428, 1096), (417, 1068), (399, 1050), (378, 1041)]
AL = shape916(pts, R, bh, .8); a0, b0, a1, b1 = [int(v * R) for v in (x0, y0, x1, y1)]; S3 = 3; SP = cv2.resize(LIN[b0:b1, a0:a1], None, fx=S3, fy=S3, interpolation=cv2.INTER_CUBIC); SA = cv2.resize(AL[b0:b1, a0:a1], None, fx=S3, fy=S3, interpolation=cv2.INTER_CUBIC)
wr = Image.new('L', (SP.shape[1], SP.shape[0]), 0); d_ = ImageDraw.Draw(wr); fz = ImageFont.truetype('/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrechorus-mediumitalic.otf', int(58 * R * S3 / 2.1 * 1.0)); kx, ky = (355 - x0) * R * S3, (1118 - y0) * R * S3
for i, s in enumerate(['I’ll call', 'you soon']): d_.text((kx, ky + (i - .5) * 34 * R * S3), s, font=fz, fill=255, anchor='mm', stroke_width=2, stroke_fill=255)
wa = np.asarray(wr.rotate(5, center=(kx, ky))).astype(f32)[..., None] / 255; SP = SP * (1 - wa * .86) + wa * .86 * (.35 + .65 * np.clip(L_(SP) * 5, 0, 1)) * f32([.80, .90, .95]); KN = ((371 - x0) * R * S3, (1240 - y0) * R * S3)
def balloon(im, x, y, z, ang, tint=None):            # knot at x, y (picture pixels)
    M = cv2.getRotationMatrix2D(KN, ang, z / S3); M[0, 2] += x * R - KN[0]; M[1, 2] += y * R - KN[1]; r = 270 * z * R + 8; X0, Y0, X1, Y1 = max(int(x * R - r), 0), max(int(y * R - r), 0), min(int(x * R + r), BW), min(int(y * R + r), bh)
    if X1 <= X0 or Y1 <= Y0: return
    M[0, 2] -= X0; M[1, 2] -= Y0; s = SP if z > .5 else cv2.GaussianBlur(SP, (0, 0), 1.0 / z); a = SA if z > .5 else cv2.GaussianBlur(SA, (0, 0), 1.0 / z); fl = cv2.INTER_AREA if z < .5 else cv2.INTER_LINEAR; al = cv2.warpAffine(a, M, (X1 - X0, Y1 - Y0), flags=fl)[..., None]; c = cv2.warpAffine(s, M, (X1 - X0, Y1 - Y0), flags=fl); c = L_(c) * 3.2 * tint if tint is not None else c; im[Y0:Y1, X0:X1] = im[Y0:Y1, X0:X1] * (1 - al) + c * al
def string(im, P, w=2.4, k=1.0): lay = np.zeros((bh, BW), np.uint8); cv2.polylines(lay, [np.int32(np.array(P) * R * 16)], False, 255, max(1, int(round(w))), cv2.LINE_AA, 4); a = lay.astype(f32)[..., None] / 255 * k; im[:] = im * (1 - a) + f32([.62, .72, .80]) * a
TIE = (440, 1716); TX, TY = 371 - 440, 1240 - 1716; q = np.random.default_rng(6); OTH = [(C['slip'] + 2.0 + i * .62, q.uniform(120, 1080), .13 + .16 * q.random(), q.uniform(28, 46), q.uniform(6, 26), q.uniform(0, 6), [f32([.55, .35, .05]), f32([.05, .55, .95]), f32([.10, .06, .70]), f32([.35, .60, .10]), f32([.75, .70, .72])][i % 5]) for i in range(9)]
sky = np.clip((1262 - YI) / 40, 0, 1)[..., None]; up = np.clip(1 - YI / 1240, 0, 1)[..., None]; STARS = [(q.uniform(0, 1152), q.uniform(20, 800), q.uniform(.5, 1.3), q.uniform(0, 1)) for _ in range(70)]
def frame(t):
    s = C['slip']; im = BG.copy(); d0, d1 = C['dusk']; k = sm((t - d0) / (d1 - d0))
    for t0, x, z, v, dx, p, col in OTH:
        if t > t0: u = t - t0; yy = 1262 - v * u - 1.2 * u * u + 20 * z; a = im.copy(); xx = x + dx * u + 6 * np.sin(u * 1.2 + p); string(a, [(xx + 3 * np.sin(j * .9 + t * 2) * j / 6, yy + j * 90 * z) for j in range(7)], 1, .55); balloon(a, xx, yy, z, 5 * np.sin(u + p), col); m = np.clip((1246 - YI) / 6, 0, 1)[..., None]; im = im * (1 - m) + a * m
    if t < s: g = np.exp(-((t - .55) / .28) ** 2) * 1.0 + np.exp(-((t - 2.3) / .35) ** 2) * 1.3 + np.exp(-((t - 4.2) / .5) ** 2) * 1.6 + .6 * sm((t - s + .8) / .8); an = np.radians(2.0 * np.sin(t * 1.5) + 11 * g); x, y = TIE[0] + TX * np.cos(an) - TY * np.sin(an), TIE[1] + TX * np.sin(an) + TY * np.cos(an) - 9 * min(g, 1); sag = 16 * (1 - min(1, abs(g))) * np.sin(t * 1.5); P = [(x + (TIE[0] - x) * j / 12 + sag * np.sin(np.pi * j / 12), y + (TIE[1] - y) * j / 12) for j in range(13)]; ro = -np.degrees(an) * .9
    else:
        u = t - s; an = np.radians(2.0 * np.sin(s * 1.5) + 11 * .6); bx, by = TIE[0] + TX * np.cos(an) - TY * np.sin(an), TIE[1] + TX * np.sin(an) + TY * np.cos(an) - 5; x, y = bx + 9 * u + 1.9 * u ** 2 + 13 * np.sin(u * 1.3), by - 52 * u - 6.5 * u ** 2 * sm(u / 1.5); l = sm(u / 1.0); P = [(x + (TIE[0] - bx) * (j / 12) * (1 - l) + l * (j / 12) ** 1.2 * 26 * np.sin(j * .55 - t * 2.6), y + (472 - 25 * l) * (j / 12)) for j in range(13)]; ro = -np.degrees(an) * .9 * (1 - sm(u / 2)) + 4 * np.sin(u * 1.3)
    z = 1.0 if t < s else 1 - .030 * (t - s); a = im.copy(); string(a, P, 2.6); im = a; balloon(im, x, y, z, ro); im[:] = np.where((YI > 1712)[..., None], BG, im) if t < s else im
    im = im * (1 - k * (f32([.30, .52, .58]) * up + .38)); im = im + k * sky * (np.exp(-((YI - 1235) / 120) ** 2)[..., None] * f32([.02, .10, .26]))
    if k > .4:
        lay = np.zeros((bh, BW), np.uint8)
        for sx, sy, r, p in STARS: cv2.circle(lay, (int(sx * R * 8), int(sy * R * 8)), int(r * 8), int(200 * np.clip((k - .4 - p * .4) * 4, 0, 1) * (.8 + .2 * np.sin(t * 3 + p * 20))), -1, cv2.LINE_AA, 3)
        im = im + lay.astype(f32)[..., None] / 255 * .5
    im = im * (1 - .36 * up); return finish(im, t, T, C, None, gain=.98, push=(.02, .03), cy=.526, near0=.62, drift=6, shade=1.0, dy=0)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
