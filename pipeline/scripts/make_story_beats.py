#!/usr/bin/env python3
"""Story-beat Short (2027 style): one true moment told in 3-4 on-screen beats that change as the lyric changes,
so something new lands inside the 4-9 s drop-off. Starts close and cold, opens up warm on the turn, loops back.
Uses only his portrait and the song's own cover art (no b-roll, no sound effects).
usage: make_story_beats.py CFG.json [--stills T1 T2 ...]"""
import sys, json, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageColor

C = json.load(open(sys.argv[1]))
W, H, FPS = 1080, 1920, 30
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
s0, s1 = C['song_start'], C['song_end']; T = s1 - s0
ACC = C['accent']
EYE_LINE = 640          # headings must end above this
CAP_Y, CAP_SZ, CAP_W = C.get('cap_y', 1330), 78, 800
fcache = {}
def font(s): return fcache.setdefault(s, ImageFont.truetype(FB, s))

# pictures: remove a cover's title band by blending the rows above and below it
imgs = {}
for k, v in C['images'].items():
    a = np.asarray(Image.open(v['file']).convert('RGB')).astype(np.float32).copy()
    if 'title_band' in v:
        y0, y1 = v['title_band']; top, bot = a[y0 - 8:y0].mean(0), a[y1:y1 + 8].mean(0)
        k_ = np.linspace(0, 1, y1 - y0)[:, None, None]
        a[y0:y1] = cv2.GaussianBlur(top[None] * (1 - k_) + bot[None] * k_, (0, 0), 6)
    imgs[k] = a

lines = []
for x in json.load(open(C['lyrics'])):
    ws = [(w['w'], w['s'] - s0, w['e'] - s0) for w in x.get('words', []) if s0 - .05 <= w['s'] and w['e'] <= s1 + .05]
    if ws: lines.append(ws)
D0 = ImageDraw.Draw(Image.new('RGB', (8, 8)))
def wrap(ws):
    rows, cur = [], []
    for w in ws:
        if cur and D0.textlength(' '.join(q[0] for q in cur + [w]), font=font(CAP_SZ)) > CAP_W: rows.append(cur); cur = [w]
        else: cur.append(w)
    return rows + [cur]
caps = []
for ln in lines:                      # never more than 2 rows on screen
    r = wrap(ln)
    for i in range(0, len(r), 2): caps.append(r[i:i + 2])

beats = C['beats']
def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)

shade = np.zeros((H, 1, 1), np.float32)
for y in range(H):
    a = .50 * max(0, 1 - y / 760) ** .8
    if y > 1100: a = max(a, .55 * min(1, (y - 1100) / 420))
    shade[y] = a

def picture(b, t):
    p = (t - b['at']) / (b['end'] - b['at'])
    a, z = b['view'], b.get('to', b['view'])     # [centre x, top y, height]
    q = ease(p) if b.get('ease') else p
    cx, y0, h = [m + (n - m) * q for m, n in zip(a, z)]
    k = 1 - (t - b['at']) / .35                  # small punch-in at each new beat
    if k > 0: g = 1 - .05 * k * k; y0 += h * (1 - g) * .45; h *= g
    s = H / h; src = imgs[b['image']]
    M = np.float32([[s, 0, W / 2 - cx * s], [0, s, -y0 * s]])
    im = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    c = b.get('cold', 0)
    if c:
        g = im @ np.array([.3, .59, .11], np.float32)
        im = im * (1 - c) + g[..., None] * np.array([.74, .90, 1.12], np.float32) * c
    return im * b.get('gain', 1)

def beat_at(t): return [b for b in beats if b['at'] <= t][-1]

def text(d, xy, s, f, col, sw): d.text(xy, s, font=f, fill=col, anchor='mt', stroke_width=sw, stroke_fill=(0, 0, 0))

def frame(t):
    b = beat_at(t); im = picture(b, t); dt = t - b['at']
    if b.get('glow'):                             # warm light arrives on the turn
        im = im + np.array([255, 190, 105], np.float32) * (.75 * max(0, 1 - dt / .7) ** 2)
    if t > T - .3:                                # slide back into the opening shot so it loops
        k = ease((t - T + .3) / .3); im = im * (1 - k) + picture(beats[0], 0) * k
    im = im * (1 - shade)
    fr = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(fr)
    f = font(36); tag = C['proof']
    w = d.textlength(tag, font=f); d.rounded_rectangle([W / 2 - w / 2 - 26, 178, W / 2 + w / 2 + 26, 240], 31, fill=(0, 0, 0), outline=ACC, width=3)
    d.text((W / 2, 209), tag, font=f, fill='#ffffff', anchor='mm')
    pop = 1 + (.10 * max(0, 1 - dt / .2) if b['at'] > 0 else 0)
    small, big = b['text']
    fs = 80
    while d.textlength(small, font=font(fs)) > 900: fs -= 2
    text(d, (W / 2, 282), small, font(fs), '#ffffff', 9)
    y = 282 + int(fs * 1.2)
    fb = 138
    while max(d.textlength(r, font=font(fb)) for r in big) > 900: fb -= 2
    for r in big:
        text(d, (W / 2, y), r, font(int(fb * pop)), ACC, 12); y += int(fb * 1.02)
    assert y <= EYE_LINE + 20, (b['text'], y)
    cur = None
    for c in caps:
        if c[0][0][1] - .12 <= t: cur = c
    if cur:
        yy = CAP_Y
        for r in cur:
            x = W / 2 - d.textlength(' '.join(q[0] for q in r), font=font(CAP_SZ)) / 2
            for w_, s, e in r:
                if t >= s - .04:
                    d.text((x, yy), w_, font=font(CAP_SZ), fill=ACC if t < e + .08 else '#ffffff', stroke_width=9, stroke_fill=(0, 0, 0))
                x += d.textlength(w_ + ' ', font=font(CAP_SZ))
            yy += 96
    return fr

if '--stills' in sys.argv:
    for q in sys.argv[sys.argv.index('--stills') + 1:]: frame(float(q)).save(f"{C['out'][:-4]}_{q}.jpg", quality=90)
    sys.exit()
ff = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
    '-ss', f"{C['audio_off']:.3f}", '-t', f'{T:.3f}', '-i', C['audio_src'], '-map', '0:v', '-map', '1:a',
    '-af', f'afade=t=in:d=0.03,afade=t=out:st={T - .15:.3f}:d=0.15', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', C['out']], stdin=subprocess.PIPE)
for i in range(int(T * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
ff.stdin.close(); sys.exit(ff.wait())
