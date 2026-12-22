#!/usr/bin/env python3
"""S30-S49, one real picture each, brought to life with light. scene_photo_set3.py CFG.json (the config's "scene" picks which). Each scene = setup + frame(t)."""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); SC = C['scene']; q = np.random.default_rng(7)
PL = dict(tag='name_tag', cup='pineapple_cup', masks='two_masks', cans='tin_cans', bags='bags_by_door', tire='flat_tire', pub='pub_table', sign='blank_sign', lens='magnifying_glass', rooster='rooster_fence', bread='torn_bread', bell='brass_bell', boots='boots_door', bed='bed_slippers', stairs='stone_stairs', kings='two_kings', sink='sink_chair', rug='kneeling_rug', mountain='lone_mountain', clock='alarm_clock')
LIN, X, Y, XI, YI, R = plate916(PL[SC] + '.png'); bh = LIN.shape[0]; LG = L_(LIN); FC = '/usr/share/fonts'
S = lambda t, w: float(sm((t - w[0]) / (w[1] - w[0]))); at = lambda t, s, d=.3: float(sm((t - s) / d)); f3 = lambda b, g, r: f32([b, g, r])
G = lambda x, y, a, b, p=2: np.exp(-(np.abs((XI - x) / a) ** p + np.abs((YI - y) / b) ** p))[..., None].astype(f32)
P = lambda pts, soft=1.5: shape916(pts, R, bh, soft)
SP = lambda x, y, r, sx=1., sy=1.: spill((bh, BW), x, y, r, R, sx, sy).astype(f32)
rel = np.clip(LG / (cv2.GaussianBlur(LG[..., 0], (0, 0), 20)[..., None] + .002), .4, 2.2)
WARM, SUN, COLD = f3(.22, .75, 1.35), f3(.30, .90, 1.50), f3(1.25, 1.0, .78)
def blob(im, pts, col, blur=1.0):                         # round lights or dust: (x, y, r, a)
    lay = np.zeros((bh, BW), np.uint8)
    for x, y, r, a in pts:
        if a > 0: cv2.circle(lay, (int(x * R * 8), int(y * R * 8)), max(1, int(r * R * 8)), int(255 * min(a, 1)), -1, cv2.LINE_AA, 3)
    return im + (cv2.GaussianBlur(lay, (0, 0), blur) if blur else lay).astype(f32)[..., None] / 255 * col
def motes(n, box): return [(q.uniform(box[0], box[2]), q.uniform(box[1], box[3]), q.uniform(-10, 10), q.uniform(6, 20), q.uniform(.8, 2.1), q.uniform(0, 6.3)) for _ in range(n)], box
def drift(M, t): ms, b = M; return [(x + vx * t + 14 * np.sin(t * .6 + p), b[1] + (y - b[1] - vy * t) % (b[3] - b[1]), z, .45 + .45 * np.sin(t * 1.1 + p)) for x, y, vx, vy, z, p in ms]
def text_img(s, w, h, z, font='comicrelief', stroke=0):
    f = [l.split(':')[0] for l in __import__('subprocess').run(['fc-list'], capture_output=True, text=True).stdout.split('\n') if font in l.lower().replace(' ', '').replace('-', '')]; f = sorted(f, key=lambda p: ('bold' not in p.lower(), p))[0]; im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im); ft = ImageFont.truetype(f, z)
    while d.textlength(s, font=ft) > w * .92: z -= 2; ft = ImageFont.truetype(f, z)
    d.text((w / 2, h / 2), s, font=ft, fill=255, anchor='mm', stroke_width=stroke, stroke_fill=255); return np.asarray(im).astype(f32) / 255
def onto(a, quad): h, w = a.shape; return cv2.warpPerspective(a, cv2.getPerspectiveTransform(f32([[0, 0], [w, 0], [w, h], [0, h]]), f32(np.array(quad) * R)), (BW, bh), flags=cv2.INTER_AREA)[..., None]
FIN = dict(gain=1.4, push=(.035, .05), cy=.526, near0=.4, drift=7, shade=.7, dy=0)

if SC == 'tag':
    Q = [(358, 1098), (731, 1036), (766, 1243), (404, 1356)]; ST = P([(356, 1106), (378, 1090), (690, 1031), (728, 1052), (770, 1246), (732, 1304), (404, 1360), (392, 1350)], 1.2); a1 = text_img('I’m fine', 900, 300, 210); a2 = text_img('not really', 900, 260, 190); u = np.linspace(0, 1, 900, dtype=f32)[None]; NZ = np.clip(1 + .25 * cv2.GaussianBlur(q.normal(0, 1, (560, 900)).astype(f32), (0, 0), 1.5) * 4, .55, 1.1)
    cr = Image.new('L', (900, 560), 0); d_ = ImageDraw.Draw(cr); d_.line([(110, 215), (330, 165), (560, 185), (800, 120)], fill=255, width=20, joint='curve'); d_.line([(790, 160), (520, 190), (150, 160)], fill=255, width=17, joint='curve'); CR = np.asarray(cr).astype(f32) / 255; SPOT = SP(560, 1195, 330, 1.5, 1.2)
    def frame(t):
        pg = np.zeros((560, 900), f32); w = np.clip((S(t, C['write']) * 1.12 - u) * 14, 0, 1); pg[10:310] = np.maximum(pg[10:310], a1 * w); pg = np.maximum(pg, CR * np.clip((S(t, C['cross']) * 1.1 - u) * 14, 0, 1)); w = np.clip((S(t, C['truth']) * 1.12 - u) * 14, 0, 1); pg[285:545] = np.maximum(pg[285:545], a2 * w)
        ink = onto(pg * NZ, Q) * ST; k = S(t, [C['cross'][0], C['truth'][1]]); im = LIN * (1 - .45 * ST) * (1 - ink * .985 * f3(.80, .96, 1.0)) * (1 + SPOT * (.4 + .9 * k) * f3(.7, 1.0, 1.25)) * (1 - .35 * k * (1 - SPOT)); return im * (1 + .03 * np.sin(t * 2.1))
    FIN.update(gain=1.55, push=(.06, .06), cy=.553, dy=0, z0=1.34)

if SC == 'cup':
    OBJ = np.maximum.reduce([P([(432, 982), (540, 1040), (655, 1110), (650, 1128), (560, 1220), (495, 1254), (400, 1250), (298, 1200), (305, 1175), (340, 1150)], 2), P([(585, 1000), (690, 965), (772, 928), (830, 975), (895, 1080), (880, 1100), (745, 1062), (620, 1035)], 2), P([(474, 1125), (560, 1085), (700, 1078), (856, 1100), (838, 1140), (778, 1550), (660, 1572), (536, 1548)], 2)])
    TR = P([(0, 1415), (1080, 1245), (1152, 1255), (1152, 1700), (330, 1880), (0, 1610)], 6); bg = (1 - OBJ) * np.clip((1330 - YI) / 160, 0, 1)[..., None]; hz = np.clip(1 - np.abs(YI - 1230) / 900, 0, 1)[..., None]; pn = Image.new('L', (900, 1100), 0); d_ = ImageDraw.Draw(pn)
    for fr, (x0, y0, a0) in enumerate([(900, 60, 160), (900, 0, 185), (880, 120, 135), (900, 30, 205)]):
        for i in range(19):
            u_ = i / 18; a = np.radians(a0 + 34 * u_); x, y = x0 + 760 * u_ * np.cos(np.radians(a0 + 14 * u_)), y0 + 760 * u_ * np.sin(np.radians(a0 + 14 * u_)) + 260 * u_ ** 2; l = 230 * np.sin(np.pi * (.12 + .86 * u_)) ** .8
            for sg in (-1, 1): b = a + sg * 1.05; d_.polygon([(x, y), (x + l * .5 * np.cos(b) - 15 * np.sin(b), y + l * .5 * np.sin(b) + 15 * np.cos(b)), (x + l * np.cos(b), y + l * np.sin(b) + l * .16), (x + l * .5 * np.cos(b) + 15 * np.sin(b), y + l * .5 * np.sin(b) - 15 * np.cos(b))], fill=255)
    PALM = cv2.GaussianBlur(np.asarray(pn).astype(f32) / 255, (0, 0), 4); BO = [(q.uniform(0, 1152), 1240 - 330 * q.random() ** 2, q.uniform(5, 15), q.uniform(0, 6)) for _ in range(46)]; GL = SP(560, 1240, 420, 1.3, 1)
    def frame(t):
        k = S(t, C['sun']); p = S(t, C['palm']); im = LIN * (1 - k * .15) + k * LG * f3(.10, .75, 1.55) * .9; M = cv2.getRotationMatrix2D((900, 0), 2.6 * np.sin(t * 1.25) + 1.2 * np.sin(t * 2.3), 1.0); M[0, 2] += 340 * R; M[1, 2] += -20 * R; fr = cv2.warpAffine(PALM, M, (BW, bh))[..., None] * bg
        sky = hz ** 2 * f3(.018, .085, .30) + np.clip((YI - 300) / 900, 0, 1)[..., None] * f3(.045, .025, .10) * .5; im = im + bg * sky * k * 1.05 + bg * .012 * f3(1.5, 1.1, .7) * p * (1 - k) * (.6 + .4 * hz); im = im * (1 - fr * (.55 * p + .28 * k)); im = blob(im, [(x, y, r, k * (.5 + .4 * np.sin(t * 2 + p_))) for x, y, r, p_ in BO], bg * f3(.05, .24, .55), 1.4) if k > 0 else im
        w1 = np.sin(XI * .021 + 2.2 * np.sin(YI * .019 + t * 1.1) + t * .7) + np.sin(XI * .013 - YI * .037 + 1.8 * np.sin(XI * .017 - t * .9)) + np.sin(YI * .045 + XI * .009 + t * 1.3); cs = np.clip(.42 + .30 * w1, 0, 1)[..., None] ** 2 * .32; im = im + TR * (1 - OBJ) * cs * (LG * 3.5 + .006) * f3(.25, .8, 1.4) * k; return im + OBJ * LIN * GL * k * f3(.15, .8, 1.5) * .9
    FIN.update(gain=1.75, push=(.045, .05), dy=-10)

if SC == 'masks':
    LM, RM = SP(312, 1190, 250, 1, 1.15), SP(822, 1230, 250, 1, 1.15); SH = P([(105, 1180), (160, 940), (430, 920), (512, 1130), (470, 1330), (310, 1490), (160, 1400)], 30)
    def frame(t):
        l, r = S(t, C['left']) * (1 - S(t, [1.6, 2.2])), S(t, C['right']) * (1 - S(t, [3.1, 3.5])); k = C['keys']; l = max(l, at(t, k[0], .35) * (1 - at(t, k[1], .5))); r = max(r, at(t, k[1], .35) * (1 - at(t, k[2], .7))); b = at(t, k[2] + 2.0, .8); on = at(t, k[3], .35); l, r = max(l, b * (.55 + .45 * on)), max(r, b * (.25 + .75 * on)); fl = 1 + .04 * np.sin(t * 9) * np.sin(t * 3.1)
        lx = 60 * np.sin(t * .9); im = LIN * .16 * f3(1.2, 1.0, .85) + LIN * (LM ** 1.35 * l * f3(.55, .95, 1.25) + RM ** 1.35 * r * (f3(1.25, 1.02, .8) * (1 - b) + f3(.6, .95, 1.22) * b)) * 2.0 * fl; return im * (1 + .5 * on) + LIN * on * .35 * f3(.5, .9, 1.3)
    FIN.update(gain=1.45, push=(.045, .06), dy=20)

if SC == 'cans':
    ST_ = [(512, 1113), (600, 1078), (700, 1046), (800, 1006), (905, 962)]; ss = np.linspace(0, 1, 5); TX = {s: text_img(s, 1000, 170, 130) for a in C['says'] for s in a[2]}; C1, C2 = P([(60, 1160), (100, 1070), (355, 975), (470, 1000), (512, 1110), (490, 1230), (280, 1370), (150, 1385), (70, 1290)], 3), P([(864, 930), (885, 895), (1010, 890), (1050, 935), (1035, 1000), (930, 1018), (872, 980)], 3); strg = np.zeros((bh, BW), np.uint8); cv2.polylines(strg, [np.int32(np.array(ST_) * R)], False, 255, 4, cv2.LINE_AA); strg = cv2.GaussianBlur(strg.astype(f32) / 255, (0, 0), 1.2)[..., None]; PORCH = SP(330, 1240, 420, 1.4, 1)
    def frame(t):
        im = LIN * .82; dusk = 1 + .25 * np.sin(t * .5); g = np.zeros((bh, BW, 3), f32)
        for a, b, w in C['says']:
            good = w[0] == w[2]
            if not (a <= t < b + .5): continue
            u = np.clip((t - a) / (b - a), 0, 1); i = min(2, int(u * 3)); col = f3(.75, 1.0, .72) if good else [f3(.85, 1.0, .75), f3(.35, .85, 1.1), f3(.25, .40, 1.25)][i]; x, y = np.interp(.06 + .90 * u, ss, [p[0] for p in ST_]), np.interp(.06 + .90 * u, ss, [p[1] for p in ST_]); z = (1.42 - .55 * u); f = np.clip(u * 9, 0, 1) * (1 - at(t, b - .05, .45)); swap = 1 if good else min(1, abs((u * 3) % 1) * 7 + (i == 0))
            hw, hh = 250 * z, 43 * z; sl = -.36; yy = y - 52 * z; x = min(max(x, hw + 25), 1127 - hw); jx = 0 if good else (1 - swap) * 9 * np.sin(t * 90); Q = [(x - hw + jx, yy - hh - sl * hw * -1 * 1.0), (x + hw + jx, yy - hh + sl * hw), (x + hw + jx, yy + hh + sl * hw), (x - hw + jx, yy + hh - sl * hw)]; Q[0] = (x - hw + jx, yy - hh - sl * hw)
            g += onto(TX[w[i]], Q) * col * f * (.35 + .65 * swap); im = im + G(x, y, 60, 46) * (LIN * 5 + .02) * col * f * .8 + strg * G(x, y, 130, 90) * col * f * .9
            if u > .9: im = im + C2 * LIN * col * 2.2 * (u - .9) * 10 * f
            if u < .18: im = im + C1 * LIN * col * 1.6 * (1 - u / .18) * f
        b = cv2.resize(cv2.GaussianBlur(cv2.resize(g, (BW // 4, bh // 4), interpolation=cv2.INTER_AREA), (0, 0), 5), (BW, bh)); k = at(t, C['says'][2][0], 2.5); return im + g * 1.1 + b * .8 + LIN * PORCH * k * f3(.2, .7, 1.2) * .8
    FIN.update(gain=1.5, push=(.03, .045), dy=0)

if SC == 'bags':
    LS = P([(862, 505), (985, 500), (1008, 618), (840, 620)], 2); LMP = SP(925, 640, 240, 1.2, 1.1); FL = SP(700, 1350, 520, 1.4, 1); DOOR = P([(0, 0), (95, 0), (146, 1390), (0, 1560)], 3); KEY = G(690, 1660, 90, 40)
    def frame(t):
        s0, s1 = C['sweep']; w = (t - s0) / (s1 - s0); k = at(t, C['lamp'], .22); g = S(t, C['glow']); th = at(t, C['thanks'], .8); im = LIN * f3(1.05, .98, .92) * .92
        if 0 < w < 1: x = -150 + 1500 * w; im = im + np.exp(-((XI - x - (YI - 1100) * -.25) / 190) ** 2)[..., None] * (1 - DOOR) * (LIN * 5 + .004 * rel) * f3(1.0, 1.0, .92) * np.sin(np.pi * w) * 1.1
        fl = 1 + .25 * np.exp(-(t - C['lamp']) * 6) if k else 0; im = im + k * fl * (LS * f3(.10, .42, .85) * (.7 + .3 * rel) + LMP * (LIN * 7 + .004 * rel) * WARM * (1 - .6 * LS) * (1 + .5 * g + .35 * th) * .55 + FL * LIN * WARM * (.6 + 1.0 * g + .7 * th)); return im + KEY * np.maximum(0, LIN - .05) * 6 * np.maximum(0, np.sin(t * 1.1)) ** 8 * f3(.8, .95, 1)
    FIN.update(gain=1.75, push=(.04, .05), dy=-20)

if SC == 'tire':
    SKY = P([(0, 0), (1152, 0), (1152, 665), (860, 655), (775, 695), (600, 850), (545, 900), (500, 905), (430, 915), (340, 935), (200, 925), (0, 880)], 5); TL = P([(960, 965), (985, 850), (1030, 822), (1152, 815), (1152, 972)], 3); sx, sy = 330, 935; HOR = np.exp(-(np.hypot((XI - sx) / 1.5, YI - sy) / 330) ** 1.3)[..., None]; CAR = P([(500, 1020), (600, 850), (775, 690), (860, 655), (1152, 665), (1152, 1300), (850, 1250), (830, 1360), (690, 1340), (640, 1180), (490, 1160)], 4); GR = P([(0, 1150), (320, 990), (490, 1000), (500, 1170), (690, 1360), (1152, 1300), (1152, 2048), (0, 2048)], 10); side = np.clip(1.2 - (XI - 480) / 700, .1, 1.1)[..., None]; RED = SP(1060, 900, 170, 1.2, 1)
    def frame(t):
        k = S(t, C['dawn']); im = LIN * (.42 + .62 * k) * (1 + (1 - k) * f3(.25, .02, -.12)); b0, b1 = C['blink']
        if t < b1 + .4: b = max(0, np.sin((t - b0) * 2 * np.pi / 1.3)) ** .35 * (t > b0) * (1 - at(t, b1, .3)); im = im + b * (TL * (LIN * 2 + .02) * f3(.25, .35, 4.2) + (1 - TL) * RED * (LIN * 5 + .004) * f3(.04, .12, 1.3) * .8)
        r = .5 + .5 * np.sin(np.arctan2(YI - sy, XI - sx) * 26 + t * .3)[..., None]; im = im + k * (SKY * HOR * f3(.05, .26, .72) * (.75 + .25 * r) + HOR ** 2.2 * SKY * f3(.25, .55, .7) * 1.0 + CAR * side * LIN * f3(.2, .9, 1.7) * .9 + GR * LIN * HOR ** .4 * f3(.1, .7, 1.4) * 1.1 + SKY * LIN * f3(-.15, .10, .35)); return im + k * G(sx, sy - 6, 26, 22) * SKY * f3(.8, 1.2, 1.4) * .8
    FIN.update(gain=1.42, push=(.04, .05), dy=-20)

if SC == 'pub':
    TB = P([(80, 1430), (240, 1220), (500, 1110), (800, 1095), (1152, 1200), (1152, 1400), (820, 1660), (500, 1735), (200, 1660)], 8); ST_ = [SP(430, 990, 120, 1.2, .8), SP(50, 1470, 150, 1.2, .9), SP(890, 1760, 210, 1.3, .8)]; LA = [(425, 48, 26), (256, 543, 20)]; LS = [SP(x, y, 110) for x, y, _ in LA]; WTR = P([(526, 1185), (635, 1185), (622, 1318), (538, 1318)], 3); GLB = SP(582, 1260, 150); FID = SP(850, 900, 190, .8, 1.2)
    def frame(t):
        k = S(t, C['full']); fl = lambda i: 1 + .10 * np.sin(t * 7 + i * 2) * np.sin(t * 2.3 + i) + .04 * np.sin(t * 17 + i); im = LIN * .70
        for i, s in enumerate(LS): im = im + s * (LIN * 2.2 + .003) * WARM * fl(i) * (.8 + .5 * k)
        for i, (s, w) in enumerate(zip(ST_, C['stools'])): a = at(t, w, .4) * (.8 + .5 * np.exp(-max(0, t - w) * 2)); im = im + s ** 1.3 * (LIN * 5.5 + .003 * rel) * f3(.35, .85, 1.35) * a * fl(i + 3) * (1.35 + .5 * k)
        gl = max(0, np.sin(t * 1.6)) ** 3; im = im + WTR * LIN * (1.0 + 1.4 * gl) * f3(.7, .95, 1.1) + GLB * LIN * f3(.4, .8, 1.1) * (.5 + .4 * gl); return im + k * (FID * LIN * WARM * 1.4 + TB * LIN * WARM * .55)
    FIN.update(gain=1.55, push=(.04, .05), dy=-10)

if SC == 'sign':
    Q = [(257, 585), (918, 632), (918, 972), (257, 965)]; FB_ = FC + '/opentype/inter/Inter-Black.otf'; LT = []
    for i, ch in enumerate('YES'):
        im_ = Image.new('L', (1320, 760), 0); d_ = ImageDraw.Draw(im_); d_.text((250 + i * 410, 395), ch, font=ImageFont.truetype(FB_, 590), fill=255, anchor='mm'); LT.append(np.asarray(im_).astype(f32) / 255)
    bz = [(218 + 720 * i / 16, 550 + 46 * i / 16) for i in range(17)] + [(951, 645 + 46 * i) for i in range(8)] + [(944 - 677 * i / 15, 1005) for i in range(16)] + [(216, 952 - 49.6 * i) for i in range(8)]; PAN = P(Q, 2); GLO = SP(585, 790, 330, 1.35, 1); SKY = np.clip((1035 - YI) / 40, 0, 1)[..., None] * (1 - P([(203, 510), (225, 505), (925, 552), (957, 590), (957, 1025), (203, 1022)], 2)); HZ = np.exp(-(np.hypot((XI - 1080) / 2.2, YI - 985) / 230) ** 1.4)[..., None]; GRD = np.clip((YI - 1040) / 90, 0, 1)[..., None]
    def frame(t):
        k = S(t, C['dawn']); im = LIN * (.62 + .5 * k); on = S(t, C['bulbs']); ink = np.zeros((760, 1320), f32)
        for a, s in zip(LT, C['letters']):
            u = np.clip((t - s) / .16, 0, 1)
            if u > 0: dy = int(-240 * (1 - u) ** 2 + 16 * np.exp(-max(0, t - s - .16) * 14) * np.sin(max(0, t - s - .16) * 40)); ink = np.maximum(ink, np.roll(a, dy, 0) * u)
        im = im * (1 - onto(ink, Q) * f3(.97, .97, .95)); lit = onto(ink, Q)
        if on > 0:
            ps = []
            for i, (x, y) in enumerate(bz): a = np.clip(on * 1.7 - i / len(bz), 0, 1); c = .55 + .45 * (np.sin(i * 2 * np.pi / 4 - t * 5) > 0) if t < 11 else 1; ps.append((x, y, 9.5, a * c))
            core = blob(im * 0, ps, f3(.35, .95, 1.35), .8); hal = cv2.resize(cv2.GaussianBlur(cv2.resize(core, (BW // 8, bh // 8), interpolation=cv2.INTER_AREA), (0, 0), 3.5), (BW, bh)); im = im + core * 1.2 + hal * f3(.5, .9, 1.15) * 1.6 + GLO * (LIN * 1.6 + .002) * WARM * on * (1 - lit * .9) * (.75 - .25 * k)
        return im + k * (SKY * HZ * f3(.08, .32, .72) + SKY * LIN * f3(-.1, .2, .5) + GRD * LIN * f3(.2, .8, 1.4) * .9)
    FIN.update(gain=1.5, push=(.04, .05), dy=-235)

if SC == 'lens':
    cx, cy, ax, ay = 484, 1148, 196, 146; c_, s_ = np.cos(.10), np.sin(.10); u_, v_ = (XI - cx) * c_ + (YI - cy) * s_, -(XI - cx) * s_ + (YI - cy) * c_; GLS = np.clip((1 - (u_ / ax) ** 2 - (v_ / ay) ** 2) * 9, 0, 1)[..., None]; PAP = P([(0, 645), (800, 462), (1152, 1040), (1152, 1680), (160, 2048), (20, 1520)], 4); LENS = P([(262, 1160), (300, 1030), (480, 955), (650, 1000), (708, 1130), (700, 1235), (800, 1310), (1000, 1410), (1145, 1560), (1110, 1600), (960, 1540), (760, 1375), (620, 1335), (430, 1370), (300, 1300)], 5)
    pg = Image.new('L', (1500, 1900), 0); d_ = ImageDraw.Draw(pg); fz = ImageFont.truetype('/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrechorus-mediumitalic.otf', 46); ln = ['you came with critic eyes', 'to criticize the lines I write', 'read every line twice if you need to', 'look real close', 'every scar’s a signed reply', 'thanks for watchin’ while I rise']
    for i in range(30): d_.text((90 + (i % 3) * 14, 60 + i * 61), (ln[i % 6] + '   ' + ln[(i + 2) % 6] + '   ' + ln[(i + 4) % 6]), font=fz, fill=200)
    INK = onto(np.asarray(pg).astype(f32) / 255, [(30, 640), (800, 470), (1290, 1330), (170, 2010)]) * PAP * (1 - np.clip(LENS * 1.1, 0, 1)); BIG = {s: text_img(s, 900, 420, 300, 'chorus', 5) for _, s in C['ink']}; SPT = SP(600, 1100, 400, 1.2, 1); smp = LIN.copy()
    def frame(t):
        k = S(t, C['spot']); im = LIN * (1 - .55 * INK * (.45 + .4 * np.clip(t / 1.2, 0, 1)) * f3(1.0, .9, .75)); a = np.zeros((bh, BW, 1), f32)
        for i, (s, w) in enumerate(C['ink']):
            e = C['ink'][i + 1][0] if i + 1 < len(C['ink']) else 99; f = at(t, s, .45) * (1 - at(t, e - .1, .35))
            if f > 0: z = .92 + .07 * min(4, t - s) / 4; ox = 10 * np.sin(t * .8); a = a + onto(BIG[w], [(cx - 185 * z + ox, cy - 90 * z - 6), (cx + 185 * z + ox, cy - 90 * z + 22), (cx + 185 * z + ox, cy + 90 * z + 22), (cx - 185 * z + ox, cy + 90 * z - 6)]) * f
        g = GLS; im = (im + g * LIN * .5 * f3(.7, .95, 1.1)) * (1 - g * a * f3(1.0, .97, .92) * .94); gl = np.exp(-((u_ + 260 - (t * 95) % 900) / 46) ** 2)[..., None] * g * .05; return (im + gl) * (1 - .55 * k * (1 - SPT ** 1.0)) + k * SPT ** 1.6 * im * f3(.6, .95, 1.15) * 1.3
    FIN.update(gain=1.45, push=(.09, .07), cy=.545, dy=-110, drift=5)

if SC == 'rooster':
    RO = P([(80, 1130), (120, 1000), (220, 960), (345, 990), (480, 950), (590, 830), (636, 784), (682, 830), (692, 855), (650, 885), (650, 1000), (600, 1130), (490, 1200), (500, 1290), (575, 1320), (585, 2048), (380, 2048), (380, 1310), (440, 1290), (430, 1210), (350, 1190), (220, 1220), (140, 1225)], 3); sx, sy = 830, 838; HOR = np.exp(-(np.hypot((XI - sx) / 1.6, YI - sy) / 300) ** 1.25)[..., None]; SKY = np.clip((850 - YI) / 26, 0, 1)[..., None] * (1 - RO); FLD = np.clip((YI - 850) / 60, 0, 1)[..., None] * (1 - RO); MB = (np.exp(-((YI - 940) / 65) ** 2))[..., None] * (1 - RO); MN = cv2.GaussianBlur(q.normal(0, 1, (bh // 8, BW // 2)).astype(f32), (0, 0), sigmaX=26, sigmaY=5) * 38; rim = np.clip(RO - cv2.warpAffine(RO, f32([[1, 0, -7], [0, 1, 5]]), (BW, bh))[..., None], 0, 1)
    def frame(t):
        k = S(t, C['sun']); im = LIN * (.75 + .30 * k); o = int(t * 7); mm = cv2.resize(MN[:, 200 - o:200 - o + BW // 4], (BW, bh))[..., None]; im = im + MB * np.clip(.5 + mm, 0, 1.6) * (f3(.055, .045, .04) * (1 - k) + k * f3(.05, .11, .19))
        for a, b in C['crow']:
            d = t - a
            if 0 < d < b - a + 1.3: im = im + smoke((bh, BW), 694 * R, 856 * R, t, 300 * R, 60 * R, a, rise=60) * 0 + sum(G(700 + 60 * v + 90 * v * v, 852 - 26 * v - 24 * v * v, 12 + 46 * v, 9 + 30 * v) * max(0, 1 - v / 1.35) * f3(.48, .48, .50) for v in [d - j * .16 for j in range(int((b - a) / .16) + 1)] if 0 < v < 1.35)
        r = .5 + .5 * np.sin(np.arctan2(YI - sy, XI - sx) * 22 + t * .25)[..., None]; return im + k * (SKY * HOR * f3(.04, .26, .78) * (.72 + .28 * r) + SKY * LIN * f3(-.1, .25, .7) + G(sx, sy - 8, 30, 24) * SKY * f3(.7, 1.2, 1.5) + FLD * LIN * HOR ** .5 * f3(.1, 1.0, 1.9) * 1.5 + rim * f3(.12, .55, 1.1) * np.clip((1400 - YI) / 500, 0, 1)[..., None] * .8)
    FIN.update(gain=1.5, push=(.035, .045), dy=-215)

if SC == 'bread':
    WIN = P([(945, 0), (1152, 0), (1152, 825), (915, 735)], 2.5); LMP = SP(10, 590, 230, 1.1, 1); TAB = P([(0, 760), (330, 760), (860, 1030), (1152, 1060), (1152, 2048), (0, 2048)], 12); beam = np.clip(1.15 - np.hypot((XI - 1100) / 1000, (YI - 1000) / 800), 0, 1)[..., None]; BRD = SP(460, 1300, 260, 1.4, .8); vy = np.clip(YI / 800, 0, 1)[..., None]
    def frame(t):
        k = S(t, C['dawn']); fl = 1 + .08 * np.sin(t * 6.1) * np.sin(t * 2.2) + .03 * np.sin(t * 15); on = S(t, (.45, 1.25)) + .12 * np.exp(-((t - .38) / .07) ** 2); im = LIN * (.30 * f3(1.5, 1.15, .8) * (1 - on) + .95 * on) + on * LMP * (LIN * 2 + .002) * WARM * fl * (1 - .5 * k) + BRD * LIN * f3(.2, .55, .9) * .6 * on; st = (.35 + .65 * on) * smoke((bh, BW), 470 * R, 1290 * R, t, 560 * R, 90 * R, 1.0, rise=85) * .8 + smoke((bh, BW), 560 * R, 1330 * R, t, 480 * R, 80 * R, 4.0, rise=95) * .6
        im = im + st * f3(.13, .145, .16) * (1 + .8 * k); sky = f3(.30, .42, .62) * (1 - vy) + f3(.22, .62, 1.15) * vy; return im * (1 - WIN * k * .75) + k * (WIN * sky * (.10 + .62 * np.clip((LG - .003) * 60, 0, 1)) + TAB * beam ** 1.5 * (LIN * 4.0 + .002) * SUN * .9 + (1 - TAB) * (1 - WIN) * SP(1000, 500, 260, 1, 1.4) * (LIN * 4 + .003) * SUN * .8)
    FIN.update(gain=1.55, push=(.04, .055), dy=0)

if SC == 'bell':
    BL = P([(475, 845), (535, 845), (548, 880), (600, 905), (620, 960), (632, 1080), (690, 1165), (698, 1235), (620, 1262), (520, 1268), (518, 1288), (486, 1288), (484, 1268), (380, 1262), (300, 1245), (290, 1228), (345, 1150), (378, 1010), (384, 920), (410, 895), (465, 882)], 1.6); u8 = np.clip(LIN ** (1 / 2.2) * 255, 0, 255).astype(np.uint8); wide = cv2.dilate((BL[..., 0] > .02).astype(np.uint8), np.ones((9, 9), np.uint8)); y0, y1, x0, x1 = [int(v * R) for v in (838, 1296, 280, 706)]; best = None
    ring_ = cv2.dilate(wide, np.ones((41, 41), np.uint8)) - wide; ring_[:, int(660 * R):] = 0; r_ = ring_[y0 - 30:y1 + 30, x0 - 30:x1] > 0
    for dy in range(int(420 * R), int(640 * R), 2):
        for dx in (-160, -120, -60, 0, 30): 
            a_, b_ = LIN[y0 - 30 + dy:y1 + 30 + dy, x0 - 30 + dx if x0 - 30 + dx >= 0 else 0:], None
            if x0 - 30 + dx < 0 or y1 + 30 + dy > bh: continue
            pt = LIN[y0 - 30 + dy:y1 + 30 + dy, x0 - 30 + dx:x1 + dx]; e = np.abs(np.sqrt(pt[r_]) - np.sqrt(LIN[y0 - 30:y1 + 30, x0 - 30:x1][r_])).mean(); best = (e, dx, dy) if best is None or e < best[0] else best
    dx, dy = best[1:]; BK = LIN.copy(); a = cv2.GaussianBlur(wide.astype(f32), (0, 0), 3)[..., None]; pt = np.roll(LIN, (-dy, -dx), (0, 1)); BK = BK * (1 - a) + pt * a * .82; RPM = P([(505, 820), (560, 830), (600, 880), (640, 900), (700, 1080), (735, 1180), (740, 1320), (770, 1500), (715, 1560), (680, 1500), (690, 1330), (690, 1180), (625, 960), (560, 890), (510, 850)], 2); PV = (505 * R, 800 * R); SW = SP(500, 1080, 380); W0 = np.hypot(XI - 495, (YI - 1100) * 1.05)
    def ang(t): return sum(7.2 * np.exp(-(t - s) * .62) * np.sin((t - s) * 5.4) for s in C['rings'] if t > s)
    def frame(t):
        a = ang(t); M = cv2.getRotationMatrix2D(PV, a, 1.0); f = cv2.INTER_LINEAR; al = cv2.warpAffine(BL, M, (BW, bh), flags=f)[..., None]; b = cv2.warpAffine(LIN, M, (BW, bh), flags=f); sh = cv2.GaussianBlur(np.roll(al[..., 0], (int(26 * R), int(46 * R)), (0, 1)), (0, 0), 12)[..., None]; im = BK * (1 - .42 * sh); im = im * (1 - al) + b * al * (1 + .35 * np.sin(np.radians(a) * 9)); im = im * (1 - RPM * (1 - al * 0)) + LIN * RPM * (1 - 0) if abs(a) < .05 else im * (1 - RPM) + LIN * RPM
        g = 0
        for s in C['rings']:
            d = t - s
            if 0 < d < 2.4: r = 190 + 620 * d; g = g + np.exp(-((W0 - r) / (34 + 40 * d)) ** 2) * (1 - d / 2.4) ** 1.5
        k = S(t, [3.4, 12.5]); im = im * (1 + .55 * k * SW * f3(.5, .95, 1.3)); return im if isinstance(g, int) else im + g[..., None] * (1 - al) * (LIN * 5.5 + .004) * f3(.25, .8, 1.35) * .85
    FIN.update(gain=1.85, push=(.04, .05), dy=20)

if SC == 'boots':
    fl_ = P([(330, 1850), (560, 1690), (870, 1240), (1000, 1100), (1152, 1090), (1152, 2048), (20, 2048), (300, 1850)], 14); OUTS = P([(1045, 0), (1152, 0), (1152, 1000), (1035, 960)], 3); DR = P([(830, 0), (1045, 0), (1030, 1010), (885, 1245), (835, 1240)], 3); BT = P([(155, 1420), (205, 1120), (400, 1090), (450, 1110), (500, 1080), (690, 1040), (730, 1170), (900, 1310), (1025, 1440), (980, 1500), (760, 1500), (725, 1590), (480, 1640), (200, 1560)], 6); M_ = motes(110, (250, 700, 1150, 1700)); BM = np.clip(1.2 - np.hypot((XI - 1100) / 900, (YI - 1050) / 700), 0, 1)[..., None]
    def frame(t):
        o = S(t, C['open']); k = S(t, C['day']); fk = 1 + .04 * np.sin(t * 1.7) + .03 * np.sin(t * 2.9); vis = np.clip((XI - (1180 - 1250 * o)) / 260, 0, 1)[..., None] * .9 + .1; lit = LIN * vis; im = LIN * .16 + lit * .84 * fk; im = im * (1 + k * f3(.35, .30, .15)) + k * (OUTS * f3(.35, .55, .62) * .5 + BM * (LIN * 2.4 + .002) * f3(.5, .95, 1.25) * .9 + BT * LIN * f3(.3, .7, 1.0) * .8); return blob(im, [(x, y, z, a * o) for x, y, z, a in drift(M_, t)], BM * f3(.10, .30, .52) * (.8 + .7 * k), 1.0)
    FIN.update(gain=1.28, push=(.04, .055), dy=10)

if SC == 'bed':
    SHD = P([(942, 672), (1047, 675), (1045, 806), (930, 800)], 2); LMP = SP(990, 760, 230, 1.1, 1); WIN = P([(40, 0), (140, 0), (138, 560), (60, 575)], 5) ; cur = P([(0, 0), (365, 0), (365, 750), (0, 640)], 10); SLP = SP(630, 1720, 190, 1.4, .8); y_, x_ = YI, XI
    def frame(t):
        on = at(t, C['lamp'], .15) * (1 + .25 * np.exp(-max(0, t - C['lamp']) * 7)); k = S(t, C['day']); im = LIN * .80 + on * (SHD * f3(.18, .55, .95) * (.75 + .25 * rel) + LMP * (LIN * 5 + .003 * rel) * WARM * (1 - .6 * SHD) * (.75 - .35 * k)); sh = -260 + 1050 * k                       # the window's light crosses the bed and the floor as the minutes go by
        d = (x_ - .55 * (y_ - 900)) ; bars = sum(np.exp(-np.abs((d - (sh + o)) / 62) ** 4) for o in (0, 175)) * np.clip((y_ - 640) / 160, 0, 1) * np.clip((2100 - y_) / 500, 0, 1); im = im + bars[..., None] * (LIN * 5.0 + .002) * f3(.42, .95, 1.4) * np.clip(k * 5, 0, 1) * 1.0; return im + k * (WIN * f3(.55, .75, 1.0) * .9 + cur * LIN * f3(.9, 1.6, 2.2) * 1.3 + LIN * f3(.35, .55, .75)) + SLP * LIN * at(t, 8.7, 1.5) * f3(.4, .9, 1.3) * 1.3
    FIN.update(gain=1.65, push=(.035, .05), dy=0)

if SC == 'stairs':
    TR = [((60, 1155), 1585, 1735), ((130, 1130), 1368, 1452), ((200, 1040), 1195, 1250), ((260, 930), 1056, 1095), ((300, 910), 946, 968), ((320, 880), 850, 862), ((300, 860), 764, 774), ((320, 850), 692, 700), ((335, 830), 628, 636), ((350, 815), 574, 581), ((365, 800), 526, 532), ((380, 790), 485, 490), ((395, 780), 447, 451)]; MS = []
    for (a, b), y0, y1 in TR: h = y1 - y0; m = P([(a + h * .35, y0), (b - h * .35, y0), (b, y1), (a, y1)], max(1.2, h * .10)); sp = np.exp(-(((XI - (a + b) / 2) / ((b - a) * .62)) ** 4 + ((YI - y1) / (h * 1.1 + 34)) ** 2))[..., None]; MS.append((m, sp.astype(f32)))
    TOP = np.exp(-(np.hypot((XI - 588) / 1.25, YI - 330) / 230) ** 1.4)[..., None]; LL = LIN / (LG + .004) * .5 + .5; det = np.clip(LG / (cv2.GaussianBlur(LG[..., 0], (0, 0), 14)[..., None] + .0006), .25, 2.4); DN = set(); AC = dict(a=np.zeros((bh, BW, 3), f32)); M_ = motes(70, (300, 250, 900, 1300))
    def lay(i): m, sp = MS[i]; return m * det * f3(.050, .170, .33) * .95 + sp * (LIN * 16 + .0016 * det) * f3(.30, .85, 1.45)
    def frame(t):
        im = LIN * 2.3
        for i, s in enumerate(C['steps']):
            d = t - s
            if d > 1.6 and i not in DN: AC['a'] += lay(i) * .72; DN.add(i)
            elif d > 0 and i not in DN: im = im + lay(i) * at(t, s, .28) * (.72 + .7 * np.exp(-d * 3.0) * (d < 1.6))
        k = S(t, C['top']); im = im + AC['a'] + k * (TOP * f3(.10, .32, .62) * (.94 + .06 * np.sin(t * 2)) + TOP ** .45 * (LIN * 9) * SUN * .9); return blob(im, drift(M_, t), TOP ** .5 * f3(.08, .24, .42) * k, 1.0) if k else im
    FIN.update(gain=1.6, push=(.05, .06), dy=60)

if SC == 'kings':
    LMP = SP(70, 560, 300, 1.2, 1); BLB = P([(0, 505), (110, 480), (235, 468), (245, 478), (180, 520), (90, 552), (0, 562)], 4); WK, BKK = P([(250, 1125), (268, 1010), (258, 890), (295, 840), (345, 890), (335, 1000), (368, 1125), (310, 1145)], 3), P([(712, 1110), (740, 1000), (735, 885), (775, 836), (815, 885), (805, 1000), (826, 1110), (770, 1132)], 3); BGM = np.clip((760 - YI) / 80, 0, 1)[..., None]; FP = [(560, 250), (880, 380), (700, 160), (1000, 210), (430, 330)]; WS, BS = SP(308, 1000, 190, .8, 1.1), SP(770, 1000, 190, .8, 1.1); BRD = P([(0, 960), (215, 855), (1000, 990), (570, 1610), (0, 1420)], 10)
    def frame(t):
        s = C['lamp']; fk = 0 if t < s else 1.0 if t > s + .55 else [.5, .15, .9, .35, 1.0][min(4, int((t - s) / .13))]; a = S(t, [C['swing'][0], C['swing'][1]]); m = .5 + .5 * np.sin(t * .8); im = LIN * (.30 + .62 * fk) + LMP * LIN * WARM * .5 * fk; im = im + (WS * (LIN * 1.4) * f3(.7, .95, 1.1) * (1 - m) + BS * (LIN * 3.2 + .002) * f3(1.0, .95, .85) * m) * a * .9
        for (x, y), f0 in zip(FP, C['flashes']):
            d = t - f0
            if 0 <= d < .55: e = np.exp(-d * 9); im = blob(im, [(x, y, 26, e)], f3(.9, .95, 1.0) * .9 * BGM, 5) + (BRD * LIN * .7 + SP(x, y, 170) * BGM * .03) * f3(1.1, 1.0, .9) * e
        return im
    FIN.update(gain=1.45, push=(.045, .055), dy=10)

if SC == 'sink':
    WIN = P([(0, 735), (112, 735), (145, 960), (0, 1035)], 4); CH = P([(690, 1600), (830, 1500), (815, 1085), (870, 1080), (1152, 1120), (1152, 1740), (700, 1650)], 6); OBJ = 1; M_ = motes(60, (300, 500, 1100, 1300)); CS = SP(940, 1450, 330); fz = P([(0, 1560), (120, 1290), (680, 1330), (560, 1560), (380, 1690)], 6)
    def frame(t):
        k = S(t, C['day']); e = S(t, C['eve']); im = LIN * (1 - .42 * e) * (1 - e * f3(.42, .12, -.10)); x = -60 + 1210 * k; d = XI - x + (YI - 900) * .55; bm = (np.exp(-np.abs(d / 210) ** 3) * (1 - .55 * np.exp(-(d / 16) ** 2)))[..., None] * np.clip(1.3 - np.abs(YI - 1050) / 1000, 0, 1)[..., None]; im = im * (.62 + .10 * k) + bm * LIN * f3(.55, .95, 1.30) * 1.25 * (1 - .35 * e); im = im + WIN * f3(.10, .35, .75) * e * .8 + CS * LIN * f3(.25, .6, .95) * e * 1.2 + CH * LIN * 1.0 * S(t, [.25, .9]) * (1 - .55 * S(t, [2.6, 3.6])) * f3(.5, .95, 1.2) * (1 - e * .5)
        u = (t * .85) % 1; y = 1138 + (230 * u) ** 1.0 * u; im = blob(im, [(279, y, 4.6, .75 * (u > .06))], f3(.55, .55, .55), .8); w = (t * .85) % 1; r = 10 + 60 * w; rg = np.exp(-((np.hypot(XI - 279, (YI - 1375) * 2.6) - r) / 5) ** 2)[..., None] * (1 - w) * .05 * fz; return blob(im + rg, drift(M_, t), bm * f3(.12, .26, .36), 1.0)
    FIN.update(gain=1.15, push=(.035, .05), dy=0, shade=.9)

if SC == 'rug':
    KN = np.maximum(P([(262, 1450), (300, 1395), (380, 1392), (412, 1440), (405, 1520), (430, 1590), (405, 1640), (330, 1648), (288, 1600), (285, 1510)], 9), P([(474, 1400), (530, 1375), (600, 1395), (636, 1450), (625, 1520), (655, 1580), (630, 1625), (550, 1628), (520, 1570), (515, 1480), (478, 1440)], 9)); lo = cv2.GaussianBlur(LIN, (0, 0), 9); hm = (cv2.GaussianBlur(cv2.dilate(KN[..., 0], np.ones((25, 25), np.uint8)), (0, 0), 3) > .10).astype(np.uint8); s8 = np.clip((lo[::4, ::4] / .10) ** .5 * 255, 0, 255).astype(np.uint8); fl8 = cv2.inpaint(s8, hm[::4, ::4], 5, cv2.INPAINT_TELEA); tg = cv2.GaussianBlur((cv2.resize(fl8, (BW, bh), interpolation=cv2.INTER_CUBIC).astype(f32) / 255) ** 2 * .10, (0, 0), 10); w_ = cv2.GaussianBlur(hm.astype(f32), (0, 0), 6)[..., None]; FIX = LIN * (1 - w_) + np.clip(LIN * tg / (lo + 1e-4), 0, 1) * w_; SOFT = cv2.GaussianBlur(np.maximum(G(345, 1470, 62, 58), G(556, 1455, 62, 58)), (0, 0), 14)[..., None]; FIX = FIX * (1 + .95 * SOFT)
    SHD = P([(365, 568), (467, 568), (487, 676), (346, 678)], 2); LMP = SP(418, 700, 230, 1.1, 1.1); FARS = SP(905, 523, 60); FW = G(905, 523, 9.5, 11, 6); GLS = P([(612, 255), (1152, 265), (1152, 660), (1035, 665), (760, 690), (612, 685)], 3); RUG = SP(450, 1470, 330, 1.1, 1); BM = np.exp(-np.abs((XI - 905 + (YI - 523) * .47) / (40 + np.clip(YI - 523, 0, 2000) * .13)) ** 2.2)[..., None] * (np.clip((YI - 640) / 200, 0, 1) * np.clip((760 - XI) / 160, .16, 1))[..., None]
    def frame(t):
        f = S(t, C['far']); s = C['lamp']; k = at(t, s, .25) * (1 + .25 * np.exp(-max(0, t - s) * 6)); pu = 1 + .22 * np.sin(t * 2.0); im = FIX * 1.1 + GLS * f * (FW * f3(.35, 1.0, 1.7) + FARS ** 1.5 * f3(.02, .085, .18)) * pu; im = im + BM * f * (FIX * 5 + .0012) * f3(.45, .9, 1.3) * (.9 + .3 * S(t, [5, 8])) + RUG * f * FIX * f3(.3, .7, 1.0) * .8
        return im + k * (SHD * f3(.14, .52, .98) * (.75 + .25 * rel) + LMP * (FIX * 8 + .004 * rel) * WARM * (1 - .6 * SHD) * .62 + RUG * FIX * WARM * 1.6)
    FIN.update(gain=1.75, push=(.04, .055), dy=-225)

if SC == 'mountain':
    MT = P([(0, 850), (60, 890), (200, 790), (330, 700), (440, 620), (480, 535), (550, 508), (640, 560), (680, 610), (760, 650), (900, 760), (1062, 858), (1152, 850), (1152, 2048), (0, 2048)], 3.5); SKY = 1 - MT; WT = P([(30, 1000), (210, 992), (1152, 1000), (1152, 1560), (1050, 1500), (840, 1440), (700, 1390), (520, 1370), (380, 1310), (270, 1300), (80, 1200), (0, 1100)], 6); PEAK = P([(200, 960), (330, 700), (440, 620), (480, 535), (550, 508), (640, 560), (760, 650), (900, 760), (1040, 860), (900, 960)], 8); SX = Y * 0; HZ = np.exp(-(np.hypot((XI - 880) / 1.7, YI - 780) / 330) ** 1.3)[..., None]; lit_ = np.clip((XI - 420) / 420, 0, 1)[..., None]; skyfill = cv2.GaussianBlur(LIN, (0, 0), 30); SRC = LIN * SKY + np.roll(LIN, int(-430 * R), 0) * 0 + skyfill * MT; n1 = cv2.resize(cv2.GaussianBlur(q.normal(0, 1, (bh // 4 + 500, BW // 4)).astype(f32), (0, 0), sigmaX=9, sigmaY=2), (BW, bh + 2000)) * 14
    RA = [(q.uniform(-50, 1250), q.uniform(0, 2048), q.uniform(1500, 2300), q.uniform(26, 60)) for _ in range(150)]
    def ph(t, p): u = (t / 9 + p) % 1; d = (u - .5) * 120; return cv2.remap(SRC, (X - d).astype(f32), (Y - d * .10).astype(f32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), 1 - abs(2 * u - 1)
    def frame(t):
        a, wa = ph(t, 0); b, wb = ph(t, .5); sky = a * wa + b * wb; o = int(t * 60); w = cv2.remap(LIN, X, (Y + n1[1400 - o:1400 - o + bh] * 6).astype(f32), cv2.INTER_LINEAR); im = sky * SKY + (LIN * (1 - WT) + w * WT) * MT; k = S(t, C['gold']); im = im * (.80 + .35 * k); r = max(0, 1 - max(0, t - C['rain'][1] + 1.5) / 1.5)
        im = im + k * (SKY * (sky * f3(-.35, .55, 1.9) + HZ * f3(.02, .24, .70)) + PEAK * lit_ * LIN * f3(.35, 1.9, 3.6) * 1.0 + WT * w * f3(-.3, .75, 2.0) + (1 - WT) * MT * LIN * f3(.05, .45, .85))
        if r > 0:
            l = np.zeros((bh, BW), np.uint8)
            for x, y, v, n in RA: yy = (y + v * t) % 2150 - 80; cv2.line(l, (int((x - yy * .05) * R * 8), int(yy * R * 8)), (int((x - (yy + n) * .05) * R * 8), int((yy + n) * R * 8)), 110, 1, cv2.LINE_AA, 3)
            im = im + l.astype(f32)[..., None] / 255 * f3(.16, .15, .14) * r
        return im
    FIN.update(gain=1.45, push=(.03, .03), dy=-200, near0=.5)

if SC == 'clock':
    CK = P([(300, 860), (330, 790), (360, 735), (420, 740), (440, 670), (500, 632), (640, 632), (700, 670), (740, 745), (800, 735), (850, 800), (858, 905), (840, 985), (890, 1120), (860, 1300), (790, 1380), (798, 1470), (770, 1478), (700, 1405), (560, 1430), (430, 1405), (380, 1478), (352, 1466), (380, 1370), (300, 1260), (288, 1100), (325, 960)], 2.5); BGC = cv2.inpaint(np.clip(LIN[::4, ::4] ** (1 / 2.2) * 255, 0, 255).astype(np.uint8), (cv2.resize(CK, (LIN[::4, ::4].shape[1], LIN[::4, ::4].shape[0])) > .05).astype(np.uint8), 6, cv2.INPAINT_TELEA); BGC = (cv2.resize(BGC, (BW, bh), interpolation=cv2.INTER_CUBIC).astype(f32) / 255) ** 2.2; BASE = LIN * (1 - CK) + BGC * CK; WIN = P([(0, 0), (175, 0), (172, 712), (0, 722)], 6); FACE = np.clip((1 - (((XI - 577) / 245) ** 2 + ((YI - 1128) / 250) ** 2)) * 8, 0, 1)[..., None]; DAY = np.clip(1.2 - np.hypot((XI - 0) / 1100, (YI - 900) / 1100), 0, 1)[..., None]; W0 = np.hypot(XI - 577, YI - 830)
    def frame(t):
        rg = sum(at(t, a, .12) * (1 - at(t, b - .25, .5)) for a, b in C['ring']); k = S(t, C['dawn']); im = BASE.copy()
        if rg > .01: n = 3; acc = 0; alp = 0; ph_ = t * 2 * np.pi * 13
        else: n = 1
        fr = 0; al = 0
        for j in range(n): p = ((t * 13 + j / 3 * .8) * 2 * np.pi) if rg > .01 else 0; A_ = rg if rg > .01 else 0; M = cv2.getRotationMatrix2D((577 * R, 1470 * R), 1.0 * A_ * np.sin(p), 1); M[0, 2] += 3.2 * A_ * np.sin(p + .7); M[1, 2] -= 2.4 * A_ * abs(np.sin(p * .5)); fr = fr + cv2.warpAffine(LIN * CK, M, (BW, bh), flags=cv2.INTER_LINEAR) / n; al = al + cv2.warpAffine(CK, M, (BW, bh), flags=cv2.INTER_LINEAR)[..., None] / n
        im = im * (1 - al) + fr
        if rg > .01:
            u = (t * 1.9) % 1; g = sum(np.exp(-((W0 - 230 - 470 * ((u + o) % 1)) / 26) ** 2) * (1 - (u + o) % 1) for o in (0, .5)) * np.clip((980 - YI) / 160, 0, 1); im = im + g[..., None] * (1 - al) * (LIN * 5 + .006) * f3(1.1, .85, .6) * rg * .8
        im = im + FACE * fr * .25; return im * (1 - .1 * k) + k * (WIN * f3(.20, .52, .95) * (.12 + .33 * rel) + DAY * (im * 5.5 + .002) * SUN * .85)
    FIN.update(gain=2.0, push=(.04, .05), dy=-100, shade=.5)

def full(t): return finish(frame(t).astype(f32), t, T, C, None, **FIN)
if __name__ == '__main__': sys.exit(run(full, C, sys.argv))
