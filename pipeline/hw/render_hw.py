#!/usr/bin/env python3
"""Hidden-word Short: Embrace Every Scar -> emBRAce eVERY = BRAVERY.
Usage: render_hw.py clean.mp3 out.mp4"""
import sys, json, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

REPO = '/home/claude/zachary-shorts/pipeline'
COVER = f'{REPO}/out/Embrace_Every_Scar_Facebook_Vertical.jpg'
FONT = f'{REPO}/fonts/gfonts/ofl/anton/Anton-Regular.ttf'
LYR = f'{REPO}/songs/embrace_every_scar/lyrics_final.json'
T0, T1 = 71.85, 84.75          # song clip
FPS = 30
W, H = 1080, 1920
GOLD = (255, 214, 64)

src, out = sys.argv[1:3]
DUR = T1 - T0
N = int(round(DUR * FPS))

# ---- base + revealed cover ----
base = np.array(Image.open(COVER).convert('RGB')).astype(np.float32)
y0, y1 = 400, 720
reg = base[y0:y1]
mx, mn = reg.max(2), reg.min(2)
mask = ((mx - mn) / (mx + 1) > 0.45) & (mx > 120)
lab, n = ndimage.label(mask)
comps = []
for i, o in enumerate(ndimage.find_objects(lab)):
    if (lab[o] == i + 1).sum() > 800:
        comps.append((o[0].start, o[1].start, i + 1))
line1 = sorted([c for c in comps if c[0] < 120], key=lambda c: c[1])
line2 = sorted([c for c in comps if c[0] >= 120], key=lambda c: c[1])
assert len(line1) == 7 and len(line2) == 9, (len(line1), len(line2))
keep_ids = [line1[i][2] for i in (2, 3, 4)] + [line2[i][2] for i in (1, 2, 3, 4)]
allm = lab > 0
keep = np.isin(lab, keep_ids)
keep_d = ndimage.binary_dilation(keep, iterations=10)          # include outline/glow
other_d = ndimage.binary_dilation(allm & ~keep, iterations=10) & ~keep_d

rev = base.copy()
r = rev[y0:y1]
# dim the other letters hard
g = r.mean(2, keepdims=True)
dim = np.broadcast_to(0.18 * g, r.shape)
r[other_d] = dim[other_d]
# recolor the hidden letters gold (keep their shading)
lum = (reg.max(2) / 255.0)[..., None]
goldarr = np.array(GOLD, np.float32)[None, None] * np.clip(lum * 1.15, 0, 1)
r[keep] = goldarr[keep]
rev[y0:y1] = r
# soft gold glow behind hidden letters
glow = np.zeros((H, W), np.float32)
glow[y0:y1][keep] = 1.0
glow = np.array(Image.fromarray((glow * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(18))).astype(np.float32) / 255
glow_rgb = glow[..., None] * np.array(GOLD, np.float32)[None, None] * 0.9
rev = np.clip(rev + glow_rgb * 0.6, 0, 255)
rev[y0:y1][keep] = goldarr[keep]

# ---- lyrics ----
lines = []
for l in json.load(open(LYR)):
    w = l.get('words')
    if not w: continue
    if w[-1]['e'] > T0 and w[0]['s'] < T1:
        lines.append([(x['w'], x['s'] - T0, x['e'] - T0) for x in w])

def F(sz): return ImageFont.truetype(FONT, sz)

def text_c(d, y, s, font, fill, stroke=8, cx=W // 2):
    b = d.textbbox((0, 0), s, font=font, stroke_width=stroke)
    x = cx - (b[2] - b[0]) // 2 - b[0]
    d.text((x, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return b[3] - b[1]

def ease(x): return 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 3

def pop(t, t0, dur=0.25):
    """scale factor for a quick pop-in"""
    x = (t - t0) / dur
    if x < 0: return 0
    if x >= 1: return 1
    return 0.6 + 0.55 * math.sin(x * math.pi / 2) - 0.15 * x

def draw_scaled(img, t, t0, y, s, font, fill, stroke=8):
    sc = pop(t, t0)
    if sc <= 0: return
    tmp = Image.new('RGBA', (W, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    h = text_c(d, 40, s, font, fill, stroke)
    tmp = tmp.crop((0, 0, W, h + 120))
    oh = tmp.height
    if abs(sc - 1) > 1e-3:
        nw, nh = max(1, int(W * sc)), max(1, int(oh * sc))
        tmp = tmp.resize((nw, nh), Image.LANCZOS)
        big = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        big.paste(tmp, ((W - nw) // 2, y - 40 + (oh - nh) // 2))
        img.alpha_composite(big)
    else:
        img.alpha_composite(tmp, (0, y - 40))

T_WAIT, T_REV, T_WORD, T_END = 4.0, 7.0, 9.3, 11.0
proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                         '-r', str(FPS), '-i', '-', '-ss', str(T0), '-t', str(DUR), '-i', src,
                         '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
                         '-pix_fmt', 'yuv420p', '-af', f'afade=t=in:d=0.08,afade=t=out:st={DUR-0.35}:d=0.35',
                         '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)

fH1, fH2, fBig, fSm, fLyr = F(62), F(112), F(170), F(64), F(76)
for i in range(N):
    t = i / FPS
    a = ease((t - T_REV) / 0.6)
    frame = base * (1 - a) + rev * a
    # zoom: steady push-in + punches
    z = 1.0 + 0.03 * (t / DUR)
    for tp in (T_WAIT, T_REV, T_WORD):
        if t >= tp: z += 0.02 * math.exp(-(t - tp) * 5)
    img = Image.fromarray(frame.astype(np.uint8))
    cx, cy = 540, 760
    nw, nh = W / z, H / z
    l = cx - nw / 2; tp_ = cy - cy / z
    img = img.crop((l, tp_, l + nw, tp_ + nh)).resize((W, H), Image.BICUBIC).convert('RGBA')
    d = ImageDraw.Draw(img)
    # top hook / payoff (above the title, clear of app UI)
    if t < T_WORD:
        text_c(d, 92, "THERE'S A HIDDEN WORD", fH1, (255, 255, 255))
        text_c(d, 165, "IN THIS TITLE", fH2, GOLD, 10)
    else:
        draw_scaled(img, t, T_WORD, 85, "BRAVERY", fBig, GOLD, 12)
    # middle strip (between title and head)
    if T_WAIT <= t < T_REV:
        draw_scaled(img, t, T_WAIT, 780, "WAIT FOR IT...", fSm, (255, 255, 255), 7)
    elif T_REV <= t < T_END:
        draw_scaled(img, t, T_REV, 780, "BRA + VERY", fSm, GOLD, 7)
    elif t >= T_END:
        draw_scaled(img, t, T_END, 780, "FULL SONG ON MY CHANNEL", fSm, (255, 255, 255), 7)
    # lyrics, word by word, forehead level (off his eyes)
    cur = None
    for ln in lines:
        if ln[0][1] - 0.15 <= t <= ln[-1][2] + 0.4: cur = ln
    if cur:
        shown = [w for w in cur if w[1] - 0.05 <= t]
        if shown:
            words = [w[0].upper() for w in shown]
            rows = [words] if len(' '.join(words)) <= 18 else [words[:math.ceil(len(words) / 2)], words[math.ceil(len(words) / 2):]]
            y = 1010
            for row in rows:
                s = ' '.join(row)
                # last spoken word in gold
                b = d.textbbox((0, 0), s, font=fLyr, stroke_width=7)
                x = W // 2 - (b[2] - b[0]) // 2 - b[0]
                for k, wd in enumerate(row):
                    isl = (row is rows[-1] and k == len(row) - 1)
                    d.text((x, y), wd, font=fLyr, fill=GOLD if isl else (255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0))
                    x += d.textlength(wd + ' ', font=fLyr)
                y += 96
    proc.stdin.write(np.array(img.convert('RGB')).tobytes())
proc.stdin.close(); proc.wait()
print('done', out, N, 'frames')
