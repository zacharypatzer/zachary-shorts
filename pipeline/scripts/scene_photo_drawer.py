#!/usr/bin/env python3
"""Put It Together: a drawer slides open, an old phone among the notebooks gets a stranger's message, and the old notes wake up. scene_photo_drawer.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('drawer_notebooks.png'); bh = LIN.shape[0]; Q = [(736, 1274), (945, 1330), (775, 1680), (543, 1606)]; U, V = 460, 820; q = np.random.default_rng(6); LN = [[q.uniform(.45, .95) for _ in range(5)] for _ in range(12)]
F1 = spill(LIN.shape, 745, 1470, 200, R, 1.05, .95); F2 = spill(LIN.shape, 640, 1300, 560, R); ins = np.clip((YI - 860) / 120, 0, 1)[..., None]
def ui(t):
    im = Image.new('RGB', (U, V), (0, 0, 0)); d = ImageDraw.Draw(im)
    if t < C['msg']: return np.asarray(im)
    k = sm((t - C['msg']) / .2); n = sm((t - C['wake']) / .7); c = lambda *v: tuple(int(x * k) for x in v); d.rectangle([0, 0, U, V], fill=c(int(20 + 226 * n), int(26 + 208 * n), int(38 + 160 * n)))
    if n < 1:                              # a message from somebody he never met
        y = 250 + 60 * (1 - k); d.rounded_rectangle([34, y, 426, y + 210], 40, fill=c(62, 132, 226)); d.polygon([(70, y + 200), (54, y + 246), (124, y + 206)], fill=c(62, 132, 226)); d.text((230, y + 62), 'thank you', font=font(62), fill=c(255, 255, 255), anchor='mm')
        for i, w in enumerate((.86, .58)): d.rounded_rectangle([72, y + 112 + i * 40, 72 + 316 * w, y + 128 + i * 40], 8, fill=c(178, 208, 246))
    if n > 0:                              # his old notes
        L_im = Image.new('RGB', (U, V), (250, 236, 200)); e = ImageDraw.Draw(L_im); s = max(0, t - C['wake']) * 58
        for i in range(12):
            y = 60 + i * 150 - s; e.rounded_rectangle([44, y, 44 + 220 * LN[i][0], y + 24], 9, fill=(168, 98, 30))
            for j in range(3): e.rounded_rectangle([44, y + 44 + j * 28, 44 + 370 * LN[i][j + 1], y + 55 + j * 28], 5, fill=(120, 104, 84))
        im = Image.blend(im, L_im, n)
    return np.asarray(im)
SPK = [(C['wake'] - .3 + q.random() ** .9 * 6.5, q.uniform(.12, .88), q.uniform(.1, .9), q.uniform(28, 74), q.uniform(60, 125), q.uniform(0, 6.28)) for _ in range(95)]
def frame(t):
    o = sm((t - C['open'][0]) / (C['open'][1] - C['open'][0])); n = sm((t - C['wake']) / .9); m = sm((t - C['msg']) / .2); r = sm((t - C['rise']) / 1.8); edge = -340 + 2500 * o; sh = np.clip((edge - (XI * .55 + YI * .75)) / 260, 0, 1)[..., None]; im = LIN * (1 - ins * (1 - sh) * .86) * (1.02 + .04 * np.sin(t * .9))
    pul = 1 + .10 * np.sin(t * 2.6); im = im + (LIN * 15 + .003 * ins) * F1 * f32([1.2, .85, .42]) * m * (1 - n) * .55 + (LIN * 20 / (1 + LIN * 6) + .004 * ins) * (F1 * .8 + F2 * (.35 + .55 * r)) * f32([.34, .82, 1.25]) * n * pul * .62; im = on_screen(im, ui(t), Q, R, .92 - .40 * n)
    if n > 0:                              # dust floating up through the light
        lay = np.zeros((bh, BW), np.uint8)
        for s, a, b, w, v, p in SPK:
            u = (t - s) / 5.0
            if 0 < u < 1: x = 470 + 520 * a + 22 * np.sin(u * 5 + p); y = 1180 + 460 * b - v * 3.2 * u; tw = np.sin(np.pi * u) ** .8 * (.55 + .45 * np.sin(t * 2.2 + p)); cv2.circle(lay, (int(x * R * 16), int(y * R * 16)), int((.9 + w / 38) * R * 16), int(235 * tw), -1, cv2.LINE_AA, 4)
        l = cv2.GaussianBlur(lay.astype(f32) / 255, (0, 0), 1.3); gl = cv2.resize(cv2.GaussianBlur(cv2.resize(l, (BW // 4, bh // 4), interpolation=cv2.INTER_AREA), (0, 0), 3), (BW, bh)); im = im + (l * .8 + gl * 1.2)[..., None] * f32([.40, .95, 1.4]) * .8
    return finish(im, t, T, C, None, gain=1.75, push=(.05, .05), cy=.526, near0=.45, drift=7, shade=.5, dy=0)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
