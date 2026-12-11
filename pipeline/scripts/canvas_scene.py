#!/usr/bin/env python3
"""Spotify Canvas, the professional way (Dec 2026): a tall no-text scene he makes from a prompt,
his series portrait (same face as every cover) placed mid-frame and fading into the scene,
a slow push toward the horizon that eases back, and gently twinkling stars. 8 s, silent, loops.
Usage: canvas_scene.py scene.jpg out.mp4 [still.jpg]
Env: K (portrait scale, 0.52), HEAD_Y (head top y, 720), TINT (b,g,r multipliers, '1.06,1.0,0.93'),
     VX, VY (push-in centre, default the frame centre at the horizon line 0.62*H)"""
import sys, os, subprocess
import numpy as np, cv2

D = '/home/claude/zachary-shorts/pipeline'
scene, out = sys.argv[1], sys.argv[2]
still = sys.argv[3] if len(sys.argv) > 3 else None
W, H, FPS, N = 1080, 1920, 30, 240
K = float(os.environ.get('K', 0.52)); HEAD_Y = float(os.environ.get('HEAD_Y', 720))
TINT = np.array([float(v) for v in os.environ.get('TINT', '1.06,1.0,0.93').split(',')], np.float32)

# ---- scene (fill 1080x1920, centre crop)
sc = cv2.imread(scene)
s = max(W / sc.shape[1], H / sc.shape[0])
sc = cv2.resize(sc, (round(sc.shape[1] * s), round(sc.shape[0] * s)), interpolation=cv2.INTER_AREA)
x0, y0 = (sc.shape[1] - W) // 2, (sc.shape[0] - H) // 2
sc = sc[y0:y0 + H, x0:x0 + W]
VX = float(os.environ.get('VX', W / 2)); VY = float(os.environ.get('VY', 0.62 * H))

# ---- portrait: same matte/transform as the covers (built for a 1668 square), rescaled for this frame
P = cv2.imread(f'{D}/assets/face_src.jpg').astype(np.float32)
mP = cv2.imread(f'{D}/songs/say_thank_you_for_me/matte.png', 0).astype(np.float32) / 255
M = np.load(f'{D}/songs/say_thank_you_for_me/M_face.npy').astype(np.float64)
core = cv2.erode((mP > 0.95).astype(np.float32), np.ones((5, 5), np.uint8))   # defringe edges
F = cv2.GaussianBlur(P * core[..., None], (0, 0), 4) / np.maximum(cv2.GaussianBlur(core, (0, 0), 4), 1e-4)[..., None]
band = cv2.GaussianBlur(cv2.dilate(((mP > 0.02) & (mP < 0.98)).astype(np.float32), np.ones((7, 7), np.uint8)), (0, 0), 2)[..., None]
P = P * (1 - band) + F * band
k = K * 1668 / 1668
ty = HEAD_Y - K * 462; tx = W / 2 - K * 855
M2 = M * K; M2[0, 2] = M[0, 2] * K + tx; M2[1, 2] = M[1, 2] * K + ty
Pw = cv2.warpAffine(P, M2, (W, H), flags=cv2.INTER_LANCZOS4) * TINT
a = cv2.warpAffine(mP, M2, (W, H), flags=cv2.INTER_LINEAR)
a = cv2.GaussianBlur(np.clip((a - 0.08) / 0.84, 0, 1), (0, 0), 0.8)
yy = np.arange(H, dtype=np.float32)[:, None]
xx0 = np.arange(W, dtype=np.float32)[None, :]
bottom = K * 1667 + ty
FADE = float(os.environ.get('FADE', 0.42))
if FADE > 0: a *= np.clip((bottom - 30 - yy) / (FADE * (bottom - HEAD_Y)), 0, 1) ** 1.3   # fade shoulders into the scene
right = M2[0, 0] * P.shape[1] + M2[0, 2]
a *= np.clip((right - 4 - xx0) / 70, 0, 1)   # source hoodie is cut at its right edge
a3 = a[..., None]

# ---- stars to twinkle: small bright points in the sky (above the horizon)
g = cv2.cvtColor(sc, cv2.COLOR_BGR2GRAY).astype(np.float32)
top = g - cv2.GaussianBlur(g, (0, 0), 3)
pts = np.argwhere((top > 38) & (np.arange(H)[:, None] < 0.58 * H))
rng = np.random.default_rng(7)
if len(pts) > 900: pts = pts[rng.choice(len(pts), 900, replace=False)]
phase = rng.uniform(0, 2 * np.pi, len(pts)); cyc = rng.integers(1, 4, len(pts))   # whole cycles per loop
star = np.zeros((len(pts), 1, 1), np.float32)

# vignette + gentle bottom darkening for depth (static)
xx = np.arange(W, dtype=np.float32)[None, :]
vig = (1 - 0.28 * np.clip(((xx - W / 2) / (W * 0.8)) ** 2 + ((yy - H * 0.5) / (H * 0.75)) ** 2, 0, 1))
vig *= 1 - 0.25 * np.clip((yy - 0.82 * H) / (0.18 * H), 0, 1)
vig3 = vig[..., None].astype(np.float32)

def frame(i):
    t = i / N
    z = 1 + 0.045 * (1 - np.cos(2 * np.pi * t)) / 2                 # push in, ease back: seamless loop
    A = np.float32([[z, 0, VX * (1 - z)], [0, z, VY * (1 - z)]])
    bg = cv2.warpAffine(sc, A, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    # twinkle: brighten/dim each star point by up to ±35%
    if len(pts):
        f = 1 + 0.35 * np.sin(2 * np.pi * cyc * t + phase)
        py = np.clip(((pts[:, 0] - VY) * z + VY).round().astype(int), 0, H - 1)
        px = np.clip(((pts[:, 1] - VX) * z + VX).round().astype(int), 0, W - 1)
        bg[py, px] *= f[:, None]
    zf = 1 + 0.012 * (1 - np.cos(2 * np.pi * t)) / 2               # portrait moves less: depth
    Af = np.float32([[zf, 0, W / 2 * (1 - zf)], [0, zf, HEAD_Y * (1 - zf)]])
    pw = cv2.warpAffine(Pw, Af, (W, H), flags=cv2.INTER_LINEAR)
    al = cv2.warpAffine(a, Af, (W, H), flags=cv2.INTER_LINEAR)[..., None]
    img = (bg * (1 - al) + pw * al) * vig3
    return np.clip(img, 0, 255).astype(np.uint8)

if still:
    cv2.imwrite(still, frame(0), [cv2.IMWRITE_JPEG_QUALITY, 92]); print(still)
if out != '-':
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18',
                          '-pix_fmt', 'yuv420p', '-an', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); print(out)
