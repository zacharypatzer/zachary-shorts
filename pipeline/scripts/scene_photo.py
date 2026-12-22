#!/usr/bin/env python3
"""A photo-real still brought to life: moving window light, shadows of people, a ringing phone, a slow camera push with depth. scene_photo.py CFG.json
First used for People Rebuild (glasses on the table). Points in the config are in the photo's own pixels at width 1455."""
import sys, json
from scene_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); rng = np.random.default_rng(9)
P = cv2.imread(A + '/' + C['photo']); BW = 1240; K = BW / 1455; BH = int(round(P.shape[0] * BW / P.shape[1])); P = cv2.resize(P, (BW, BH), interpolation=cv2.INTER_AREA).astype(f32); LIN = (P / 255) ** 2.2
HZ, FC, CH, CX = C['horizon'], C['focal'], C['cam_h'], 727.5; X, Y = np.meshgrid(np.arange(BW, dtype=f32), np.arange(BH, dtype=f32)); XI, YI = X / K, Y / K
proj = lambda x, z: ((CX + FC * x / z) * K, (HZ + FC * CH / z) * K)
(ex0, ey0), (ex1, ey1) = C['table_edge']; TAB = cv2.GaussianBlur(np.clip((YI - (ey0 + (ey1 - ey0) * (XI - ex0) / (ex1 - ex0))) / 14, 0, 1), (0, 0), 3)
SC = 5; MX, MZ = 90, 130; MW, MH = 2 * MX * SC, MZ * SC; to = lambda p: np.stack([(np.asarray(p)[..., 0] + MX) * SC, (MZ - np.asarray(p)[..., 1]) * SC], -1)
TB = [(-60, 120), (60, 120), (12, 17), (-12, 17)]; HM = cv2.getPerspectiveTransform(f32(to(TB)), f32([proj(*q) for q in TB])); dr = np.array([.80, -.60]); nr = np.array([.60, .80])
def light(t):                          # 0..1 window light on the table, with people's shadows in it
    m = np.zeros((MH, MW), np.uint8)
    for t0, ex, ez, wd, far, sw, lv in C['people']:
        a = sm((t - t0) / 1.3); out = sm((t - lv) / 1.5); q = a * (1 - out)
        if q <= 0: continue
        e = np.array([ex, ez]) + nr * (sw * np.sin(t * 1.1 + ex) + (1 - a) * 12 - out * 18) - dr * ((1 - a) * 9 + out * 9); p = e - dr * far; k = int(255 * min(1, q * 1.7)); n = np.zeros_like(m)
        pts = np.array([p + nr * wd * .72, e - dr * wd * 2.2 + nr * wd * .62, e - dr * wd * 1.15 + nr * wd * .56, e - dr * wd * .85 + nr * wd * .22, e - dr * wd * .5 + nr * wd * .19, e - dr * wd * .5 - nr * wd * .19, e - dr * wd * .85 - nr * wd * .22, e - dr * wd * 1.15 - nr * wd * .56, e - dr * wd * 2.2 - nr * wd * .62, p - nr * wd * .72])
        cv2.fillPoly(n, [np.int32(to(pts) * 16)], k, cv2.LINE_AA, 4); h = to(e); cv2.ellipse(n, (int(h[0] * 16), int(h[1] * 16)), (int(wd * .46 * SC * 16), int(wd * .33 * SC * 16)), np.degrees(np.arctan2(-dr[1], dr[0])), 0, 360, k, -1, cv2.LINE_AA, 4); m = np.maximum(m, n)
    m = cv2.GaussianBlur(m.astype(f32) / 255, (0, 0), .75 * SC); w = np.zeros((MH, MW), f32); u0 = C['patch'][0] + C['patch'][1] * t
    for i in range(2):
        for j in range(3): a0, b0 = u0 + i * 17.5, 14 + j * 25; q = np.array([[a0, b0], [a0 + 16.2, b0], [a0 + 16.2, b0 + 23.4], [a0, b0 + 23.4]]); q = np.stack([q[:, 0] - (q[:, 1] - 36) * .55, q[:, 1]], 1); cv2.fillPoly(w, [np.int32(to(q) * 16)], 1., cv2.LINE_AA, 4)
    w = cv2.GaussianBlur(w, (0, 0), 1.0 * SC); return [cv2.warpPerspective(q, HM, (BW, BH), borderMode=cv2.BORDER_REPLICATE)[..., None] * TAB[..., None] for q in (w, m)]
# ---- the phone screen
SW, SH = 360, 740; scr = Image.new('RGB', (SW * 2, SH * 2)); d = ImageDraw.Draw(scr)
for y in range(SH * 2): u = y / SH / 2; d.line([0, y, SW * 2, y], fill=(int(30 + 34 * u), int(46 + 30 * u), int(86 + 22 * u)))
bf = lambda z: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', z)
d.ellipse([250, 210, 470, 430], fill=(150, 162, 186)); d.ellipse([318, 262, 402, 346], fill=(214, 222, 236)); d.pieslice([282, 350, 438, 506], 180, 360, fill=(214, 222, 236)); d.text((360, 520), C.get('caller', 'Incoming call'), font=bf(58), fill=(244, 247, 252), anchor='mm'); d.text((360, 594), 'mobile', font=bf(38), fill=(176, 188, 210), anchor='mm')
for x, c_, r_ in ((180, (236, 58, 50), 135), (540, (48, 200, 92), 0)):
    d.ellipse([x - 82, 1150, x + 82, 1314], fill=c_); g = Image.new('RGBA', (120, 120), (0, 0, 0, 0)); e_ = ImageDraw.Draw(g); e_.arc([22, 22, 142, 142], 160, 290, fill=(255, 255, 255, 255), width=20); g = g.rotate(-45 + r_, resample=Image.BICUBIC); scr.paste(g, (x - 60, 1172), g)
S = (np.asarray(scr.resize((SW, SH), Image.LANCZOS))[..., ::-1].astype(f32) / 255) ** 2.2; al = np.zeros((SH, SW), np.uint8); r = 44; cv2.rectangle(al, (r, 0), (SW - r, SH), 255, -1); cv2.rectangle(al, (0, r), (SW, SH - r), 255, -1); [cv2.circle(al, q, r, 255, -1, cv2.LINE_AA) for q in ((r, r), (SW - r, r), (r, SH - r), (SW - r, SH - r))]
QH = cv2.getPerspectiveTransform(f32([[0, SH], [SW, SH], [0, 0], [SW, 0]]), f32(C['screen']) * K); SCR = cv2.GaussianBlur(cv2.warpPerspective(S, QH, (BW, BH), flags=cv2.INTER_AREA), (0, 0), 2.3); SA = cv2.GaussianBlur(cv2.warpPerspective(al, QH, (BW, BH), flags=cv2.INTER_AREA).astype(f32) / 255, (0, 0), 1.7)[..., None]
q = f32(C['screen']).mean(0); GLOW = (np.exp(-((XI - q[0]) / 520) ** 2 - ((YI - q[1] - 60) / 330) ** 2) * (.25 + .75 * TAB))[..., None] * f32([1.0, .74, .55])
DU = [(rng.uniform(0, BW), rng.uniform(560, 1700), rng.uniform(4, 15), rng.uniform(.7, 1.9), rng.random() * 6.28) for _ in range(46)]; SHD = SHADE * .85
def frame(t):
    w, m = light(t); r0, r1 = C['ring']; on = sm((t - r0) / .10); buzz = .60 + .40 * (np.sin((t - r0) * 2 * np.pi / .62) > -.2) if t < r1 else 1; call = sm((t - r1) / .5); wm = sm((t - r1 - .1) / 2.0); room = 1 - .46 * on * (1 - wm)
    amb = LIN * f32([1.02, .98, .95]) * (.80 * room + .20 * wm); sun = LIN * f32([.62, .98, 1.30]) * (1.38 * room + .62 * wm); im = amb * (1 - m * .56) + sun * (w * .92 + .10) * (1 - m * .96)
    win = np.exp(-((XI - 60) / 190) ** 2 - ((YI - 130) / 230) ** 2)[..., None]; im += LIN * win * f32([.5, .9, 1.2]) * (.25 + .9 * wm) * (1 - TAB[..., None])
    p = on * (buzz * (1 - call) + .34 * call); im += LIN * GLOW * p * 2.6; im = im * (1 - SA * on * .9) + SCR * SA * p * 1.25
    for x, y, v, r_, ph in DU:         # dust in the light
        xx, yy = (x + 16 * np.sin(t * .6 + ph) + v * t) % BW, (y - v * .5 * t); k = float(w[int(yy) % BH, int(xx) % BW, 0] * (1 - m[int(yy) % BH, int(xx) % BW, 0]));
        if k > .1: cv2.circle(im, (int(xx * 8), int(yy * 8)), int(r_ * 8), tuple(float(c) for c in im[int(yy) % BH, int(xx) % BW] + f32([.05, .09, .12]) * k * (.5 + .5 * np.sin(t * 1.7 + ph))), -1, cv2.LINE_AA, 3)
    im = im * (1 + .18 * im) / (1 + im * .55) * 1.28; im = 255 * np.clip(im, 0, 1) ** (1 / 2.2)
    u = t / T; near = np.clip((YS - .27) / .73, 0, 1); z = (W / BW) * (1.012 + .028 * u + (.050 * u + .004) * near); xs = (XG - 540) / z + BW / 2 + (6 - 12 * u) * (1 - near); ys = (YG - 1010) / z + BH * .526; im = cv2.remap(im, xs.astype(f32), ys.astype(f32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    im = im * (1 - SHD) + rng.normal(0, 2.1, (H, W, 1)).astype(f32) * (.6 + .4 * np.sin(np.pi * np.clip(im[..., 1:2] / 255, 0, 1))); return words(im, t, C)
YS = YG / H
sys.exit(run(frame, C, sys.argv))
