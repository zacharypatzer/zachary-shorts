#!/usr/bin/env python3
"""Spotify Canvas loop from a song's 1080x1920 vertical cover (Dec 2026).
No text (Spotify shows the title itself): the title/name band is painted over with the
background colours just above and below it, softened, and a slow push-in eases in and
back out so the 8-second clip loops with no jump. Silent (Canvas has no sound).
Usage: canvas_make.py cover.jpg out.mp4 band_top band_bottom   (pixels on the 1080x1920 cover)"""
import sys, subprocess, os, tempfile
import numpy as np
from PIL import Image, ImageFilter

src, out, y1, y2 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
W, H = 1080, 1920
im = np.asarray(Image.open(src).convert('RGB').resize((W, H))).astype(np.float32)
a = im[max(y1 - 8, 0):y1].mean(0); b = im[y2:y2 + 8].mean(0)   # rows just above / below the text
t = np.linspace(0, 1, y2 - y1)[:, None, None]
im[y1:y2] = (1 - t) * a + t * b
img = Image.fromarray(im.clip(0, 255).astype(np.uint8))
# soften the repaired band and blend its edges
pad = 60
top = max(y1 - pad, 0)
soft = img.crop((0, top, W, min(y2 + pad, H))).filter(ImageFilter.GaussianBlur(18))
m = np.full((soft.height, W), 255, np.uint8)
for i in range(pad):
    m[i, :] = int(255 * i / pad); m[-1 - i, :] = int(255 * i / pad)
img.paste(soft, (0, top), Image.fromarray(m))
tmp = tempfile.mkdtemp(); still = os.path.join(tmp, 'still.png')
img.resize((W * 2, H * 2), Image.LANCZOS).save(still)  # 2x so the slow zoom stays smooth
fps, n = 30, 240  # 8 s
z = f"1+0.06*(1-cos(2*PI*on/{n}))/2"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', still, '-vf',
                f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={fps},format=yuv420p",
                '-frames:v', str(n), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-an',
                '-movflags', '+faststart', out], check=True)
print(out)
