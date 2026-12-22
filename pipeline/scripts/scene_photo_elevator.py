#!/usr/bin/env python3
"""Floor of Shadows, photo version: he's a blurred reflection in the elevator doors; floors go by; the doors open on oncology."""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); P = plate('elevator.jpg'); x0, xs_, x1, y0, y1 = [int(round(v * K)) for v in (194, 725, 1262, 455, 2296)]; dw, dh = x1 - x0, y1 - y0
# his reflection in brushed steel: soft, smeared up and down, a little of the metal's own grain on top
s = 1.02 * K; cx, ey = 728 * K, 1330 * K; M = f32([[-s, 0, cx + 535 * s], [0, s, ey - 446 * s]]); f = cv2.warpAffine(FACE, M, (BW, BH), borderMode=cv2.BORDER_REPLICATE).astype(f32) / 255; m = cv2.warpAffine(MATTE, M, (BW, BH)).astype(f32) / 255; m[int(ey + 640 * s):] = 0
f = f ** 2.2; smear = lambda a: cv2.GaussianBlur(cv2.GaussianBlur(a, (0, 0), sigmaX=4.2, sigmaY=11), (0, 0), sigmaX=.8, sigmaY=5); f = smear(f * m[..., None]); m = smear(m); m = m * (1 - np.clip((YI - 1700) / 330, 0, 1)); base = cv2.GaussianBlur(P, (0, 0), 26); grain = np.clip(P / (cv2.GaussianBlur(P, (0, 0), 7) + .004), .5, 1.9)
refl = (L_(f) * f32([1.02, 1.0, .98]) * .75 + f * .35) * .62 * grain; DOOR = P * (1 - m[..., None] * .80) + refl * .80
gapx = np.exp(-((X - xs_) / 2.2) ** 2)[..., None]; din = np.zeros((BH, BW, 1), f32); din[y0:y1, x0:x1] = 1; leak = (np.exp(-((X - xs_) / 26) ** 2) * .5 + np.exp(-((X - xs_) / 110) ** 2) * .22)[..., None] * din
# the hallway behind the doors, out of focus
hw, hh = 900, 1500; hl = np.zeros((hh, hw, 3), f32); vx, vy = 450, 690
def quad(pts, c): cv2.fillPoly(hl, [np.int32(np.array(pts) * 8)], c, cv2.LINE_AA, 3)
pr = lambda x, y, z: (vx + x / z, vy + y / z); Wd, Ce, Fl = 520, -760, 830; Z = lambda a, b, n: 1 / np.linspace(1 / a, 1 / b, n)
vy = 800; Ce, Fl = -900, 760; quad([(0, 0), (hw, 0), (hw, hh), (0, hh)], (.20, .22, .22)); quad([pr(-Wd, Ce, .5), pr(Wd, Ce, .5), pr(Wd, Ce, 12), pr(-Wd, Ce, 12)], (.17, .19, .19)); quad([pr(-Wd, Fl, .5), pr(Wd, Fl, .5), pr(Wd, Fl, 12), pr(-Wd, Fl, 12)], (.085, .11, .12))
for sg in (-1, 1): quad([pr(sg * Wd, Ce, .5), pr(sg * Wd, Fl, .5), pr(sg * Wd, Fl, 12), pr(sg * Wd, Ce, 12)], (.21, .25, .25) if sg < 0 else (.15, .185, .19)); quad([pr(sg * Wd, 330, .5), pr(sg * Wd, Fl, .5), pr(sg * Wd, Fl, 12), pr(sg * Wd, 330, 12)], (.13, .155, .15)); quad([pr(sg * (Wd - 14), 150, .5), pr(sg * (Wd - 14), 205, .5), pr(sg * (Wd - 14), 205, 12), pr(sg * (Wd - 14), 150, 12)], (.07, .11, .16))
for z in (1.15, 1.9, 3.1, 5.0, 7.6):
    for sg in (-1, 1):
        if (sg, z) in ((-1, 1.9), (1, 5.0)): cl_ = (.60, .74, .80)       # an open doorway with light coming out
        else: cl_ = (.055, .085, .125)
        quad([pr(sg * Wd, -470, z), pr(sg * Wd, Fl, z), pr(sg * Wd, Fl, z * 1.24), pr(sg * Wd, -470, z * 1.24)], cl_)
    if z != 3.1: quad([pr(-210, Ce, z * .9), pr(210, Ce, z * .9), pr(210, Ce, z * 1.22), pr(-210, Ce, z * 1.22)], (2.6, 2.7, 2.55))
quad([pr(-Wd, Ce, 12), pr(Wd, Ce, 12), pr(Wd, Fl, 12), pr(-Wd, Fl, 12)], (.9, 1.0, 1.0))
fy = int(vy + Fl / 12); refl_ = hl[max(0, 2 * fy - hh):fy][::-1].copy(); refl_ = cv2.GaussianBlur(refl_, (0, 0), sigmaX=16, sigmaY=46); m_ = np.zeros((hh, hw), np.uint8); cv2.fillPoly(m_, [np.int32([pr(-Wd, Fl, .5), pr(Wd, Fl, .5), pr(Wd, Fl, 12), pr(-Wd, Fl, 12)])], 255); m_ = m_[fy:fy + len(refl_), :, None].astype(f32) / 255; hl[fy:fy + len(refl_)] += refl_ * m_ * .42      # polished floor
yy_, xx_ = np.mgrid[0:hh, 0:hw].astype(f32); hl *= (.62 + .55 * np.exp(-((xx_ - vx) / 330) ** 2 - ((yy_ - vy) / 620) ** 2))[..., None]; hl = cv2.GaussianBlur(hl, (0, 0), 12) * .72 + cv2.GaussianBlur(hl, (0, 0), 48) * .36
sg_ = Image.new('RGB', (620, 170), (24, 62, 104)); d = ImageDraw.Draw(sg_); d.text((310, 85), 'ONCOLOGY', font=font(94), fill=(236, 242, 246), anchor='mm'); sg_ = (np.asarray(sg_)[..., ::-1].astype(f32) / 255) ** 2.2 * .95; sg_ = cv2.resize(sg_, (430, 118), interpolation=cv2.INTER_AREA); SY = 596; a_ = np.zeros((hh, hw, 1), f32); b_ = np.zeros((hh, hw, 3), f32); a_[SY:SY + 118, 235:665] = 1; b_[SY:SY + 118, 235:665] = sg_
a_[330:SY, 268:272] = a_[330:SY, 628:632] = 1; b_[330:SY, 268:272] = b_[330:SY, 628:632] = .05; a_ = cv2.GaussianBlur(a_, (0, 0), 2.1)[..., None]; hl = hl * (1 - a_) + cv2.GaussianBlur(b_, (0, 0), 2.1); HALL = cv2.resize(hl, (dw, dh), interpolation=cv2.INTER_LINEAR) * (1 + .05 * cv2.GaussianBlur(rng.normal(0, 1, (dh, dw)).astype(f32), (0, 0), 1.2)[..., None])
BT = [1388, 1325, 1260, 1196]
def frame(t):
    fl = C['floors']; n = sum(t >= x for x in fl); o = sm((t - C['open']) / 1.9); im = P.copy(); DR = DOOR.copy(); br = 0
    for x in fl[1:]:                   # light from each floor slides past the gap between the doors
        q = (t - x + .75) / 1.5
        if 0 < q < 1: yy = y1 + 200 - (dh + 400) * (1 - q); b = np.exp(-((Y - yy) / 210) ** 2)[..., None] * np.sin(np.pi * q); DR += b * (gapx * 1.6 * din + leak * .85) * f32([.95, 1.0, 1.0])
    z = sm((t - C['zap']) / .1) * (1 - sm((t - C['zap'] - 1.9) / .5)); fk = 1 - z * .30 * (.5 - .5 * np.cos(2 * np.pi * 1.6 * (t - C['zap']))) ** 1.5          # slow and soft on purpose: never more than 3 flashes a second (photosensitive viewers). The light dips on "a current runs right through me"
    if o < 1:
        im[y0:y1, x0:x1] = DR[y0:y1, x0:x1]
    if o > 0:
        sh = int(round(o * (dw / 2) * .985)); R = HALL * (.75 + .45 * o); w1 = xs_ - x0; w2 = x1 - xs_; R = R.copy()
        e = np.exp(-np.minimum(np.abs(np.arange(dw) - (w1 - sh)), np.abs(np.arange(dw) - (w1 + sh))) / 16)[None, :, None]; R *= 1 - .45 * e
        if sh < w1: R[:, :w1 - sh] = DR[y0:y1, x0 + sh:xs_]; R[:, dw - (w2 - sh):] = DR[y0:y1, xs_:x1 - sh] if sh < w2 else R[:, dw - (w2 - sh):]
        im[y0:y1, x0:x1] = R; g = np.exp(-np.hypot((XI - 728) / 760, (YI - 2300) / 520) ** 2)[..., None] * np.clip((YI - 2290) / 40, 0, 1)[..., None]; side = (np.clip((XI - 1262) / 190, 0, 1) * (XI > 1262) * (1 - np.clip((XI - 1262) / 193, 0, 1) * .7) + (XI < 194) * (.3 + .7 * np.clip(XI / 194, 0, 1)))[..., None]; im = im * (1 + o * (g * 2.6 + side * .55))
    k = 1376 * K; ly = BT[min(max(n, 1), 4) - 1] * K; d_ = np.hypot(X - k, (Y - ly) * .8); im += (np.exp(-(d_ / 7.5) ** 4) * 1.5 + np.exp(-(d_ / 26) ** 1.5) * .35)[..., None] * f32([.10, .48, 1.0])
    sway = 1.1 * np.sin(t * 23) * np.sin(t * 5.1) * (1 - o); return finish(im * (.92 * fk) * (1 - .10 * o), t, T, C, (f"▲ {n}" if t < fl[3] else '4', '#ffb347'), gain=1.22, push=(.05, .03), drift=0, shade=.75, dy=sway)
sys.exit(run(frame, C, sys.argv))
