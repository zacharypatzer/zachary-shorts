#!/usr/bin/env python3
"""I See You: a sleeping street at 3 AM, house windows light up one by one and shine on the wet road. scene_photo_street.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('dark_street.png'); bh = LIN.shape[0]; q = np.random.default_rng(5)
WIN = [[(20, 1113), (72, 1113), (72, 1180), (21, 1180)], [(933, 1271), (1034, 1273), (1034, 1388), (933, 1384)], [(401, 951), (412, 945), (412, 982), (401, 988)], [(228, 1098), (242, 1092), (242, 1134), (229, 1141)], [(1141, 988), (1152, 987), (1152, 1018), (1141, 1018)], [(501, 900), (512, 893), (512, 930), (502, 936)], [(352, 972), (370, 964), (370, 1000), (352, 1008)], [(1140, 1291), (1152, 1291), (1152, 1386), (1140, 1386)],
    [(530, 886), (545, 882), (545, 916), (530, 920)], [(152, 1112), (177, 1112), (177, 1156), (152, 1156)], [(275, 1072), (290, 1067), (290, 1114), (276, 1121)], [(284, 985), (311, 981), (311, 1020), (284, 1022)], [(940, 1062), (948, 1060), (948, 1092), (940, 1094)], [(452, 922), (462, 918), (462, 950), (452, 955)], [(1042, 1274), (1072, 1274), (1072, 1352), (1042, 1352)]]
lg = L_(LIN)[..., 0]; LG = L_(LIN); loc = cv2.GaussianBlur(lg, (0, 0), 5); rel = np.clip(lg / (loc + .0015), .35, 1.9)[..., None]; road = shape916([(690, 800), (820, 800), (770, 960), (745, 1100), (700, 1300), (560, 1700), (420, 2048), (0, 2048), (0, 1735), (420, 1180), (640, 950)], R, bh, 14); ROWS = []
for i, p in enumerate(WIN):
    a = np.array(p, float); x, y = a.mean(0); w, h = np.ptp(a[:, 0]), np.ptp(a[:, 1]); m = shape916(p, R, bh, .8); tint = [f32([.10, .52, 1.25]), f32([.18, .62, 1.2]), f32([.75, .85, .80])][[0, 1, 0, 2, 0, 1, 0, 0, 2, 1, 0, 1, 0, 0, 1][i]]
    shade = np.clip(.62 + .5 * (y + h / 2 - YI) / max(h, 1), .45, 1.15)[..., None]; bar = 1 - .55 * (np.abs(XI - x) < max(.8, w * .03))[..., None] * (w > 9); s = max(w, h); d2 = ((XI - x) / 1.25) ** 2 + (YI - y - h * .25) ** 2; out = 1 / (1 + d2 / (s * .95) ** 2) ** 1.5; rx = x + (560 - x) * .55; ry = y + (150 if y > 1050 else 70)
    ROWS.append((m * shade * bar * tint * (.55 + .45 * rel), out[..., None] * tint, np.exp(-((XI - rx - (YI - ry) * -.12) / (s * .75 + 14)) ** 2 - ((YI - ry) / (s * 1.6 + 60)) ** 2)[..., None] * tint * road))
FAR = [(q.uniform(170, 1140), q.uniform(752, 832), q.uniform(.9, 2.2), q.uniform(0, 1), q.integers(0, 3)) for _ in range(74)]; FAR = [f for f in FAR if not (690 < f[0] < 850 and f[1] > 790) and not (f[0] < 420 and f[1] < 770) and (f[0] < 640 or f[0] > 860 or f[1] < 790)]
SET = dict(P=np.ones((bh, BW, 1), f32), A=np.zeros((bh, BW, 3), f32), done=set())
def frame(t):
    n = sum(sm((t - s) / .3) for s in C['on']) / len(C['on']); im = LIN * (1 + .5 * n); g = 0
    P, A_, DONE = SET['P'], SET['A'], SET['done']
    def add(im, i, k): m, out, rf = ROWS[i]; return im * (1 - np.minimum(m.max(2, keepdims=True), 1) * k * .8), (m * .62 + out * (LG * 11 + .0014) * .8 + rf * (LG * 14) * .95) * k
    for i, s in enumerate(C['on']):                         # a window that has settled is folded into one picture, so long scenes stay fast
        if t - s > 2.2 and i not in DONE: P, p2 = add(P, i, 1.0); A_ = A_ * (1 - np.minimum(ROWS[i][0].max(2, keepdims=True), 1) * .8) + p2; DONE.add(i)
    SET['P'], SET['A'] = P, A_; im = im * P + A_
    for i, s in enumerate(C['on']):
        k = sm((t - s) / .22)
        if k > 0 and i not in DONE: x, p2 = add(im, i, k * (1 + .5 * np.exp(-(t - s) * 5))); im = x + p2
    lay = np.zeros((bh, BW, 3), f32); f0, f1 = C['far']
    for x, y, z, p, c in FAR:
        k = sm((t - f0 - p * (f1 - f0)) / .3)
        if k > 0: col = [(.10, .48, 1.1), (.14, .55, 1.1), (.55, .65, .7)][c]; cv2.rectangle(lay, (int((x - z) * R), int((y - z * 1.2) * R)), (int((x + z) * R), int((y + z * 1.2) * R)), [float(v * k * .75) for v in col], -1)
    if t > f0: im = im + cv2.GaussianBlur(lay, (0, 0), .8) + cv2.GaussianBlur(lay, (0, 0), 9) * 1.6
    return finish(im, t, T, C, None, gain=2.35, push=(.05, .055), cy=.526, near0=.38, drift=8, shade=.4, dy=-10)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
