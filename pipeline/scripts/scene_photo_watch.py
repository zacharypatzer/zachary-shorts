#!/usr/bin/env python3
"""If We Can, We Do: a pocket watch runs, then the numbers fade and the family's words are on the dial instead. scene_photo_watch.py CFG.json"""
import sys, json, glob
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); LIN, X, Y, XI, YI, R = plate916('pocket_watch.png'); bh = LIN.shape[0]; S = 1000
fp = lambda b: (glob.glob('/usr/share/**/texgyrepagella-%s.otf' % b, recursive=True) + glob.glob(A + '/**/texgyrepagella-%s.otf' % b, recursive=True) + glob.glob('/usr/share/fonts/**/*Serif*Bold*.ttf', recursive=True))[0]; FT = lambda z, b='bold': ImageFont.truetype(fp(b), z)
CX, CY, AX, AY = 545.5, 1321., 184., 157.; ROT = np.deg2rad(45)
def tex(draw): im = Image.new('L', (S, S), 0); draw(ImageDraw.Draw(im), im); return np.asarray(im).astype(f32) / 255
def put(t_, ang=0.): c, s = np.cos(ang), np.sin(ang); u, v = (XI - CX) / AX, (YI - CY) / AY; a, b = u * c + v * s, -u * s + v * c; return cv2.remap(t_, ((a + 1) * S / 2).astype(f32), ((b + 1) * S / 2).astype(f32), cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)
def dial(d, im):
    for i in range(60): a = np.pi * 2 * i / 60; r0 = .90 if i % 5 else .86; d.line([(S / 2 + S / 2 * r0 * np.sin(a), S / 2 - S / 2 * r0 * np.cos(a)), (S / 2 + S / 2 * .94 * np.sin(a), S / 2 - S / 2 * .94 * np.cos(a))], fill=225, width=9 if i % 5 == 0 else 4)
    d.ellipse([S * .03, S * .03, S * .97, S * .97], outline=170, width=3)
    for i, n in enumerate(['XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']):
        g = Image.new('L', (260, 150), 0); ImageDraw.Draw(g).text((130, 75), n, font=FT(98), fill=235, anchor='mm'); a = np.pi * 2 * i / 12; g = g.rotate(-np.degrees(a), expand=True, resample=Image.BICUBIC); x, y = S / 2 + S * .355 * np.sin(a), S / 2 - S * .355 * np.cos(a); im.paste(255, (int(x - g.width / 2), int(y - g.height / 2)), g)
def says(d, im):
    d.text((S / 2, S * .40), 'If we can,', font=FT(176), fill=240, anchor='mm'); d.text((S / 2, S * .60), 'we do.', font=FT(190), fill=240, anchor='mm'); d.ellipse([S * .05, S * .05, S * .95, S * .95], outline=120, width=5)
def hand(d, L_, w, tail=.12, thin=False): d.polygon([(S / 2 - w, S / 2 + S / 2 * tail), (S / 2 - w * (.5 if thin else 1.5), S / 2 - S / 2 * L_ * .55), (S / 2, S / 2 - S / 2 * L_), (S / 2 + w * (.5 if thin else 1.5), S / 2 - S / 2 * L_ * .55), (S / 2 + w, S / 2 + S / 2 * tail)], fill=255); d.ellipse([S / 2 - w * 3, S / 2 - w * 3, S / 2 + w * 3, S / 2 + w * 3], fill=255)
DI = put(cv2.GaussianBlur(tex(dial), (0, 0), 1.0), ROT); SA = put(cv2.GaussianBlur(tex(says), (0, 0), 1.0), np.deg2rad(-6)); HH = [cv2.GaussianBlur(tex(lambda d, im: hand(d, .50, 11)), (0, 0), 1), cv2.GaussianBlur(tex(lambda d, im: hand(d, .78, 8)), (0, 0), 1), cv2.GaussianBlur(tex(lambda d, im: hand(d, .86, 3, .24, True)), (0, 0), 1)]
FACE = np.clip((1.0 - np.hypot((XI - CX) / AX, (YI - CY) / AY)) * 40, 0, 1); brass = np.clip((LIN[..., 2:3] - LIN[..., 0:1]) * 9, 0, 1) * np.clip((YI - 1050) / 40, 0, 1)[..., None]
def frame(t):
    fd = 1 - sm((t - C['fade'][0]) / (C['fade'][1] - C['fade'][0])); sy = sm((t - C['words'][0]) / (C['words'][1] - C['words'][0])); st = np.floor(t * 1.0); fr = t - st; tick = st + (1 - np.exp(-fr * 30) * np.cos(fr * 55)) if t > 0 else 0; run_ = 4.2 * sm((t - .2) / 5.2) * 2 * np.pi; mn = run_ + 2 * np.pi * 10 / 60; hr = 2 * np.pi * (10 / 12) + mn / 12
    im = LIN.copy(); dk = DI * (.28 + .72 * fd) * (1 - .72 * sy) * .88 + SA * sy * .92; hk = 1 - sm((t - C['words'][0] + .7) / .9)
    if hk > 0:
        for tx, a in zip(HH, (hr, mn, 2 * np.pi * tick / 60)):
            h = put(tx, ROT + a) * hk; sh = cv2.warpAffine(h, f32([[1, 0, 5], [0, 1, 6]]), (BW, bh)); dk = np.maximum(dk, h * .97); im = im * (1 - (cv2.GaussianBlur(sh, (0, 0), 3) * FACE * .38)[..., None])
    dk = (dk * FACE)[..., None]; im = im * (1 - dk) + dk * f32([.010, .011, .014]); x = -250 + 1500 * ((t * .115 + .10) % 1.15); lt = np.exp(-(((XI - x) + (YI - 1300) * .55) / 260) ** 2)[..., None]; im = im * (.82 + .62 * lt * f32([.85, 1, 1.1])); gx = -400 + 1900 * ((t * .115 + .10) % 1.15); gl = np.exp(-(((XI - gx) + (YI - 1320) * .8) / 34) ** 2)[..., None] * FACE[..., None]; im = im + gl * .10
    w = sm((t - C['words'][0]) / 2.2); im = im * (1 + w * f32([.05, .28, .55]) * .8) + w * brass * LIN * f32([.3, 1.0, 1.6]) * .5; z = 1.10 + .17 * sm(t / T); im = cv2.warpAffine(im, f32([[z, 0, (566 - 548 * z) * R], [0, z, (1330 - 1320 * z) * R]]), (BW, bh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return finish(im, t, T, C, None, gain=1.32, push=(.01, .01), cy=.526, near0=.5, drift=0, shade=.5, dy=0)
if __name__ == '__main__': sys.exit(run(frame, C, sys.argv))
