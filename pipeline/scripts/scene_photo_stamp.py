#!/usr/bin/env python3
"""Embrace Every Scar: rubber stamps land in an open passport, first the one nobody picks, then "made it back", then other people's. scene_photo_stamp.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('blank_booklet.png'); bh = LIN.shape[0]; PW, PH = 900, 1450
QR = f32([[522, 912], [938, 842], [1128, 1535], [652, 1612]]) * R; QL = f32([[78, 962], [512, 908], [644, 1612], [152, 1690]]) * R; src = f32([[0, 0], [PW, 0], [PW, PH], [0, PH]]); q = np.random.default_rng(3); RED, GRN, BLU, VIO, BLK = f32([.04, .02, .50]), f32([.05, .20, .02]), f32([.42, .13, .04]), f32([.30, .05, .26]), f32([.06, .05, .05])
F1 = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; F2 = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; ft = lambda p, z: ImageFont.truetype(p, z)
def art(kind, big, small, w=620, h=330):
    if kind == 'round': h = w
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im)
    if kind == 'round':
        d.ellipse([10, 10, w - 10, h - 10], outline=255, width=17); d.ellipse([46, 46, w - 46, h - 46], outline=255, width=6)
        for s, y in (small[0], h * .24), (small[1], h * .76): d.text((w / 2, y), s, font=ft(F2, 50), fill=255, anchor='mm')
        d.rectangle([24, h * .335, w - 24, h * .665], fill=0); d.line([24, h * .335, w - 24, h * .335], fill=255, width=9); d.line([24, h * .665, w - 24, h * .665], fill=255, width=9)
        for i, s in enumerate(big):
            z = 100
            while d.textlength(s, font=ft(F1, z)) > w - 90: z -= 3
            d.text((w / 2, h * (.42 + .16 * i)), s, font=ft(F1, z), fill=255, anchor='mm')
    else:
        d.rounded_rectangle([10, 10, w - 10, h - 10], 34 if kind == 'box' else 4, outline=255, width=16); z = 118
        while d.textlength(big[0], font=ft(F1, z)) > w - 84: z -= 3
        d.text((w / 2, h * .56), big[0], font=ft(F1, z), fill=255, anchor='mm'); d.text((w / 2, h * .23), small[0], font=ft(F2, 44), fill=255, anchor='mm')
    a = np.asarray(im).astype(f32) / 255; n = cv2.GaussianBlur(q.normal(0, 1, a.shape).astype(f32), (0, 0), 1.6) * 5; n2 = cv2.GaussianBlur(q.normal(0, 1, a.shape).astype(f32), (0, 0), 28) * 70; return a * np.clip(1.02 + .24 * n + .20 * n2, .3, 1)     # uneven ink
ST = [(QR, art('round', ['NOT MY', 'CHOICE'], ['ENTRY', 'STAGE 4'], 640), 455, 480, 9, RED, .95), (QR, art('box', ['MADE IT BACK'], ['RETURNED'], 720, 330), 455, 1090, -7, GRN, .95), (QL, art('sq', ['HEARTBREAK'], ['ENTRY'], 600, 270), 340, 250, -9, BLU, .85), (QL, art('round', ['SURGERY', ''], ['ENTRY', 'ONE DAY'], 440), 600, 540, 8, VIO, .85), (QL, art('box', ['LOST A JOB'], ['ENTRY'], 560, 250), 310, 770, 6, BLK, .8), (QL, art('sq', ['LONG NIGHTS'], ['ENTRY'], 580, 250), 520, 960, -6, RED, .8), (QL, art('box', ['STARTED OVER'], ['RETURNED'], 640, 270), 450, 1170, 4, GRN, .9)]
def placed(i, sc=1.0):
    Q, a, x, y, ang, col, k = ST[i]; h, w = a.shape; M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, sc); M[0, 2] += x - w / 2; M[1, 2] += y - h / 2; P = cv2.getPerspectiveTransform(src, Q) @ np.vstack([M, [0, 0, 1]]); return cv2.warpPerspective(a, P, (BW, bh), flags=cv2.INTER_AREA)[..., None]
INK = [placed(i) for i in range(len(ST))]; CX = []
for m in INK: ys, xs = np.where(m[..., 0] > .1); CX.append((xs.mean(), ys.mean(), np.ptp(xs) / 2, np.ptp(ys) / 2))
BLOCK = [cv2.GaussianBlur(((np.abs(X - x) < w * 1.08) & (np.abs(Y - y) < h * 1.08)).astype(f32), (0, 0), 9)[..., None] for x, y, w, h in CX]
def frame(t):
    im = LIN * 1.0; sh = 0.
    for i, s in enumerate(C['stamps']):
        d = t - s
        if d >= 0: im = im * (1 - INK[i] * ST[i][6] * (1 - ST[i][5] * 1.0) * (.92 + .08 * np.exp(-d * 1.5))); sh += np.exp(-d * 11) * np.sin(d * 62) * (1 if i < 2 else .5)
        if -.34 < d < .30:                                  # the shadow of the stamp coming down, pressing, lifting off
            u = np.clip(-d / .34, 0, 1) if d < 0 else np.clip((d - .07) / .23, 0, 1); b = cv2.GaussianBlur(BLOCK[i], (0, 0), 3 + 46 * u)[..., None] if u > .02 else BLOCK[i]; b = np.roll(b, (int(60 * u), int(70 * u)), (0, 1)); im = im * (1 - b * (1 - u) ** .8 * .88)
    k = sm((t - C['stamps'][1]) / 2.5); lamp = spill(LIN.shape[:2], 20, 700, 620, R); im = im * (1 + (.12 + .55 * k) * lamp * f32([.5, .9, 1.2])) * (1 + .012 * np.sin(t * 7)); im = im * (1 + .22 * k)
    return finish(im, t, T, C, None, gain=1.32, push=(.035, .05), cy=.526 + .0022 * sh, near0=.30, drift=6 + 0 * t, shade=.6, dy=30)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
