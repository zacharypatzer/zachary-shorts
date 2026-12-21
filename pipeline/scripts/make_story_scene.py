#!/usr/bin/env python3
"""Story-scene Short (2027 style, v2): the picture acts out the lyric. Only HIS portrait (cut out with its matte),
the portrait's own smoky background, and a drawn smoke-shadow in a hat (no b-roll, no AI video, no sound effects).
One text track only: the hook card, then the sung words as big type, so nobody has to read two stories at once.
Every card opens a question that the next card answers.
usage: make_story_scene.py CFG.json [--stills T1 T2 ...]"""
import sys, json, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
C = json.load(open(sys.argv[1])); W, H, FPS = 1080, 1920, 30; T = C['dur']
A = C['assets']; GLOW = C.get('figure') == 'light'; ACC = C.get('accent', '#ffb838')
COLD = np.array(C.get('cold', [1.22, .96, .78]), np.float32); WARM = np.array(C.get('warm', [.92, 1.02, 1.12]), np.float32); LX = C.get('light_side', -1)   # tints are BGR
rng = np.random.default_rng(7)
sm = lambda x: (lambda q: q * q * (3 - 2 * q))(min(max(x, 0.), 1.))
def key(ks, t):                       # [[t, v...], ...] eased between keys; a repeated time = hard cut
    p = [k for k in ks if k[0] <= t]
    a = p[-1]; n = ks[len(p):]
    if not n: return np.array(a[1:], float)
    b = n[0]; q = sm((t - a[0]) / (b[0] - a[0])); return np.array(a[1:], float) * (1 - q) + np.array(b[1:], float) * q
face = cv2.imread(A + '/face_src.jpg'); face = cv2.resize(face, (1080, 1080))
matte = cv2.resize(cv2.imread(A + '/face_matte.png', 0), (1080, 1080))
matte = cv2.GaussianBlur(cv2.erode(matte, np.ones((5, 5), np.uint8)), (0, 0), 1.6)
# his own background with him taken out, extended upward and softened (depth of field)
q = cv2.resize(face, (270, 270)); mq = cv2.dilate(cv2.resize(matte, (270, 270)), np.ones((17, 17), np.uint8))
f = q.astype(np.float32); w = (mq < 20).astype(np.float32)
num = sum(cv2.GaussianBlur(f * w[..., None], (0, 0), s) * k for s, k in ((12, 1), (45, .05)))
den = sum(cv2.GaussianBlur(w, (0, 0), s) * k for s, k in ((12, 1), (45, .05)))[..., None] + 1e-5
k = cv2.GaussianBlur(w, (0, 0), 5)[..., None]; bg = f * k + num / den * (1 - k)
bg = np.vstack([bg[::-1], bg]); bg = cv2.GaussianBlur(cv2.resize(bg, (1500, 3000), interpolation=cv2.INTER_CUBIC), (0, 0), 7)
n = sum(cv2.resize(rng.random((c * 2, c)).astype(np.float32), (750, 1500), interpolation=cv2.INTER_CUBIC) * a for c, a in ((4, .5), (9, .3), (22, .2)))
n = (n - n.min()) / (n.max() - n.min()); smoke = cv2.resize(n, (1500, 3000))
emb = [(rng.random() * W, rng.random() * H, 30 + rng.random() * 90, 1.2 + rng.random() * 3, rng.random() * 6.28) for _ in range(46)]

def shadow(st):
    """alpha mask of the hatted shadow. st: x, y (chin line), size, lean deg, hat tilt deg, hat lift, arm 0-1, alpha, blur"""
    x, y, s, lean, tilt, lift, arm, al, bl = st
    m = np.zeros((960, 540), np.uint8)
    def poly(pts, rot=0, piv=(0, 0), off=(0, 0)):
        p = np.array(pts, float); c_, s_ = np.cos(np.radians(rot)), np.sin(np.radians(rot))
        p = (p - piv) @ np.array([[c_, s_], [-s_, c_]]) + piv + off
        c_, s_ = np.cos(np.radians(lean)), np.sin(np.radians(lean)); p = p @ np.array([[c_, s_], [-s_, c_]])
        cv2.fillPoly(m, [np.round((p * s + (x, y)) / 2 * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    def curve(P, n_=14):               # smooth closed shape through the points
        P = np.array(P, float); o = []
        for i in range(len(P)):
            a, b, c, d = P[i - 1], P[i], P[(i + 1) % len(P)], P[(i + 2) % len(P)]
            for u in np.linspace(0, 1, n_, False): o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
        return o
    poly(curve([(-62, -150), (0, -172), (62, -150), (78, -80), (62, -10), (30, 34), (-30, 34), (-62, -10), (-78, -80)]))     # head
    poly(curve([(-52, 0), (52, 0), (80, 62), (215, 112), (270, 260), (290, 900), (-290, 900), (-270, 260), (-215, 112), (-80, 62)]))  # collar, coat
    if not GLOW:
        hat = dict(rot=tilt, piv=(0, -120), off=(0, -lift))
        poly(curve([(-245, -138), (-190, -122), (-90, -104), (0, -98), (90, -104), (190, -122), (245, -138), (215, -112), (110, -80), (0, -70), (-110, -80), (-215, -112)]), **hat)
        poly(curve([(-104, -100), (-98, -190), (-80, -262), (-44, -282), (0, -262), (44, -282), (80, -262), (98, -190), (104, -100), (0, -82)]), **hat)
    if arm > 0:                        # hand to the brim
        e = np.array([262, 200.]); hnd = np.array([176, -104. - lift]) * arm + np.array([262, 420.]) * (1 - arm)
        for a, b, w0, w1 in ((np.array([190, 160.]), e, 62, 50), (e, hnd, 46, 26)):
            d = (b - a) / (np.linalg.norm(b - a) + 1e-6); nn = np.array([-d[1], d[0]])
            poly([a + nn * w0, b + nn * w1, b + d * w1 * .8, b - nn * w1, a - nn * w0])
    m = cv2.GaussianBlur(m, (0, 0), max(bl, .5) / 2)
    return cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255 * al

yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32) * 4
def blob(cx, cy, r): return cv2.resize(np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r)), (W, H))[..., None]
topshade = np.clip(1 - np.arange(H) / 800, 0, 1)[:, None, None].astype(np.float32) * .45
botshade = np.clip((np.arange(H) - 1450) / 470, 0, 1)[:, None, None].astype(np.float32) * .6
def grade(im, warm):                   # cold blue steel <-> real warm colour
    g = (im @ np.array([.11, .59, .3], np.float32))[..., None]
    cold = g * COLD * .85 + im * .15
    return cold * (1 - warm) + im * WARM * warm

def cap(a, lo, hi):                    # roll bright areas off without losing their colour
    mx = a.max(2, keepdims=True); return a * np.where(mx > lo, (lo + (hi - lo) * (1 - np.exp(-(mx - lo) / (hi - lo)))) / np.maximum(mx, 1), 1)
def flame_state(t):
    """x, y of the flame's heart, brightness (flickers), reach (grows with the swell)"""
    m = C['match']; p = min(max((t - m['t0']) / (m['t1'] - m['t0']), 0), 1); y = m['top'] + (m['bottom'] - m['top']) * p
    fl = 1 + .05 * np.sin(t * 11.3) + .04 * np.sin(t * 17.9 + 1) + .03 * np.sin(t * 29 + 2); sw = float(key(m['swell'], t)[0])
    out = 1 - sm((t - m['t1']) / .45); stay = sm((t - m['t1'] + .1) / 1.6)      # flame goes out, the warmth stays and fills the room
    return m['x'] + m['lean'] * (y - m['top']), y, fl * (.8 + .35 * (sw - 1)) * max(out, .55 * stay) + .85 * stay, sw * (1 + 1.1 * stay), out, stay
def draw_match(im, t, fire):
    """a real-looking match in front of him: wood, black curled burnt part, layered flame"""
    m = C['match']; x, y, br, sw, out, stay = fire; sw = min(sw, 1.6); X = lambda q: m['x'] + m['lean'] * (q - m['top']); w = 19
    L = np.zeros((H, W, 3), np.float32); A_ = np.zeros((H, W), np.uint8)
    cv2.fillPoly(A_, [np.int32(np.array([[X(y) - w, y], [X(y) + w, y], [X(H) + w + 3, H], [X(H) - w - 3, H]]) * 16)], 255, cv2.LINE_AA, 4)
    x0, x1 = int(min(X(y), X(H))) - 40, int(max(X(y), X(H))) + 40; yr = np.arange(H, dtype=np.float32)[:, None]; xr = np.arange(x0, x1, dtype=np.float32)[None, :]
    u = (xr - (m['x'] + m['lean'] * (yr - m['top']))) / w                       # across the stick, -1..1
    glow = np.exp(-np.clip(yr - y, 0, None) / 330) * br * .95 + .2; scorch = np.clip((yr - y - 4) / 70, .12, 1)
    grain = 1 + .07 * np.sin(u * 9 + yr * .013) + .05 * np.sin(u * 23 + yr * .031)
    L[:, x0:x1] = (np.array([92, 158, 232], np.float32) * (glow * scorch * grain * (1 - .42 * np.clip(u + .25, 0, 1) ** 1.5))[..., None])
    k = A_[..., None].astype(np.float32) / 255; im[:] = im * (1 - k) + L * k
    n_ = int(min(y - m['top'], 190) / 9)                                         # burnt part: thin, black, curling over
    if n_ > 1:
        pts = [(X(y) + 34 * (i / 21) ** 2.2, y - i * 9 + 10 * (i / 21) ** 3) for i in range(n_ + 1)]
        for i in range(n_):
            r_ = 10 - 3.5 * i / 21; h_ = max(0, 1 - i / 5); c = (10 + 4 * h_, 14 + 22 * h_, 20 + 70 * h_)
            cv2.line(im, tuple(int(v * 16) for v in pts[i]), tuple(int(v * 16) for v in pts[i + 1]), c, int(r_ * 2), cv2.LINE_AA, 4)
    elif True: cv2.ellipse(im, (int(X(y)), int(y - 4)), (20, 28), 0, 0, 360, (24, 30, 92), -1, cv2.LINE_AA)
    if stay > 0:                       # a thin curl of smoke where the flame was
        age = t - m['t1']; sk = np.zeros((H // 2, W // 2), np.uint8); q = [(X(y) + (6 + v * .13) * np.sin(v / 62 - age * 2.4) * min(1, v / 90), y - v) for v in range(0, int(min(520, 40 + age * 330)), 10)]
        if len(q) > 2: cv2.polylines(sk, [np.int32(np.array(q) / 2 * 16)], False, 255, 5, cv2.LINE_AA, 4)
        sk = cv2.resize(cv2.GaussianBlur(sk, (0, 0), 3.2), (W, H))[..., None].astype(np.float32) / 255
        im += sk * np.clip((yr - y + 520) / 420, 0, 1)[..., None] * np.array([120, 150, 175], np.float32) * .8 * max(0, 1 - age / 2.6)
    if out < .03: return
    fh, fw = max(60, int(285 * (.82 + .25 * sw) * out)), 62 * (.85 + .2 * sw) * (.35 + .65 * out)   # flame
    gx, gy = np.meshgrid(np.arange(-150, 150, dtype=np.float32), np.arange(-fh, 46, dtype=np.float32)); v = np.clip((40 - gy) / (fh + 40), 0, 1)
    off = v ** 1.6 * (16 * np.sin(t * 7.3 - v * 4) + 9 * np.sin(t * 12.7 - v * 7)); wd = fw * 1.9 * v ** .55 * (1 - v) ** .8 + .01
    d = np.abs(gx - off) / wd; a = np.clip((1 - d) / .55, 0, 1); a = a * a * (3 - 2 * a) * np.clip(v / .06, 0, 1)
    core = np.clip((1 - d * 1.5) / .8, 0, 1) * np.clip(1.25 - v, 0, 1); low = np.exp(-((v - .06) / .09) ** 2)
    core = core ** .7; col = np.array([18, 112, 255], np.float32) * (1 - core[..., None]) + np.array([205, 246, 255], np.float32) * core[..., None]
    a = a * (1 - .62 * low); col = col * (1 - low[..., None] * .6) + np.array([190, 95, 40], np.float32) * low[..., None] * .6
    ix, iy = int(X(y)), int(y); xa, xb = max(0, ix - 150), min(W, ix + 150); ya, yb = max(0, iy - fh), min(H, iy + 46)
    sl = (slice(ya - iy + fh, yb - iy + fh), slice(xa - ix + 150, xb - ix + 150)); a = (a[sl] * .96 * min(1, out * 2))[..., None]
    im[ya:yb, xa:xb] = im[ya:yb, xa:xb] * (1 - a) + col[sl] * a
    im += blob(ix, iy - fh * .4, 120 * sw) * np.array([16, 62, 125], np.float32) * br * out

def picture(t):
    s, cx, ey = key(C['camera'], t); warm, light = key(C['light'], t)
    for b in C['punch']:               # small zoom punch on each beat change
        if 0 <= t - b < .3: s *= 1 + .05 * (1 - (t - b) / .3) ** 2
    bs = 1 + (s - 1.25) * .35          # the background moves less than he does = depth
    M = np.float32([[bs, 0, W / 2 - 750 * bs + (cx - 500) * .3], [0, bs, H - 3000 * bs + 60 + t * 6]])
    b = cv2.warpAffine(bg, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    M2 = M.copy(); M2[0, 2] += t * 16; M2[1, 2] -= t * 26
    fog = cv2.warpAffine(smoke, M2, (W, H), borderMode=cv2.BORDER_REFLECT)[..., None]
    b = grade(b * (.55 + .9 * fog), warm)
    st = key(C['shadow'], t) if 'shadow' in C else [0] * 9
    fire = flame_state(t) if 'match' in C else None
    if fire: b = b * .30 + b * blob(fire[0], fire[1], 520 * fire[3]) * np.array([.5, 1.0, 1.55], np.float32) * 1.5 * fire[2] + blob(fire[0], fire[1], 230 * fire[3]) * np.array([14, 58, 120], np.float32) * fire[2]
    if not GLOW and 'shadow' in C: b += blob(st[0] - 30, st[1] - 190 * st[2], 420) * np.array([150, 128, 104] if warm < .5 else [80, 140, 205], np.float32) * (.75 * (.6 + .6 * fog)) * min(1, st[7] + .25)
    if light > 0: b += blob(-60 if LX < 0 else W + 60, 900, 620) * np.array([70, 150, 245], np.float32) * light
    if st[7] > .01:
        a = shadow(st)
        if GLOW: a = a * np.clip(1.08 - (np.arange(H, dtype=np.float32)[:, None] - (st[1] - 60 * st[2])) / (900 * st[2]), .3, 1)
        if GLOW:                       # someone made of light: soft body, wide halo, slow shimmer
            q = cv2.resize(a, (W // 8, H // 8), interpolation=cv2.INTER_AREA)
            halo = sum(cv2.resize(cv2.GaussianBlur(q, (0, 0), r), (W, H)) * k for r, k in ((5, .45), (16, .55), (38, .5)))[..., None]
            sh = .94 + .06 * np.sin(t * 2.1); b += halo * np.array([80, 140, 225], np.float32) * .42 * sh
            mx = b.max(2, keepdims=True); b *= np.where(mx > 95, (95 + 80 * (1 - np.exp(-(mx - 95) / 110))) / np.maximum(mx, 1), 1)   # hold the glow back so the figure always reads
            k = a[..., None] * (.66 + .3 * fog) * sh; b = b * (1 - k) + np.array([170, 220, 252], np.float32) * k
        else: b = b * (1 - a[..., None]) + np.array([13, 9, 7], np.float32) * a[..., None]
    for x, y, v, r, ph in emb:         # drifting embers from his portrait's own look
        yy_ = (y - v * t) % H; xx_ = x + 26 * np.sin(t * 1.3 + ph); f_ = .55 + .45 * np.sin(t * 7 + ph)
        cv2.circle(b, (int(xx_ * 8), int(yy_ * 8)), int(r * 8), tuple(float(c * (.75 + .25 * f_)) for c in ((70, 150, 255) if warm < .7 else (150, 215, 255))), -1, cv2.LINE_AA, 3)
    P = np.float32([[s, 0, cx - 535 * s], [0, s, ey - 446 * s]])
    fc = cv2.warpAffine(face, P, (W, H), flags=cv2.INTER_CUBIC).astype(np.float32); m = cv2.warpAffine(matte, P, (W, H)).astype(np.float32)[..., None] / 255
    fc = grade(fc, warm)
    dark, eyes = key(C['relight'], t)  # face falls into shadow, eyes stay lit
    lit = np.exp(-(((np.arange(W, dtype=np.float32)[None, :] - cx) / (265 * s)) ** 4 + ((np.arange(H, dtype=np.float32)[:, None] - ey) / (92 * s)) ** 4))[..., None]
    fc *= (1 - dark) + dark * lit * eyes
    if fire:                           # the match is the only light: warm on the near side, cold and dim on the far side
        L = blob(fire[0] - 120 - 200 * fire[5], fire[1] - 250 * fire[5], 470 * fire[3]); real = cv2.warpAffine(face, P, (W, H), flags=cv2.INTER_CUBIC).astype(np.float32)
        fc = fc * (1 - .75 * L) + real * np.array([.62, 1.0, 1.32], np.float32) * L * 1.45 * fire[2]
    if light > 0: fc *= 1 + light * .55 * np.clip(1 - (LX * -1 * (np.arange(W, dtype=np.float32)[None, :, None] - cx) + 330 * s) / (420 * s), 0, 1) * np.array([.75, 1, 1.25], np.float32)
    if fire: b = cap(b, 80, 150 + 62 * fire[5]); fc = cap(fc, 150, 222)
    im = b * (1 - m) + fc * m
    if fire: draw_match(im, t, fire)
    return im * (1 - topshade) * (1 - botshade)

FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; fc_ = {}
font = lambda z: fc_.setdefault(z, ImageFont.truetype(FB, z)); D0 = ImageDraw.Draw(Image.new('RGB', (8, 8)))
for c in C['cards']:                    # fit each row to the screen once
    for r in c['rows']:
        z = r.get('max', 150)
        while D0.textlength(' '.join(x[0] for x in r['w']), font=font(z)) > 930: z -= 2
        r['z'] = z
def words(im, t):
    fr = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(fr)
    tag = [g for g in C['tags'] if g[0] <= t][-1][1]; f_ = font(36); w_ = d.textlength(tag, font=f_)
    d.rounded_rectangle([W / 2 - w_ / 2 - 26, 178, W / 2 + w_ / 2 + 26, 240], 31, fill=(0, 0, 0), outline=ACC, width=3)
    d.text((W / 2, 209), tag, font=f_, fill='#fff', anchor='mm')
    c = [c for c in C['cards'] if c['at'] <= t]
    if not c: return fr
    y = 276
    if C.get('timer'):                 # a real countdown: starts when they start talking, hits 0:00 on the last word
        a_, b_, z = C['timer']; left = int(np.ceil(min(b_ - a_, max(0, b_ - t)) - 1e-6))
        if t >= a_ and not c[-1].get('notimer'):
            tx = f"0:{left:02d}"; d.text((W / 2, y + 44), tx, font=font(92), fill=ACC if left > 3 else '#ffffff', anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0)); y += 108
    for r in c[-1]['rows']:
        z = r['z']; f_ = font(z); x = W / 2 - d.textlength(' '.join(q[0] for q in r['w']), font=f_) / 2
        for q, s in r['w']:
            wd = d.textlength(q, font=f_)
            if t >= s - .05:
                k = max(0, 1 - (t - s + .05) / .16) if s > 0 else 0; zz = int(z * (1 + .12 * k))
                d.text((x + wd / 2, y + z * .5), q, font=font(zz), fill=r['c'], anchor='mm', stroke_width=max(8, z // 12), stroke_fill=(0, 0, 0))
            x += wd + d.textlength(' ', font=f_)
        y += int(z * 1.08) + 6
    return fr
def frame(t):
    im = picture(t)
    if t > T - .3 and 'match' not in C: k = sm((t - T + .3) / .3); im = im * (1 - k) + picture(0) * k
    return words(im, t)
if '--stills' in sys.argv:
    for i, q in enumerate(sys.argv[sys.argv.index('--stills') + 1:]): frame(float(q)).save(f"{C['out'][:-4]}_{i:02d}.jpg", quality=90)
    sys.exit()
ff = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', C['audio'],
    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', C['out']], stdin=subprocess.PIPE)
for i in range(int(T * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
ff.stdin.close(); sys.exit(ff.wait())
