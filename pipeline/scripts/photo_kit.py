"""Shared by the photo-real scenes: loads a picture (points are in its own pixels at width 1455), camera push, film finish."""
from scene_kit import *
BW = 1240; K = BW / 1455; rng = np.random.default_rng(9)
def plate(name):
    p = cv2.imread(A + '/assets/plates/' + name); p = cv2.resize(p, (BW, int(round(p.shape[0] * BW / p.shape[1]))), interpolation=cv2.INTER_AREA).astype(f32); return (p / 255) ** 2.2
BH = int(round(2720 * BW / 1536)); X, Y = np.meshgrid(np.arange(BW, dtype=f32), np.arange(BH, dtype=f32)); XI, YI = X / K, Y / K
L_ = lambda a: (a @ f32([.11, .59, .30]))[..., None]
def poly(pts, soft=1.0, ss=4): m = np.zeros((BH, BW), np.uint8); cv2.fillPoly(m, [np.int32(np.array(pts) * K * 16)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m.astype(f32) / 255, (0, 0), soft)
def cut(img, pts, grow=9):             # refine a rough outline to the real edges in the photo
    s = (np.clip(img, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8); m = (poly(pts, .5) > .5).astype(np.uint8); k = np.ones((2 * grow + 1,) * 2, np.uint8); g = np.full(m.shape, cv2.GC_BGD, np.uint8); g[cv2.dilate(m, k) > 0] = cv2.GC_PR_BGD; g[m > 0] = cv2.GC_PR_FGD; g[cv2.erode(m, k) > 0] = cv2.GC_FGD
    cv2.grabCut(s, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK); r = ((g == 1) | (g == 3)).astype(np.uint8); r = cv2.morphologyEx(cv2.morphologyEx(r, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); return cv2.GaussianBlur(r.astype(f32), (0, 0), 1.0)
YS = YG / H
def finish(im, t, T, C, top=None, gain=1.28, push=(.028, .050), cy=.526, near0=.27, drift=6, shade=.85, dy=0, z0=1.012):
    im = im * (1 + .18 * im) / (1 + im * .55) * gain; im = 255 * np.clip(im, 0, 1) ** (1 / 2.2); u = t / T; near = np.clip((YS - near0) / (1 - near0), 0, 1); z = (W / BW) * (z0 + push[0] * u + (push[1] * u + .004) * near)
    im = cv2.remap(im.astype(f32), ((XG - 540) / z + BW / 2 + (drift - 2 * drift * u) * (1 - near)).astype(f32), ((YG - 1010) / z + BH * cy + dy).astype(f32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    im = im * (1 - SHADE * shade) + rng.normal(0, 2.0, (H, W, 1)).astype(f32) * (.6 + .4 * np.sin(np.pi * np.clip(im[..., 1:2] / 255, 0, 1))); return words(im, t, C, top)

def plate916(name):                     # 1152x2048 pictures (Meta): linear picture, grids, points in the picture's own pixels, scale
    p = cv2.imread(A + '/assets/plates/' + name); r = BW / 1152; h = int(round(p.shape[0] * r)); p = cv2.resize(p, (BW, h), interpolation=cv2.INTER_CUBIC).astype(f32); x, y = np.meshgrid(np.arange(BW, dtype=f32), np.arange(h, dtype=f32)); return (np.clip(p, 0, 255) / 255) ** 2.2, x, y, x / r, y / r, r
def smoke(shape, x, y, t, tall, wide, seed=0, rise=95., curl=1.0):   # soft wisps going up from (x, y), 0..1; made small and enlarged
    h, w = shape; q = 4; yy, xx = np.mgrid[0:h // q, 0:w // q].astype(f32) * q; u = np.clip((y - yy) / tall, 0, 1); out = 0
    for i in range(3):
        c = x + wide * u ** .8 * curl * (np.sin(u * 5.2 - t * rise / tall * 5.2 + seed + i * 2.1) * .8 + .5 * np.sin(u * 11 - t * rise / tall * 11 + i * 1.3 + seed)); s = 3 + wide * (.10 + .42 * u); out = out + np.exp(-((xx - c) / s) ** 2) * (.55 + .45 * np.sin(u * 7 - t * 1.7 + i * 2 + seed))
    out = out * np.clip(u / .05, 0, 1) * (1 - u) ** 1.5 * (yy < y); return cv2.resize(np.maximum(out, 0).astype(f32) / 2, (w, h))[..., None]
def shape916(pts, r, h, soft=1.0): m = np.zeros((h, BW), np.uint8); cv2.fillPoly(m, [np.int32(np.array(pts) * r * 16)], 255, cv2.LINE_AA, 4); return cv2.GaussianBlur(m.astype(f32) / 255, (0, 0), soft)[..., None]
def on_screen(im, ui, quad, r, power=1.0):      # light up a phone in the photo: ui = RGB picture, quad = the glass corners TL TR BR BL
    h, w = ui.shape[:2]; M = cv2.getPerspectiveTransform(f32([[0, 0], [w, 0], [w, h], [0, h]]), f32(np.array(quad) * r)); s = cv2.GaussianBlur(ui, (0, 0), 1.0); L = cv2.warpPerspective((s[..., 2::-1].astype(f32) / 255) ** 2.2, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA)
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([w * .025, h * .012, w * .975, h * .988], int(w * .11), fill=255); a = cv2.warpPerspective(np.asarray(m).astype(f32) / 255, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_AREA)[..., None]
    b = cv2.resize(cv2.GaussianBlur(cv2.resize(L * a, (BW // 8, im.shape[0] // 8), interpolation=cv2.INTER_AREA), (0, 0), 5), (im.shape[1], im.shape[0])); return im + (L * a * 1.35 + b * .55) * power
def spill(shape, x, y, reach, r, sx=1.0, sy=1.0): yy, xx = np.mgrid[0:shape[0], 0:shape[1]].astype(f32) / r; return 1 / (1 + (((xx - x) / sx) ** 2 + ((yy - y) / sy) ** 2) / reach ** 2)[..., None]
