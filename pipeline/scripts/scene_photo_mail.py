#!/usr/bin/env python3
"""Lost It in the Paperwork, photo version: a calendar page with a red circle gets slid under a pile of bills and junk mail."""
import sys, json
from photo_kit import *
C = json.load(open(sys.argv[1])); T = C['dur']; fit(C['cards']); P = plate('mail_table.jpg'); HZ, FC, CH = -66, 2600, 26.3
PILE = cut(P, [(1200, 700), (590, 830), (640, 900), (548, 915), (400, 990), (405, 1065), (640, 1135), (535, 1180), (545, 1215), (630, 1275), (760, 1355), (720, 1372), (780, 1400), (705, 1430), (715, 1470), (800, 1530), (768, 1550), (815, 1590), (960, 1630), (1170, 1800), (1260, 1775), (1310, 1815), (1455, 1770), (1455, 700)])
PEN = cut(P, [(0, 2095), (225, 2020), (390, 1978), (484, 1976), (425, 2008), (245, 2062), (185, 2090), (0, 2150)], 7)
cs = cv2.GaussianBlur(np.random.default_rng(3).normal(0, 1, (900, 840)).astype(f32), (0, 0), 1.0) * 5; big = cv2.GaussianBlur(np.random.default_rng(5).normal(0, 1, (900, 840)).astype(f32), (0, 0), 70) * 900
pg = Image.new('RGB', (840 * 2, 900 * 2), (236, 233, 226)); d = ImageDraw.Draw(pg); fb = lambda z: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', z); G0, G1 = 60, 1620; cw = (G1 - G0) / 7; rh = 250
d.text((G0 + 6, 150), 'JUNE', font=font(150), fill=(58, 62, 70), anchor='lm')
for i, s in enumerate(('SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT')): d.text((G0 + cw * (i + .5), 300), s, font=fb(44), fill=(120, 124, 132), anchor='mm')
for i in range(8): d.line([G0 + cw * i, 340, G0 + cw * i, 340 + rh * 5], fill=(168, 170, 174), width=4)
for j in range(6): d.line([G0, 340 + rh * j, G1, 340 + rh * j], fill=(168, 170, 174), width=4)
for n in range(30): r_, c_ = divmod(n + 2, 7); d.text((G0 + cw * c_ + 26, 340 + rh * r_ + 24), str(n + 1), font=fb(76), fill=(66, 70, 78), anchor='lt')
r_, c_ = divmod(17 + 2, 7); CXY = ((G0 + cw * c_ + 78) / 2, (340 + rh * r_ + 70) / 2); PG = (np.asarray(pg.resize((840, 900), Image.LANCZOS))[..., ::-1].astype(f32) + cs[..., None] + big[..., None] * .10) / 255; PG = np.clip(PG, 0, 1) ** 2.2
fold = 1 - .10 * np.exp(-((np.arange(840) - 420) / 5) ** 2) + .05 * np.exp(-((np.arange(840) - 434) / 9) ** 2); PG *= fold[None, :, None]
AL = np.zeros((900, 840), f32); AL[2:-2, 2:-2] = 1; ill = cv2.GaussianBlur(L_(P)[..., 0], (0, 0), 60); wm = np.exp(-(np.hypot((XI - 250) / 900, (YI - 1400) / 1000)) ** 2); ILL = (ill * .55 + .055 + .10 * wm)[..., None] * f32([.93, 1.0, 1.05]) * 2.55
SW_, SH_ = 13.4, 14.4; proj = lambda x, z: ((727.5 + FC * x / z) * K, (HZ + FC * CH / z) * K)
def ring(a):                           # hand-drawn red marker, a bit more than one turn
    im = np.zeros((900, 840), np.uint8); n = 120; th = np.linspace(-2.2, -2.2 + 2 * np.pi * 1.12, n); rr = np.linspace(1.0, 1.13, n); p = np.stack([CXY[0] + np.cos(th) * 88 * rr + 5 * np.sin(th * 2), CXY[1] + np.sin(th) * 72 * rr], 1)[:max(2, int(n * a))]
    cv2.polylines(im, [np.int32(p * 16)], False, 255, 13, cv2.LINE_AA, 4); return cv2.GaussianBlur(im.astype(f32) / 255, (0, 0), .8)[..., None]
def pose(t):                           # x, z (cm), angle, lift
    ks = C['path']; ts = [k[0] for k in ks]; v = []
    for j in range(1, 5):
        i = max(0, min(len(ks) - 2, sum(t >= q for q in ts) - 1)); u = np.clip((t - ts[i]) / (ts[i + 1] - ts[i]), 0, 1); u = u * u * (3 - 2 * u); v.append(ks[i][j] * (1 - u) + ks[i + 1][j] * u)
    return v
def frame(t):
    x, z, an, lift = pose(t); a = np.radians(an); c = np.array([[-SW_ / 2, SH_ / 2], [SW_ / 2, SH_ / 2], [SW_ / 2, -SH_ / 2], [-SW_ / 2, -SH_ / 2]]); R = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); w = c @ R.T + [x, z]; q0 = f32([proj(*p) for p in w]); q1 = q0 - f32([0, lift * 60 * K]); src = f32([[0, 0], [840, 0], [840, 900], [0, 900]])
    s0, s1 = C['circle']; k = 1. if t < s0 - .15 else 0.; rg = ring(np.clip((t - .30) / 1.0, 0, 1)) if t > .30 else ring(1) * 0; mk = PG * (1 - rg * .90) + rg * PG * f32([.07, .05, .80]) * 1.0
    if s0 <= t < s1: r2 = ring((t - s0) / (s1 - s0)); mk = mk * (1 - r2 * .5) + r2 * .5 * PG * f32([.03, .02, .80])
    H1 = cv2.getPerspectiveTransform(src, q1); S = cv2.warpPerspective(mk, H1, (BW, BH), flags=cv2.INTER_AREA); al = cv2.GaussianBlur(cv2.warpPerspective(AL, H1, (BW, BH), flags=cv2.INTER_AREA), (0, 0), .7); a0 = cv2.warpPerspective(AL, cv2.getPerspectiveTransform(src, q0), (BW, BH))
    sh = cv2.GaussianBlur(np.roll(np.roll(a0, int(5 + 26 * lift), 1), int(4 + 16 * lift), 0), (0, 0), 4 + 16 * lift); under = cv2.GaussianBlur(np.roll(np.roll(PILE, -10, 1), 12, 0), (0, 0), 13); pn = cv2.GaussianBlur(np.roll(np.roll(PEN, 5, 1), 9, 0), (0, 0), 5)
    im = P * (1 - .55 * sh * (1 - PILE))[..., None]; sheet = S * ILL * (1 - .62 * under * (1 - min(1, lift)))[..., None] * (1 - .55 * pn)[..., None]; k = (al * (1 - PILE) * (1 - PEN))[..., None]; im = im * (1 - k) + sheet * k
    g = sm((t - C['warm']) / 2.2); im = im * (1 + g * .55 * wm[..., None] * f32([.55, .95, 1.35])); return finish(im, t, T, C, gain=1.42, push=(.030, .045), drift=6, shade=.7)
sys.exit(run(frame, C, sys.argv))
