#!/usr/bin/env python3
"""Lost It in the Paperwork Short: the calendar with the red circle comes off the wall and gets buried under bills and junk mail. scene_calendar.py CFG.json"""
import sys, json
from scene_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); rng = np.random.default_rng(2); TB = 1440
nz = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(f32), (0, 0), 3) * 14; lt = np.exp(-(np.abs(XG * .8 + YG * .5 - 1080) / 520) ** 3)
wall = (f32([96, 122, 118]) * (.48 + .55 * lt[..., None])) + nz[..., None] * .6
gr = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(f32), (0, 0), sigmaX=90, sigmaY=1.4) * 130; wood = f32([46, 82, 128]) * (.80 + .30 * np.exp(-((XG - 640) / 480) ** 2))[..., None] + gr[..., None] * f32([.6, .9, 1.1]); wood *= np.clip(1.15 - (YG - TB) / 900, .6, 1.2)[..., None]
FR = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; bf = lambda z: ImageFont.truetype(FR if __import__('os').path.exists(FR) else FB, z)
def cal(d, k, im):
    d.rounded_rectangle([0, 0, 380 * k - 1, 430 * k - 1], 10 * k, fill=(250, 247, 238, 255)); d.rounded_rectangle([0, 0, 380 * k - 1, 84 * k], 10 * k, fill=(44, 70, 88, 255)); d.rectangle([0, 60 * k, 380 * k, 84 * k], fill=(44, 70, 88, 255))
    for x in range(40, 380, 60): d.ellipse([(x - 7) * k, 8 * k, (x + 7) * k, 22 * k], fill=(210, 214, 216, 255))
    for i, s in enumerate('SMTWTFS'): d.text(((36 + 51.5 * i) * k, 52 * k), s, font=bf(26 * k), fill=(240, 240, 236, 255), anchor='mm')
    for i in range(31):
        r, c_ = divmod(i + 2, 7); d.text(((36 + 51.5 * c_) * k, (122 + 63 * r) * k), str(i + 1), font=bf(27 * k), fill=(70, 72, 76, 255), anchor='mm')
CAL = drawn(380, 430, cal); RX, RY = 36 + 51.5 * 5, 122 + 63 * 2     # the circled day
def env(w, h, col, label, lc, stamp=None, win=False):
    def fn(d, k, im):
        d.rounded_rectangle([0, 0, w * k - 1, h * k - 1], 7 * k, fill=col + (255,), outline=tuple(int(c * .72) for c in col) + (255,), width=2 * k)
        if win: d.rounded_rectangle([34 * k, (h - 92) * k, 230 * k, (h - 32) * k], 6 * k, fill=(222, 230, 236, 255), outline=(150, 160, 168, 255), width=2 * k); [d.line([50 * k, (h - y) * k, (200 - y % 40) * k, (h - y) * k], fill=(120, 128, 136, 255), width=4 * k) for y in (76, 62, 48)]
        z = 62
        while d.textlength(label, font=bf(z * k)) > (w - 60) * k: z -= 2
        d.text((w * k / 2, (62 if win else h / 2) * k), label, font=bf(z * k), fill=lc + (255,), anchor='mm')
    return drawn(w, h, fn)
E_ = [env(440, 230, (244, 243, 238), 'ELECTRIC BILL', (40, 60, 90), win=True), env(430, 220, (240, 236, 226), 'WATER BILL', (30, 90, 130), win=True), env(470, 250, (252, 214, 70), 'YOU MAY ALREADY BE A WINNER!', (180, 24, 24)), env(420, 240, (226, 74, 52), '$5 OFF PIZZA', (255, 248, 226)), env(450, 230, (90, 160, 96), 'FINAL OFFER (AGAIN)', (255, 255, 246))]
def ease(p): return p * p * (3 - 2 * p)
def frame(t):
    im = wall.copy(); m_ = np.clip((YG - TB) / 3, 0, 1)[..., None]; f, m = place(.77 + .03 * t / T, 395, 1130); lit = warm(f, .74 + .20 * ease(min(1, max(0, (t - C['down']) / 5)))); cold = cool(f, .86); q = sm((t - C['down']) / 3); f = cold * (1 - q) + lit * q
    sp, al = CAL; sp = sp.copy(); arc = min(1, max(0, (t - C['circle'][0]) / (C['circle'][1] - C['circle'][0]))) if t >= C['circle'][0] else 0; cv2.ellipse(sp, (int(RX * 8), int(RY * 8)), (31 * 8, 28 * 8), -70, 0, 385, (30, 24, 214), 6, cv2.LINE_AA, 3)
    if arc > 0: cv2.ellipse(sp, (int(RX * 8), int(RY * 8)), (31 * 8, 28 * 8), -70, 0, 385 * arc, (30, 24, 235), 10, cv2.LINE_AA, 3)
    x0, y0 = 850, 985; p = (t - C['down']) / 1.25; nail = lambda: (cv2.circle(im, (x0 * 8, 762 * 8), 7 * 8, (60, 66, 70), -1, cv2.LINE_AA, 3))
    if p > 0: nail()
    if p <= 0: sprite(im, sp, al, x0, y0, 1.6 * np.sin(t * 1.5) * np.exp(-t * .25), 1, .45)
    im = im * (1 - m) + f * m; wd = wood; im = im * (1 - m_) + wd * m_; im = im * (1 - np.exp(-np.clip(YG - TB, 0, None) / 26)[..., None] * m_ * .35)
    if p > 0:
        e = ease(min(1, p)); x, y = x0 + (700 - x0) * e ** 3, y0 - 60 * np.sin(np.pi * min(1, p * 1.6)) * (p < .625) + (1575 - y0) * e ** 1.5; a_ = 9 * e; sq = 1 - .42 * e
        s2 = cv2.resize(sp, (380, int(430 * sq)), interpolation=cv2.INTER_AREA); a2 = cv2.resize(al, (380, int(430 * sq)), interpolation=cv2.INTER_AREA); sprite(im, s2, a2, x, y, a_, 1.06, .45)
    for (t0, sx), (s, a), (ex, ey, an) in zip(C['mail'], E_, ((520, 1650, -7), (800, 1610, 10), (470, 1540, 4), (790, 1530, -8), (640, 1625, 3))):
        u = (t - t0) / .62
        if u > 0: e = min(1, u) ** 1.7; xx, yy = sx + (ex - sx) * min(1, u), 900 + (ey - 900) * e; fl = 1 - .30 * e; s3 = cv2.resize(s, (a.shape[1], int(a.shape[0] * fl)), interpolation=cv2.INTER_AREA); a3 = cv2.resize(a, (a.shape[1], int(a.shape[0] * fl)), interpolation=cv2.INTER_AREA) * min(1, u * 5); sprite(im, s3, a3, xx, yy, an + (1 - min(1, u)) * 38, 1.05, .5)
    return words(zoom(im, 1.0 + .035 * t / T, 560, 1300) * (1 - SHADE * .8), t, C)
sys.exit(run(frame, C, sys.argv))
