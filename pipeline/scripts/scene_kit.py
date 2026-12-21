"""Shared by the scenes made from Dec 21, 2026 on: his cut-out placed by eye position, simple grading, easing."""
import numpy as np, cv2
from scene_cover import split, him, A
from story_text import *
f32 = np.float32; FACE, MATTE = him()
XG, YG = np.meshgrid(np.arange(W, dtype=f32), np.arange(H, dtype=f32))
lum = lambda a: (a @ f32([.11, .59, .3]))[..., None]
def place(s, cx, ey):                  # his cut-out with the eyes centred at (cx, ey); returns image and 0..1 matte
    P = f32([[s, 0, cx - 535 * s], [0, s, ey - 446 * s]])
    f = cv2.warpAffine(FACE, P, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(f32)
    return f, cv2.warpAffine(MATTE, P, (W, H), borderMode=cv2.BORDER_REPLICATE)[..., None].astype(f32) / 255
def cool(f, k=.86): return lum(f) * f32([1.06, .84, .70]) * k + f * .12
def warm(f, k=1.0):
    f = f * f32([.80, .99, 1.16]) * k; mx = f.max(2, keepdims=True)
    return f * np.where(mx > 165, (165 + 62 * (1 - np.exp(-(mx - 165) / 62))) / np.maximum(mx, 1), 1)
def zoom(im, z, ox=540, oy=1200): return im if z == 1 else cv2.warpAffine(im, f32([[z, 0, ox - ox * z], [0, z, oy - oy * z]]), (W, H), borderMode=cv2.BORDER_REFLECT)
SHADE = (np.clip(1 - np.arange(H) / 900, 0, 1) * .34 + np.clip((np.arange(H) - 1560) / 360, 0, 1) * .42)[:, None, None].astype(f32)
def sprite(im, sp, al, x, y, ang=0, sc=1.0, shadow=0):      # paste a drawn object (float BGR, 0..1 alpha) centred at x, y
    h, w = al.shape; M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, sc); r = int(np.hypot(h, w) * sc / 2 + 26); M[0, 2] += r - w / 2 + (x % 1); M[1, 2] += r - h / 2 + (y % 1)
    s = cv2.warpAffine(sp.astype(f32), M, (2 * r, 2 * r)); a = cv2.warpAffine(al.astype(f32), M, (2 * r, 2 * r)); X, Y = int(np.floor(x)) - r, int(np.floor(y)) - r
    def put(src, k, X, Y):
        x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X + 2 * r, W), min(Y + 2 * r, H)
        if x1 > x0 and y1 > y0: q = k[y0 - Y:y1 - Y, x0 - X:x1 - X, None]; im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - q) + (src[y0 - Y:y1 - Y, x0 - X:x1 - X] if src is not None else 0) * q
    if shadow: put(None, cv2.GaussianBlur(a, (0, 0), 12) * shadow, X + 10, Y + 16)
    put(s, a, X, Y)
def drawn(w, h, fn, ss=2):             # draw with PIL at 2x, get (BGR float, alpha)
    im = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0)); fn(ImageDraw.Draw(im), ss, im); a = np.asarray(im.resize((w, h), Image.LANCZOS)).astype(f32); return a[..., 2::-1].copy(), a[..., 3] / 255
