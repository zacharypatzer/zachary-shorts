#!/usr/bin/env python3
"""Two Percent: a phone on a nightstand shows 2%, dims, then a call lights up the room. scene_photo_phone.py CFG.json"""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('phone_nightstand.png'); bh = LIN.shape[0]; Q = [(522, 1315), (790, 1350), (640, 1707), (329, 1648)]; U, V = 480, 900
F1 = spill(LIN.shape, 560, 1505, 210, R, 1.0, .9); F2 = spill(LIN.shape, 540, 1200, 620, R); up = np.clip((1700 - YI) / 200, .25, 1)[..., None]; phone = shape916([(505, 1310), (795, 1340), (650, 1728), (325, 1670)], R, bh, 3); wall = np.clip((960 - YI) / 200, 0, 1)[..., None]
def ui(t):
    im = Image.new('RGB', (U, V), (0, 0, 0)); d = ImageDraw.Draw(im); tx = lambda y, s, z, c, x=U / 2: d.text((x, y), s, font=font(z), fill=c, anchor='mm')
    if t < C['call'] - .35:
        k = 1 - .86 * sm((t - C['dim'][0]) / (C['dim'][1] - C['dim'][0])); red = (int(255 * k), int(58 * k), int(48 * k)); w = (int(225 * k),) * 3; g = (int(20 * k),) * 3; d.rectangle([0, 0, U, V], fill=g)
        d.rounded_rectangle([96, 300, 364, 430], 30, outline=w, width=11); d.rounded_rectangle([372, 344, 390, 386], 8, fill=w); p = .55 + .45 * np.cos(t * 3.4); d.rounded_rectangle([116, 320, 134, 410], 6, fill=tuple(int(c * (.35 + .65 * p)) for c in red)); tx(560, '2%', 190, red)
    elif t >= C['call']:
        a = t >= C['answer']; k = sm((t - C['call']) / .15); q = lambda *c: tuple(int(v * k) for v in c)
        for y in range(0, V, 4): d.rectangle([0, y, U, y + 4], fill=q(int(28 + 34 * y / V), int(74 + 40 * y / V), int(92 + 50 * y / V)))
        cy = 300
        if not a:
            for i in range(3): e = ((t - C['call']) * .9 + i / 3) % 1; d.ellipse([U / 2 - 84 - 80 * e, cy - 84 - 80 * e, U / 2 + 84 + 80 * e, cy + 84 + 80 * e], outline=q(*[int(150 * (1 - e) + c * e) for c in (46, 96, 116)]), width=5)
        d.ellipse([U / 2 - 84, cy - 84, U / 2 + 84, cy + 84], fill=q(236, 240, 238)); d.ellipse([U / 2 - 32, cy - 56, U / 2 + 32, cy + 8], fill=q(70, 128, 146)); d.pieslice([U / 2 - 62, cy + 14, U / 2 + 62, cy + 138], 180, 360, fill=q(70, 128, 146)); tx(118, 'incoming call' if not a else f"0:{int(t - C['answer']) + 1:02d}", 46 if not a else 74, q(225, 240, 240)); tx(500, 'a friend', 84, q(255, 255, 255))
        for x, c in (((130, (232, 66, 56)), (350, (62, 200, 104))) if not a else ((240, (62, 200, 104)),)): e = 5 * abs(np.sin((t - C['call']) * 6)) if c[1] == 200 and not a else 0; d.ellipse([x - 62 - e, 700 - e, x + 62 + e, 824 + e], fill=q(*c)); d.arc([x - 34, 742, x + 34, 810], 200, 340, fill=q(255, 255, 255), width=17)
    return np.asarray(im)
def frame(t):
    on = sm((t - C['call']) / .22); ring = on * (t < C['answer']); buzz = ring * (np.sin((t - C['call']) * 3.4) > -.2); low = (1 - sm((t - C['dim'][0]) / (C['dim'][1] - C['dim'][0]))) * (t < C['call']); ans = sm((t - C['answer']) / .5); im = LIN * (.62 + .30 * low + .10 * np.sin(t * .8) * .3 + .25 * ans)
    gl = (.10 + LIN * 0) * 0; im = im + (LIN * 16 + .004) * F1 * f32([.10, .12, .55]) * low * .55 + (LIN * 13 + .006) * F1 * f32([1.15, 1.1, .72]) * on * (.85 + .15 * np.sin(t * 5)) + (LIN * 7 / (1 + LIN * 14) + .0045 * wall) * F2 * up * f32([1.1, 1.05, .72]) * on * .50 + (LIN * 5 / (1 + LIN * 14)) * F2 * f32([.35, .75, 1.2]) * ans * .5
    im = on_screen(im, ui(t), Q, R, 1.0)
    if buzz: x0, y0, x1, y1 = [int(v * R) for v in (310, 1296, 812, 1745)]; M = f32([[1, 0, 1.5 * np.sin(t * 150)], [0, 1, .9 * np.cos(t * 131)]]); a = phone[y0:y1, x0:x1]; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - a) + cv2.warpAffine(im[y0:y1, x0:x1], M, (x1 - x0, y1 - y0), borderMode=cv2.BORDER_REPLICATE) * a
    top = ('BATTERY: 3%', '#9be7a8') if t >= C['up'] else ('BATTERY: 2%', '#ff6a5c'); return finish(im, t, T, C, top, gain=1.5, push=(.05, .06), cy=.526, near0=.45, drift=6, shade=.6, dy=-10)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
