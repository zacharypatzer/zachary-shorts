"""Shared by the scene Shorts: the one text track (hook card, then sung words as big type), the pill, and the encoder."""
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; _f = {}
font = lambda z: _f.setdefault(z, ImageFont.truetype(FB, z)); _d = ImageDraw.Draw(Image.new('RGB', (8, 8)))
sm = lambda x: (lambda q: q * q * (3 - 2 * q))(min(max(x, 0.), 1.))
def fit(cards):
    for c in cards:
        for r in c['rows']:
            z = r.get('max', 150)
            while _d.textlength(' '.join(x[0] for x in r['w']), font=font(z)) > 930: z -= 2
            r['z'] = z
def words(im, t, C, top=None):
    """im: BGR float; top: optional (text, colour) row above the words (clock, counter)"""
    fr = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)[..., ::-1]); d = ImageDraw.Draw(fr); ACC = C['accent']
    tag = [g for g in C['tags'] if g[0] <= t][-1][1]; f_ = font(36); w_ = d.textlength(tag, font=f_)
    if w_ > 960: f_ = font(int(36 * 960 / w_)); w_ = d.textlength(tag, font=f_)      # long song titles
    d.rounded_rectangle([W / 2 - w_ / 2 - 26, 178, W / 2 + w_ / 2 + 26, 240], 31, fill=(0, 0, 0), outline=ACC, width=3)
    d.text((W / 2, 209), tag, font=f_, fill='#fff', anchor='mm')
    c = [c for c in C['cards'] if c['at'] <= t][-1]; y = 276
    if top: d.text((W / 2, y + 44), top[0], font=font(92), fill=top[1], anchor='mm', stroke_width=9, stroke_fill=(0, 0, 0)); y += 108
    for r in c['rows']:
        z = r['z']; f_ = font(z); x = W / 2 - d.textlength(' '.join(q[0] for q in r['w']), font=f_) / 2
        for q, s in r['w']:
            wd = d.textlength(q, font=f_)
            if t >= s - .05:
                k = max(0, 1 - (t - s + .05) / .16) if s > 0 else 0
                d.text((x + wd / 2, y + z * .5), q, font=font(int(z * (1 + .12 * k))), fill=r['c'], anchor='mm', stroke_width=max(8, z // 12), stroke_fill=(0, 0, 0))
            x += wd + d.textlength(' ', font=f_)
        y += int(z * 1.08) + 6
    return fr
def run(frame, C, argv):
    if '--stills' in argv:
        for i, q in enumerate(argv[argv.index('--stills') + 1:]): frame(float(q)).save(f"{C['out'][:-4]}_{i:02d}.jpg", quality=90)
        return 0
    ff = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', C['audio'],
        '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', C['out']], stdin=subprocess.PIPE)
    for i in range(int(C['dur'] * FPS)): ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); return ff.wait()
