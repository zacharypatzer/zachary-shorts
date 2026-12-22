#!/usr/bin/env python3
"""My Word Won't Die: the window screen like a cage, focus pulls between the wire and four lawn chairs that show up one by one. scene_photo_zoo.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('lawn_chairs_screen.png'); bh = LIN.shape[0]
GL = shape916([(38, 672), (1147, 700), (1086, 1770), (92, 1895)], R, bh, 2.0); g8 = (LIN ** (1 / 2.2) * 255).astype(np.uint8); k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)); cl = cv2.morphologyEx(g8, cv2.MORPH_CLOSE, k); cl = cv2.GaussianBlur(cl, (0, 0), 1.6); LAWN = (cl.astype(f32) / 255) ** 2.2
LAWN = LAWN * GL + LIN * (1 - GL)
_n = 46; hq = cv2.getPerspectiveTransform(f32([[0, 0], [_n, 0], [_n, _n * 1.08], [0, _n * 1.08]]), f32(np.array([(38, 672), (1147, 700), (1086, 1770), (92, 1895)]) * R)); hi = np.linalg.inv(hq); w_ = hi[2, 0] * X + hi[2, 1] * Y + hi[2, 2]; gu = (hi[0, 0] * X + hi[0, 1] * Y + hi[0, 2]) / w_ + .035 * np.sin(Y / 61) ; gv = (hi[1, 0] * X + hi[1, 1] * Y + hi[1, 2]) / w_ + .035 * np.sin(X / 73)
wire = lambda u, v: np.clip((.085 - np.abs(u - np.round(u))) / .035, 0, 1) * (.86 + .14 * np.sin(np.pi * (v + np.round(u)))); a_, b_ = wire(gu, gv), wire(gv, gu + 1); lit = np.clip((.030 - np.abs(gu - np.round(gu) - .030)) / .02, 0, 1) * a_ * .8 + np.clip((.030 - np.abs(gv - np.round(gv) + .030)) / .02, 0, 1) * b_; WIRE = np.maximum(a_, b_)[..., None].astype(f32) * GL; LIT = lit[..., None].astype(f32) * GL      # fine wire of the screen, over the same window
fill = cv2.GaussianBlur(cv2.inpaint(cv2.resize(cl, (BW // 4, bh // 4)), (cv2.resize(shape916([(80, 1255), (1075, 1255), (1075, 1610), (80, 1610)], R, bh, .5)[..., 0], (BW // 4, bh // 4)) > .3).astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA), (0, 0), 6); FILL = (cv2.resize(fill, (BW, bh), interpolation=cv2.INTER_CUBIC).astype(f32) / 255) ** 2.2
CH = [shape916(p, R, bh, 9) for p in ([(80, 1250), (356, 1250), (372, 1610), (60, 1610)], [(358, 1250), (603, 1250), (603, 1610), (345, 1610)], [(605, 1250), (826, 1250), (838, 1610), (590, 1610)], [(828, 1250), (1080, 1250), (1080, 1610), (800, 1610)])]
big = lambda a, s: cv2.resize(cv2.GaussianBlur(cv2.resize(a, (BW // 3, bh // 3), interpolation=cv2.INTER_AREA), (0, 0), s / 3), (BW, bh), interpolation=cv2.INTER_LINEAR)
ns = [cv2.GaussianBlur(rng.normal(0, 1, (bh // 4, BW // 2)).astype(f32), (0, 0), s) * s * 3.5 for s in (30, 12)]; tree = np.clip((980 - YI) / 60, 0, 1) * GL[..., 0]; lawn = np.clip((YI - 960) / 60, 0, 1) * GL[..., 0]
def frame(t):
    f = np.interp(t, *zip(*C['focus'])); f = float(f * f * (3 - 2 * f)); o = int(20 + t * 13); a = cv2.resize(ns[0][:, o:o + BW // 4], (BW, bh)); b = cv2.resize(ns[1][:, o // 2:o // 2 + BW // 4], (BW, bh)); L = cv2.remap(LAWN, (X + tree * (3.2 * np.sin(t * 1.4 + a) + 1.2 * np.sin(t * 3.7 + b * 2))).astype(f32), (Y + tree * 1.6 * np.sin(t * 1.9 + a)).astype(f32), cv2.INTER_LINEAR)
    for m, s in zip(CH, C['chairs']):
        q = sm((t - s) / .28)
        if q < 1: L = L * (1 - m * (1 - q)) + FILL * m * (1 - q)
    sun = 1 + .16 * np.sin(t * .75 + .6) + .16 * sm((t - 10) / 2.5); L = L * (1 + lawn * np.clip(a * .22 + b * .10, -.35, .3))[..., None] * (sun * f32([.97, 1.0, 1.03])) ** GL
    b = np.asarray(b); L_s = L
    if f > .02: L = L * (1 - min(1, f * 4)) + big(L, 1.5 + 15 * f) * min(1, f * 4)
    mb = (1 - f) * 5.; M, H_ = (WIRE, LIT) if mb < .3 else (cv2.GaussianBlur(WIRE[..., 0], (0, 0), mb)[..., None], cv2.GaussianBlur(LIT[..., 0], (0, 0), mb)[..., None]); im = L * (1 - M * .93) + H_ * f32([.050, .062, .060]); k = 1 - sm(f / .22)
    if k > 0: im = im * (1 - k) + (LIN * (1 + lawn * np.clip(a * .22 + b * .10, -.35, .3))[..., None] * sun) * k
    im = im * GL + LIN * (1 - GL)
    im = im + (1 - GL) * big(L * GL, 60) * f32([.05, .06, .06]) * .9; return finish(im, t, T, C, None, gain=1.12, push=(.03, .05), cy=.526, near0=.4, drift=9, shade=.25, dy=0)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
