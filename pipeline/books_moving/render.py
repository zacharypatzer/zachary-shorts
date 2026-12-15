import sys, math, random, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 25.6
NF = int(round(DUR * FPS))
FD = '/usr/share/texmf/fonts/opentype/public/tex-gyre/'
CV = '/home/claude/zacharypatzer/zachary-shorts/pipeline/assets/book_covers/'
CREAM = (247, 244, 238)
GOLD = (226, 184, 92)
RED = (214, 52, 52)
STEEL = (132, 184, 238)

def font(kind, size):
    return ImageFont.truetype(FD + {'b': 'texgyrepagella-bold.otf', 'r': 'texgyrepagella-regular.otf',
                                    'i': 'texgyrepagella-italic.otf'}[kind], size)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(x):  # ease out cubic
    x = clamp(x); return 1 - (1 - x) ** 3
def eio(x):
    x = clamp(x); return 3 * x * x - 2 * x * x * x
def eback(x):
    x = clamp(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def grad(top, bot, glow=None):
    y = np.linspace(0, 1, H)[:, None, None]
    a = np.array(top, float)[None, None] * (1 - y) + np.array(bot, float)[None, None] * y
    a = np.repeat(a, W, axis=1)
    if glow:
        cx, cy, r, col, k = glow
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r)))[..., None]
        a = a + d * np.array(col, float) * k
    return np.clip(a, 0, 255)

BG = {
    'phone': grad((14, 12, 14), (6, 6, 8), (540, 1000, 420, (120, 20, 20), 0.6)),
    'b1': grad((16, 14, 16), (6, 6, 8), (540, 900, 480, (110, 25, 25), 0.55)),
    'b2': grad((20, 36, 96), (8, 14, 44), (540, 900, 520, (40, 70, 150), 0.5)),
    'b3': grad((120, 22, 26), (52, 8, 12), (540, 900, 520, (150, 40, 40), 0.45)),
    'end': grad((16, 14, 18), (6, 6, 8), (540, 820, 560, (90, 70, 30), 0.5)),
}

# ---------- text sprites (with soft shadow), cached ----------
_tc = {}
def text_sprite(txt, kind, size, col, shadow=True, spacing=0):
    key = (txt, kind, size, col, shadow, spacing)
    if key in _tc: return _tc[key]
    f = font(kind, size)
    if spacing:
        widths = [f.getlength(ch) + spacing for ch in txt]
        tw = int(sum(widths))
    else:
        tw = int(f.getlength(txt))
    asc, desc = f.getmetrics()
    pad = 40
    im = Image.new('RGBA', (tw + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('L', im.size, 0)
        ds = ImageDraw.Draw(sh)
        _draw(ds, txt, f, pad + 3, pad + 5, 255, spacing)
        sh = sh.filter(ImageFilter.GaussianBlur(9))
        im = Image.merge('RGBA', (Image.new('L', im.size, 0),) * 3 + (sh.point(lambda v: int(v * 0.85)),))
    d = ImageDraw.Draw(im)
    _draw(d, txt, f, pad, pad, col + (255,), spacing)
    _tc[key] = im
    return im

def _draw(d, txt, f, x, y, fill, spacing):
    if not spacing:
        d.text((x, y), txt, font=f, fill=fill); return
    for ch in txt:
        d.text((x, y), ch, font=f, fill=fill); x += f.getlength(ch) + spacing

def put(canvas, spr, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0.003: return
    s = spr
    if abs(scale - 1) > 0.002:
        s = spr.resize((max(1, int(spr.width * scale)), max(1, int(spr.height * scale))), Image.BICUBIC)
    if alpha < 0.999:
        a = s.getchannel('A').point(lambda v: int(v * alpha))
        s = s.copy(); s.putalpha(a)
    canvas.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))

def words_in(canvas, lines, t, t0, cy, kind, size, cols, stagger=0.12, lh=None):
    """Animate words rising in. lines: list of strings; cols: per-line colour."""
    lh = lh or int(size * 1.12)
    f = font(kind, size)
    k = 0
    y0 = cy - (len(lines) - 1) * lh / 2
    for li, line in enumerate(lines):
        ws = line.split(' ')
        sp = f.getlength(' ')
        widths = [f.getlength(w) for w in ws]
        total = sum(widths) + sp * (len(ws) - 1)
        x = W / 2 - total / 2
        for w, wd in zip(ws, widths):
            p = (t - t0 - k * stagger) / 0.45
            a = eo(p)
            spr = text_sprite(w, kind, size, cols[li])
            put(canvas, spr, x + wd / 2, y0 + li * lh + (1 - eback(p)) * 60 if p < 1 else y0 + li * lh, a,
                0.92 + 0.08 * eo(p))
            x += wd + sp
            k += 1

# ---------- covers with fake 3D ----------
COVERS = [Image.open(CV + f'book{i}.jpg').convert('RGBA') for i in (1, 2, 3)]
def round_corners(im, r):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=255)
    im = im.copy(); im.putalpha(m); return im
COVERS = [round_corners(c, 10) for c in COVERS]
SHADOW = Image.new('L', (700, 1000), 0)
ImageDraw.Draw(SHADOW).rounded_rectangle([150, 150, 550, 850], 20, fill=255)
SHADOW = SHADOW.filter(ImageFilter.GaussianBlur(40))

def coeffs(src, dst):
    m = []
    for (x, y), (X, Y) in zip(dst, src):
        m.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); m.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
    A = np.array(m, float); B = np.array(src, float).reshape(8)
    return np.linalg.solve(A, B).tolist()

def draw_cover(canvas, idx, cx, cy, h, yaw=0.0, roll=0.0, alpha=1.0, sheen=None):
    """yaw in degrees (rotation about vertical axis), roll in degrees (in-plane)."""
    c = COVERS[idx]
    w = h * c.width / c.height
    # shadow
    sh = SHADOW.resize((int(w * 1.75), int(h * 1.43)))
    shl = Image.new('RGBA', sh.size, (0, 0, 0, 0)); shl.putalpha(sh.point(lambda v: int(v * 0.65 * alpha)))
    if roll: shl = shl.rotate(roll, Image.BICUBIC, expand=True)
    canvas.alpha_composite(shl, (int(cx - shl.width / 2 + 18), int(cy - shl.height / 2 + 34)))
    a = math.radians(yaw)
    hw, hh = w / 2, h / 2
    f = 1400.0
    pts = []
    for (x, y) in [(-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)]:
        X = x * math.cos(a); Z = x * math.sin(a)
        s = f / (f + Z)
        pts.append((X * s, y * s))
    if roll:
        r = math.radians(roll)
        pts = [(x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)) for x, y in pts]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    minx, miny = math.floor(min(xs)), math.floor(min(ys))
    bw, bh = math.ceil(max(xs)) - minx + 2, math.ceil(max(ys)) - miny + 2
    dst = [(x - minx, y - miny) for x, y in pts]
    src = [(0, 0), (c.width, 0), (c.width, c.height), (0, c.height)]
    out = c.transform((bw, bh), Image.PERSPECTIVE, coeffs(src, dst), Image.BICUBIC)
    if sheen is not None and 0 < sheen < 1:
        g = Image.new('L', (bw, bh), 0)
        gx = int(-bw * 0.6 + sheen * bw * 2.2)
        ImageDraw.Draw(g).polygon([(gx, 0), (gx + 90, 0), (gx - 200, bh), (gx - 290, bh)], fill=70)
        g = g.filter(ImageFilter.GaussianBlur(25))
        g = Image.composite(g, Image.new('L', g.size, 0), out.getchannel('A'))
        wl = Image.new('RGBA', (bw, bh), (255, 255, 255, 0)); wl.putalpha(g)
        out.alpha_composite(wl)
    if alpha < 0.999:
        out.putalpha(out.getchannel('A').point(lambda v: int(v * alpha)))
    canvas.alpha_composite(out, (int(cx + minx), int(cy + miny)))

# ---------- particles ----------
rng = random.Random(7)
PART = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 6), rng.uniform(18, 60), rng.uniform(0, 6.28)) for _ in range(46)]
def particles(canvas, t, col, k=1.0):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, r, sp, ph in PART:
        yy = (y - t * sp) % H; xx = x + 18 * math.sin(t * 0.7 + ph)
        a = int(k * (60 + 50 * math.sin(t * 1.3 + ph)))
        d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=col + (max(0, a),))
    canvas.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))

def base(name, t, zoom_k=0.015):
    a = BG[name]
    return Image.fromarray(a.astype(np.uint8)).convert('RGBA')

# ---------- scene 1: phone ringing ----------
def phone_icon(canvas, cx, cy, t, answered):
    lay = Image.new('RGBA', (600, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    # body
    d.rounded_rectangle([150, 120, 450, 720], 46, outline=CREAM + (255,), width=14)
    d.rounded_rectangle([250, 150, 350, 166], 8, fill=CREAM + (255,))
    glow = 0.5 + 0.5 * math.sin(t * 12)
    scr = (int(40 + 80 * glow), 18, 18) if not answered else (30, 110, 60)
    d.rounded_rectangle([172, 190, 428, 670], 20, fill=scr + (255,))
    # call buttons
    if not answered:
        d.ellipse([200, 560, 270, 630], fill=(60, 180, 90, 255)); d.ellipse([330, 560, 400, 630], fill=(200, 50, 50, 255))
    else:
        d.ellipse([265, 560, 335, 630], fill=(200, 50, 50, 255))
    fsm = font('b', 40)
    lbl = 'INCOMING' if not answered else 'CONNECTED'
    d.text((300 - fsm.getlength(lbl) / 2, 380), lbl, font=fsm, fill=CREAM + (255,))
    shake = 0 if answered else 7 * math.sin(t * 55) * (1 if (t % 1.0) < 0.6 else 0.15)
    lay = lay.rotate(shake, Image.BICUBIC)
    canvas.alpha_composite(lay, (int(cx - 300), int(cy - 450)))

def scene_phone(t):
    c = base('phone', t)
    particles(c, t, (220, 80, 80), 0.6)
    cx, cy = 540, 770
    answered = t > 2.9
    # ripple rings
    if not answered:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for k in range(3):
            p = ((t * 0.9 + k / 3) % 1.0)
            r = 230 + p * 380
            a = int(150 * (1 - p))
            d.ellipse([cx - r, cy - r * 1.2, cx + r, cy + r * 1.2], outline=(230, 70, 70, a), width=6)
        c.alpha_composite(lay)
    s = 1.0 + (0.04 * math.sin(t * 3) if not answered else 0)
    phone_icon(c, cx, cy + 40 * (1 - eo(t / 0.5)), t, answered)
    words_in(c, ['When real life calls,'], t, -0.4, 380, 'b', 96, [CREAM], stagger=0.06)
    words_in(c, ['pick up.'], t, 1.2, 1200, 'b', 150, [RED], stagger=0.18)
    return c

# ---------- scene 2: heartbeat ----------
def heartbeat_pts(t):
    pts = []
    for i in range(0, 1081, 4):
        x = i
        u = x / 1080
        chaos = 1 - eio((u - 0.15) / 0.55)
        y = 0
        # chaotic jitter
        y += chaos * (70 * math.sin(x * 0.09 + 3) + 45 * math.sin(x * 0.23) + 30 * math.sin(x * 0.51 + 1))
        # steady beats
        ph = (x % 270) / 270
        if ph < 0.12:
            beat = [0, -20, 0, 0, -150, 110, -30, 0][int(ph / 0.12 * 7.99)]
            y += (1 - chaos) * beat
        pts.append((x, y))
    return pts

def scene_b1(t):
    c = base('b1', t)
    particles(c, t, (230, 90, 90), 0.5)
    # heartbeat line drawn progressively, scrolling
    hb = heartbeat_pts(t)
    prog = eio(t / 3.2)
    n = int(len(hb) * prog)
    if n > 2:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        yb = 1530
        p = [(x, yb + y) for x, y in hb[:n]]
        d.line(p, fill=(230, 60, 60, 120), width=16, joint='curve')
        glow = lay.filter(ImageFilter.GaussianBlur(10))
        d2 = ImageDraw.Draw(glow); d2.line(p, fill=(255, 120, 120, 255), width=6, joint='curve')
        hx, hy = p[-1]; d2.ellipse([hx - 10, hy - 10, hx + 10, hy + 10], fill=(255, 230, 230, 255))
        c.alpha_composite(glow)
    # cover flies in with yaw
    p = eo(t / 1.1)
    yaw = -55 * (1 - p) + 8 * math.sin(t * 1.1)
    draw_cover(c, 0, 540 + 500 * (1 - p), 990, 680 + 60 * eo(t / 5), yaw=yaw, alpha=clamp(t / 0.3), sheen=(t - 1.0) / 1.6)
    put(c, text_sprite('BOOK 1', 'b', 40, RED, spacing=10), 540, 290, eo(t / 0.4))
    words_in(c, ['Someone', 'hears you.'], t, 0.15, 440, 'b', 100, [CREAM, (240, 90, 90)])
    return c

# ---------- scene 3: kintsugi cracks ----------
def make_cracks(seed):
    r = random.Random(seed); segs = []
    def grow(x, y, ang, length, depth, t0):
        steps = int(length / 26)
        tt = t0
        for i in range(steps):
            ang += r.uniform(-0.45, 0.45)
            nx, ny = x + 26 * math.cos(ang), y + 26 * math.sin(ang)
            segs.append((x, y, nx, ny, tt, depth)); tt += 0.018 + depth * 0.006
            x, y = nx, ny
            if depth < 2 and r.random() < 0.07:
                grow(x, y, ang + r.choice([-1, 1]) * r.uniform(0.6, 1.2), length * 0.55, depth + 1, tt)
    for k in range(6):
        a = k / 9 * 6.283 + r.uniform(-0.2, 0.2)
        grow(540, 1000, a, r.uniform(650, 1000), 0, r.uniform(0, 0.15))
    return segs
CRACKS = make_cracks(3)

def scene_b2(t):
    c = base('b2', t)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for x, y, nx, ny, ts, dp in CRACKS:
        if t >= ts:
            d.line([(x, y), (nx, ny)], fill=GOLD + (255,), width=max(2, 5 - dp * 2))
    g = lay.filter(ImageFilter.GaussianBlur(8))
    c.alpha_composite(g); c.alpha_composite(lay)
    particles(c, t, GOLD, 0.6)
    p = eo((t - 0.25) / 1.0)
    draw_cover(c, 1, 540, 980 + 380 * (1 - p), 720 - 40 * (1 - p) + 30 * eo(t / 5), yaw=6 * math.sin(t * 1.2),
               roll=-3 * (1 - p), alpha=clamp((t - 0.25) / 0.3), sheen=(t - 1.4) / 1.6)
    put(c, text_sprite('BOOK 2', 'b', 40, GOLD, spacing=10), 540, 290, eo(t / 0.4))
    words_in(c, ['Someone sits', 'with you.'], t, 0.15, 440, 'b', 100, [CREAM, GOLD])
    return c

# ---------- scene 4: footprints ----------
def foot(d, x, y, ang, a, left):
    s = 1.0
    ca, sa = math.cos(ang), math.sin(ang)
    def P(u, v): u*=1.5; v*=1.5; return (x + u * ca - v * sa, y + u * sa + v * ca)
    col = CREAM + (a,)
    # sole as polygon ellipse
    pts = [P(14 * math.cos(q) * (1.0 if math.sin(q) < 0 else 0.85), 30 * math.sin(q)) for q in np.linspace(0, 6.283, 28)]
    d.polygon(pts, fill=col)
    hx, hy = P(0, 46); d.ellipse([hx - 11, hy - 13, hx + 11, hy + 13], fill=col)
    for k, (u, v, r) in enumerate([(-12, -42, 6), (-3, -46, 5), (6, -45, 5), (13, -41, 4), (18, -35, 3.5)]):
        u = u if left else -u
        tx, ty = P(u, v); d.ellipse([tx - r, ty - r, tx + r, ty + r], fill=col)

STEPS = []
for i in range(11):
    y = 1900 - i * 120
    x = 540 + 300 * math.sin(i * 0.35 + 0.6) + (-48 if i % 2 == 0 else 48)
    STEPS.append((x, y, i % 2 == 0))

def scene_b4(t):
    c = base('b3', t)
    particles(c, t, (255, 200, 200), 0.4)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, (x, y, left) in enumerate(STEPS):
        ts = i * 0.28
        if t < ts: continue
        age = t - ts
        a = int(170 * clamp(age / 0.2) * (1 - 0.35 * clamp((age - 2.5) / 2)))
        ang = 0.25 * math.cos(i * 0.45)
        foot(d, x, y, ang, a, left)
    c.alpha_composite(lay)
    p = eo((t - 0.2) / 1.0)
    draw_cover(c, 2, 540 - 520 * (1 - p), 990, 720 + 50 * eo(t / 5), yaw=50 * (1 - p) + 6 * math.sin(t * 1.0),
               alpha=clamp((t - 0.2) / 0.3), sheen=(t - 1.3) / 1.6)
    put(c, text_sprite('BOOK 3', 'b', 40, STEEL, spacing=10), 540, 290, eo(t / 0.4))
    words_in(c, ['Someone walks', 'beside you.'], t, 0.15, 440, 'b', 100, [CREAM, STEEL])
    return c

# ---------- scene 5: end card ----------
def scene_end(t, T_end):
    c = base('end', t)
    particles(c, t, GOLD, 0.7)
    words_in(c, ['The Real Life Series'], t, 0.05, 330, 'b', 92, [GOLD], stagger=0.1)
    specs = [(0, 225, -8, 0.15), (2, 855, 8, 0.3), (1, 540, 0, 0.0)]
    for idx, x, roll, dl in specs:
        p = eo((t - dl) / 0.9)
        fl = 10 * math.sin(t * 1.6 + idx)
        h = 540 if idx == 1 else 450
        yy = 760 + (60 if idx != 1 else 0) + fl + 500 * (1 - p)
        draw_cover(c, idx, x, yy, h, yaw=4 * math.sin(t * 1.1 + idx), roll=roll * p, alpha=clamp((t - dl) / 0.25),
                   sheen=(t - 1.2 - dl) / 1.6)
    put(c, text_sprite('Search Zachary Patzer on Amazon', 'b', 54, CREAM), 540, 1130 + 30 * (1 - eo((t - 1.3) / 0.5)), eo((t - 1.3) / 0.5))
    put(c, text_sprite('Read at no extra cost with Kindle Unlimited', 'i', 42, (235, 215, 160)), 540, 1205 + 30 * (1 - eo((t - 1.7) / 0.5)), eo((t - 1.7) / 0.5))
    # loop: fade to phone background at the very end
    rem = T_end - t
    if rem < 0.5:
        k = 1 - rem / 0.5
        b = base('phone', 0)
        c = Image.blend(c, b, eio(k))
    return c

SC = [(0.0, 4.0, scene_phone), (4.0, 9.3, scene_b1), (9.3, 14.6, scene_b2), (14.6, 19.9, scene_b4), (19.9, DUR, None)]
XF = 0.35
def render(t):
    def run(i, tt):
        s, e, fn = SC[i]
        return fn(tt - s) if fn else scene_end(tt - s, e - s)
    for i, (s, e, fn) in enumerate(SC):
        if s <= t < e or (i == len(SC) - 1 and t >= s):
            im = run(i, t)
            if i + 1 < len(SC) and t > e - XF:
                k = eio((t - (e - XF)) / XF)
                im = Image.blend(im, run(i + 1, t), k)
            return im.convert('RGB')

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for t in map(float, sys.argv[2:]):
            render(t).save(f'still_{t:05.2f}.jpg', quality=90)
        sys.exit()
    a, b, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    tmp = out[:-4] + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                          '-g', '30', tmp], stdin=subprocess.PIPE)
    for f in range(a, b):
        p.stdin.write(render(f / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, out)
