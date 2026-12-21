"""Splits a song's vertical cover into: the scene without him (title band rebuilt) and him as a cut-out, so things can move between them.
The covers all place his portrait the same way: portrait scale S, eyes at (EX, EY) in the 1080x1920 cover."""
import cv2, numpy as np, os
W, H = 1080, 1920
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def him():
    f = cv2.resize(cv2.imread(A + '/assets/face_src.jpg'), (1080, 1080)); m = cv2.resize(cv2.imread(A + '/assets/face_matte.png', 0), (1080, 1080))
    return f, cv2.GaussianBlur(cv2.erode(m, np.ones((5, 5), np.uint8)), (0, 0), 1.6)
def align(cover):                      # find his portrait in the cover (scale, x, y)
    f, m = him(); g = cv2.cvtColor(cover, cv2.COLOR_BGR2GRAY); best = (-1,)
    for s in np.arange(.80, 1.12, .01):
        p = cv2.cvtColor(cv2.resize(f[250:900, 260:820], None, fx=s, fy=s), cv2.COLOR_BGR2GRAY); r = cv2.matchTemplate(g, p, cv2.TM_CCOEFF_NORMED); _, v, _, q = cv2.minMaxLoc(r)
        if v > best[0]: best = (v, s, q[0] - 260 * s, q[1] - 250 * s)
    return best
def split(path, top=None):
    c = cv2.imread(path); v, s, tx, ty = align(c); f, m = him()
    M = np.float32([[s, 0, tx], [0, s, ty]]); mk = cv2.warpAffine(m, M, (W, H)); hole = cv2.dilate(mk, np.ones((31, 31), np.uint8)) > 8
    q = cv2.resize(c, (270, 480)).astype(np.float32); w = 1 - cv2.dilate(cv2.resize(hole.astype(np.uint8) * 255, (270, 480)), np.ones((5, 5), np.uint8)).astype(np.float32) / 255
    num = sum(cv2.GaussianBlur(q * w[..., None], (0, 0), g) * k for g, k in ((6, 1), (18, .05), (60, .002))); den = sum(cv2.GaussianBlur(w, (0, 0), g) * k for g, k in ((6, 1), (18, .05), (60, .002)))[..., None] + 1e-6
    fill = cv2.resize(num / den, (W, H), interpolation=cv2.INTER_CUBIC); k = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 6)[..., None]
    return c.astype(np.float32) * (1 - k) + fill * k, (v, s, tx, ty)
