#!/usr/bin/env python3
"""Book Shorts, serious look: a close-up of the real printed page in real light, one continuous glide, then the real cover on a table. scene_page.py CFG.json
cfg: pages = two lists of paragraphs (exact book text; {n|words} marks the n-th lit phrase), focus = [[time in, x page, ...]], shadow = wind chime, cover = book number"""
import sys, json, re, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from story_text import run, W, H, FPS, sm
C = json.load(open(sys.argv[1])); T = C['dur']; f32 = np.float32; rng = np.random.default_rng(21); A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FD = '/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrepagella-'; F = lambda s, z: ImageFont.truetype(FD + s + '.otf', z)
PW, PH, Z, LH, X0, CW = 1220, C.get('page_h', 4200), C.get('size', 80), C.get('lead', 118), 145, 935
ink = Image.new('L', (PW * 2, PH), 0); d = ImageDraw.Draw(ink); body = F('regular', Z); words = []      # (phrase, x0, y0, x1, y1)
for p, paras in enumerate(C['pages']):
    y = 230; ox = p * PW + X0; d.text((ox + CW / 2, 120), C['head'][p], font=F('italic', 46), fill=150, anchor='mm'); first = True
    for para in paras:
        toks = []; ph = 0
        for part in re.split(r'(\{\d+\|[^}]*\})', para):
            m = re.match(r'\{(\d+)\|([^}]*)\}', part); toks += [(int(m[1]) if m else 0, w) for w in (m[2] if m else part).split()]
        x = 0 if (first and C.get('cont', [1, 1])[p]) else 70; first = False; line = []; sp = d.textlength(' ', font=body)
        def flush(line, last):          # justified lines, like the printed book
            wd = sum(d.textlength(w, font=body) for _, w, _ in line); n = len(line) - 1; st = line[0][2]; gap = sp if last or n < 1 else min((CW - st - wd) / n, sp * 2.1); xx = st
            for q, w, _ in line: L = d.textlength(w, font=body); d.text((ox + xx, y), w, font=body, fill=255); words.append((q, ox + xx, y - 12, ox + xx + L, y + LH - 22)); xx += L + gap
        for q, w in toks:
            L = d.textlength(w, font=body)
            if line and x + L > CW: flush(line, False); y += LH; line = []; x = 0
            line.append((q, w, x)); x += L + sp
        flush(line, True); y += LH
INK = cv2.GaussianBlur(np.asarray(ink).astype(f32) / 255, (0, 0), .7); INK *= .93 + .07 * np.clip(cv2.GaussianBlur(rng.normal(0, 1, INK.shape).astype(f32), (0, 0), 1.2) * 2, -1, 1)      # printed ink is never perfectly even
fib = cv2.GaussianBlur(rng.normal(0, 1, INK.shape).astype(f32), (0, 0), 1.1) * 3.4 + cv2.GaussianBlur(rng.normal(0, 1, INK.shape).astype(f32), (0, 0), sigmaX=7, sigmaY=2) * 9 + cv2.GaussianBlur(rng.normal(0, 1, INK.shape).astype(f32), (0, 0), 60) * 130
g = np.abs(np.arange(PW * 2, dtype=f32) - PW); gut = 1 - .62 * np.exp(-(g / 46) ** 1.1) - .16 * np.exp(-(g / 210) ** 2) + .05 * np.exp(-((g - 330) / 170) ** 2)       # the curve into the spine
PAPER = (f32([222, 236, 244])[None, None] + fib[..., None]) * gut[None, :, None]; INKC = f32([34, 30, 30])
PH_ = sorted({w[0] for w in words} - {0}); tm = {int(k): v for k, v in C['read'].items()}; WT = []
for q in PH_:
    ws = [w for w in words if w[0] == q]; a, b = tm[q]; n = np.array([w[3] - w[1] for w in ws]); s = np.concatenate([[0], np.cumsum(n)[:-1]]) / n.sum(); WT += [(w, a + (b - a) * v, tm[q][0]) for w, v in zip(ws, s)]
    print('phrase', q, 'lines', len({w[2] for w in ws}), 'centre', round(np.mean([w[1] for w in ws] + [w[3] for w in ws])), round((min(w[2] for w in ws) + max(w[4] for w in ws)) / 2))
CEN = {q: ((PW * (0 if [w for w in words if w[0] == q][0][1] < PW else 1)) + X0 + CW / 2, (min(w[2] for w in words if w[0] == q) + max(w[4] for w in words if w[0] == q)) / 2) for q in PH_}
order = sorted(PH_, key=lambda q: tm[q][0])
def cam(t):                            # one glide: always easing toward the phrase being read
    x, y = CEN[order[0]]
    for a, b in zip(order, order[1:]):
        t1 = tm[b][0]; du = 1.15 if abs(CEN[a][0] - CEN[b][0]) > 200 else .85; e = np.clip((t - t1 + du * .72) / du, 0, 1); e = e * e * e * (e * (6 * e - 15) + 10); x += (CEN[b][0] - CEN[a][0]) * e; y += (CEN[b][1] - CEN[a][1]) * e
    return x, y
# ---- the chime, seen only as a shadow
dt = 1 / 240; N = int((T + 3) / dt); TH = np.zeros((N, 6), f32); th = np.full(6, .06); om = np.zeros(6); LP = np.array([1.0, .86, .74, .84, .97, 1.6])
for i in range(N):
    t = i * dt - 2.5; gu = sum(v * np.exp(-((t - c) / w) ** 2) for c, v, w in C['gusts']); om += (-9.8 / LP * th * 1.9 - (.9 + 1.6 * (gu < .05)) * om + gu * (1.5 * np.sin(t * 2.4 + np.arange(6) * .9) + .9 * np.sin(t * 5.1 + np.arange(6) * 1.7))) * dt; th += om * dt; TH[i] = th
MODE = C.get('light', 'chime')        # chime: window sun + wind chime shadow | phone: dark room, phone glow, then morning | leaves: outdoors under a tree
if MODE == 'leaves':
    def leaves(n, zr, bl, seed):
        q = np.random.default_rng(seed); m = np.zeros((1300, 860), np.uint8)
        for _ in range(n):
            bx, by, an = q.uniform(-60, 920), q.uniform(-60, 1360), q.uniform(0, 6.28); L = q.uniform(120, 230) * zr; cv2.line(m, (int(bx), int(by)), (int(bx + np.cos(an) * L), int(by + np.sin(an) * L)), 200, max(1, int(3 * zr)), cv2.LINE_AA)
            for k in range(9): u = k / 9 * L; a2 = an + (1 if k % 2 else -1) * q.uniform(.5, 1.0); lx = q.uniform(26, 44) * zr; cv2.ellipse(m, (int((bx + np.cos(an) * u + np.cos(a2) * lx) * 16), int((by + np.sin(an) * u + np.sin(a2) * lx) * 16)), (int(lx * 16), int(lx * .42 * 16)), np.degrees(a2), 0, 360, 255, -1, cv2.LINE_AA, 4)
        return cv2.GaussianBlur(m.astype(f32) / 255, (0, 0), bl)
    LV = [leaves(26, 1.0, 5.5, 3), leaves(15, 1.7, 13, 8)]
def shadow(t):
    if MODE == 'phone': return np.zeros((1, 1, 1), f32)
    if MODE == 'leaves':
        o = 0
        for j, (m, a1, sp_) in enumerate(((LV[0], 9, 1.15), (LV[1], 17, .8))): an = .8 * np.sin(t * sp_ + j) + .4 * np.sin(t * sp_ * 2.3 + j); M = cv2.getRotationMatrix2D((430, -300), an * .9, 1); M[0, 2] += -160 + a1 * np.sin(t * sp_ + 1.3 * j) - 7 * t; M[1, 2] += -120 + a1 * .5 * np.sin(t * sp_ * 1.4 + j) - 5 * t; o = np.maximum(o, cv2.warpAffine(m, M, (540, 960), borderMode=cv2.BORDER_REFLECT) * (1 if j == 0 else .8))
        return cv2.resize(o, (W, H))[..., None]
    m = np.zeros((960, 900), np.uint8); a = TH[min(N - 1, int((t + 2.5) / dt))]; fall = max(0, t - C['fall']); yy = 900 * fall * fall; tilt = fall * .5; cx, cy = 372 + 16 * a[:5].mean() + 40 * fall, 62 + yy; S = lambda v: int(round(v * 16))
    if fall == 0: [cv2.line(m, (S(372), S(-40)), (S(cx + s * 92), S(cy)), 190, 2, cv2.LINE_AA, 4) for s in (-1, 1)]
    cv2.ellipse(m, (S(cx), S(cy)), (S(112), S(17)), tilt * 57, 0, 360, 255, -1, cv2.LINE_AA, 4)
    for k, (dx, ln) in enumerate(((-88, 330), (-45, 400), (0, 460), (45, 400), (88, 330))):
        q = a[k] * 1.5 + tilt * (k - 2) * .5; s_ = np.array([np.sin(q), np.cos(q)]); p0 = np.array([cx + dx, cy + 12]); p1 = p0 + s_ * 46; p2 = p1 + s_ * ln; cv2.line(m, (S(p0[0]), S(p0[1])), (S(p1[0]), S(p1[1])), 150, 1, cv2.LINE_AA, 4); cv2.line(m, (S(p1[0]), S(p1[1])), (S(p2[0]), S(p2[1])), 255, 17, cv2.LINE_AA, 4)
    q = a[5] * 1.6; p0 = np.array([cx, cy + 10]); p1 = p0 + np.array([np.sin(q), np.cos(q)]) * 610; cv2.line(m, (S(p0[0]), S(p0[1])), (S(p1[0]), S(p1[1])), 120, 1, cv2.LINE_AA, 4); cv2.ellipse(m, (S(p1[0]), S(p1[1])), (S(20), S(36)), -q * 57, 0, 360, 255, -1, cv2.LINE_AA, 4)
    y = np.linspace(0, 1, 960, dtype=f32)[:, None]; m = m.astype(f32) / 255; sharp, soft = cv2.GaussianBlur(m, (0, 0), 6.5), cv2.GaussianBlur(m, (0, 0), 17); m = sharp * (1 - y) + soft * y       # further from the page = softer
    return cv2.resize(cv2.warpAffine(m, f32([[1, -.16, 30], [0, 1, 0]]), (900, 960))[:, :540], (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
XG, YG = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32)); FY = C.get('fy', 800)
sun = np.clip(1.06 - .20 * (XG / W) - .30 * np.clip((YG - 1100) / 820, 0, 1) ** 1.4 - .22 * np.clip((330 - YG) / 330, 0, 1) ** 1.6, .2, 1.1)[..., None] * f32([.86, .97, 1.04]); hot = np.exp(-(((XG - 430) / 760) ** 2 + ((YG - FY) / 620) ** 2))[..., None]
def lit(t):                            # the room light on the page
    if MODE == 'chime': return sun * .78 + hot * .30
    if MODE == 'leaves': return (sun * .86 + hot * .26) * f32([1.0, 1.0, 1.0])
    on = 1 - sm((t - C['phone_off']) / .30); pu = 1 + .16 * sum(np.exp(-((t - a) / .16) ** 2) + .7 * np.exp(-((t - a - .34) / .16) ** 2) for a in C.get('buzz', [])); day = sm((t - C['phone_off'] - .15) / .9)
    return f32([.085, .058, .044]) + PG * on * pu + (sun * .74 + hot * .34) * f32([.80, .96, 1.08]) * day * DAYX
_d = np.hypot((XG - 700) * .92, YG - 1010); PG = (np.exp(-(_d / 760) ** 2.1) * 1.02)[..., None] * f32([1.06, .93, .78]); DAYX = np.clip(1.15 - (XG * .5 + YG * .22) / 1500, .35, 1.1)[..., None]
dof = np.clip((np.abs(YG - FY) - C.get('sharp', 330)) / 330, 0, 1)[..., None]
# ---- the real cover, lying on a dark table in the same light
cov = cv2.imread(A + f"/assets/book_covers/book{C['cover']}.jpg"); BH = 1060; BW = int(cov.shape[1] * BH / cov.shape[0]); cov = cv2.resize(cov, (BW, BH), interpolation=cv2.INTER_AREA).astype(f32)
gx = np.arange(BW, dtype=f32); cov *= (1 - .34 * np.exp(-((gx - 25) / 6) ** 2) + .10 * np.exp(-((gx - 36) / 7) ** 2))[None, :, None]; cov += cv2.GaussianBlur(rng.normal(0, 1, (BH, BW)).astype(f32), (0, 0), 1)[..., None] * 3       # hinge crease and cloth-like grain
gr = cv2.GaussianBlur(rng.normal(0, 1, (H + 200, W + 200)).astype(f32), (0, 0), sigmaX=1.6, sigmaY=120) * 105 + cv2.GaussianBlur(rng.normal(0, 1, (H + 200, W + 200)).astype(f32), (0, 0), sigmaX=16, sigmaY=300) * 700; TABLE = np.clip(f32([24, 36, 54])[None, None] + gr[..., None] * f32([.32, .48, .70]), 4, 120)
if C.get('table') == 'linen': TABLE = np.clip((84 + cv2.GaussianBlur(rng.normal(0, 1, (H + 200, W + 200)).astype(f32), (0, 0), sigmaX=9, sigmaY=.8) * 16 + cv2.GaussianBlur(rng.normal(0, 1, (H + 200, W + 200)).astype(f32), (0, 0), sigmaX=.8, sigmaY=9) * 16 + cv2.GaussianBlur(rng.normal(0, 1, (H + 200, W + 200)).astype(f32), (0, 0), 60) * 1500)[..., None] * f32([.98, 1.0, 1.02]), 20, 150)
if C.get('table') == 'stone': TABLE = np.clip((104 + cv2.GaussianBlur(rng.normal(0, 1, (H + 200, W + 200)).astype(f32), (0, 0), 1.2) * 34 + cv2.GaussianBlur(rng.normal(0, 1, (H + 200, W + 200)).astype(f32), (0, 0), 5) * 60 + cv2.GaussianBlur(rng.normal(0, 1, (H + 200, W + 200)).astype(f32), (0, 0), 50) * 620)[..., None] * f32([.92, .99, 1.04]), 20, 170)
def closing(t):
    u = (t - C['end']) / (T - C['end']); s = 1 + .035 * u; an = -4.2 + 1.2 * u; M = cv2.getRotationMatrix2D((BW / 2, BH / 2), an, s); M[0, 2] += 540 - BW / 2; M[1, 2] += 1060 - BH / 2; im = TABLE[100:100 + H, 100:100 + W].copy()
    a = cv2.warpAffine(np.ones((BH, BW), f32), M, (W, H), flags=cv2.INTER_LINEAR); sh = lambda dx, dy, b: cv2.GaussianBlur(cv2.warpAffine(a, f32([[1, 0, dx], [0, 1, dy]]), (W, H)), (0, 0), b)[..., None]
    im *= (1 - .55 * sh(46, 60, 34)) * (1 - .5 * sh(14, 18, 8))
    for k in range(16, 0, -1): b = cv2.warpAffine(a, f32([[1, 0, k * .8], [0, 1, k]]), (W, H))[..., None]; im = im * (1 - b) + b * (f32([150, 176, 190]) * (.62 + .10 * (k % 3)))      # page edges
    im = im * (1 - a[..., None]) + cv2.warpAffine(cov, M, (W, H), flags=cv2.INTER_AREA) * a[..., None]; gl = np.exp(-((XG * .75 + YG * .5 - 560 - 420 * u) / 230) ** 2)[..., None]
    if MODE == 'leaves': im = im * (1 - shadow(t) * .42)
    return im * (sun * .55 + hot * .55 + .12) + gl * a[..., None] * f32([26, 38, 46]) * .55
def frame(t):
    x, y = cam(t); e = sm((t - C['end'] + .45) / .75)
    if e < 1:
        bx0, by0 = int(max(0, x - 760)), int(max(0, y - 1150)); bx1, by1 = int(min(PW * 2, x + 760)), int(min(PH, y + 1750)); st = np.full((by1 - by0, bx1 - bx0), .30, f32)
        for w, tw, _ in WT:
            k = sm((t - tw + .12) / .22); nxt = [tm[q][0] for q in order if tm[q][0] > tm[w[0]][0]]; k *= 1 - .62 * sm((t - nxt[0] + .35) / .5) if nxt else 1
            if k > 0: a_, b_, c_, d_ = [int(v) for v in (w[1] - 14 - bx0, w[2] - by0, w[3] + 14 - bx0, w[4] - by0)]; st[max(b_, 0):max(d_, 0), max(a_, 0):max(c_, 0)] = np.maximum(st[max(b_, 0):max(d_, 0), max(a_, 0):max(c_, 0)], .30 + .70 * k)
        i = (INK[by0:by1, bx0:bx1] * cv2.blur(st, (9, 9)))[..., None]; tx = PAPER[by0:by1, bx0:bx1] * (1 - i) + INKC * i
        z = 1.0 + .045 * t / C['end']; r = np.deg2rad(-1.6 + .7 * t / C['end']); hw, hh = 540 / z, H / z; px = lambda sx, sy: ((sx - 540) / z * np.cos(r) - (sy - FY) / z * np.sin(r) * 1, (sx - 540) / z * np.sin(r) + (sy - FY) / z * np.cos(r)); q = []
        for sx, sy in ((0, 0), (W, 0), (W, H), (0, H)): k = 1 + .10 * (FY - sy) / H; u, v = px(540 + (sx - 540) * k, sy); q.append([x + u - bx0, y + v * (1 + .05 * (sy < FY)) - by0])
        im = cv2.warpPerspective(tx, cv2.getPerspectiveTransform(f32(q), f32([[0, 0], [W, 0], [W, H], [0, H]])), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        x2, y2 = cam(t + 1 / 60); sp = np.hypot(x2 - x, y2 - y)
        if sp > 5: n = int(min(sp * .9, 41)) | 1; K = np.zeros((n, n), f32); a_ = np.arctan2(y2 - y, x2 - x); cv2.line(K, tuple(int(round(n / 2 - .5 - np.array([np.cos(a_), np.sin(a_)])[j] * n / 2)) for j in (0, 1)), tuple(int(round(n / 2 - .5 + np.array([np.cos(a_), np.sin(a_)])[j] * n / 2)) for j in (0, 1)), 1); im = cv2.filter2D(im, -1, K / K.sum())
        b1 = cv2.resize(cv2.GaussianBlur(cv2.resize(im, (W // 2, H // 2), interpolation=cv2.INTER_AREA), (0, 0), 3.4), (W, H)); im = im * (1 - dof) + b1 * dof
        im = im * lit(t) * (1 - shadow(t) * f32([.31, .33, .35]) * (.86 if MODE == 'leaves' else 1))
    if e > 0: c = closing(max(t, C['end'] - .45)); im = c * (2 * e - 1) if e >= .5 else im * (1 - 2 * e)      # through black, so words never sit on top of the cover
    fr = Image.fromarray(np.clip(im + rng.normal(0, 1.1, (H, W, 1)).astype(f32), 0, 255).astype(np.uint8)[..., ::-1])
    if t > C['end']:
        k = sm((t - C['end']) / .5); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); o = ImageDraw.Draw(ov); al = int(255 * k)
        for yy, s, z_, st_, col in C['close']: o.text((540, yy), s, font=F(st_, z_), fill=tuple(int(col[j:j + 2], 16) for j in (1, 3, 5)) + (al,), anchor='mm')
        fr = Image.alpha_composite(fr.convert('RGBA'), ov).convert('RGB')
    return fr
sys.exit(run(frame, C, sys.argv))
