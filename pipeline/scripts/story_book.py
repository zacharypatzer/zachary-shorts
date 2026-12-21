"""Ending for the book Shorts: the scene dims and the real cover comes up."""
import cv2, numpy as np, os
from story_text import W, H, sm
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
def load(n, ch=980, gain=1.12, edge=(150, 150, 150)):
    c = cv2.imread(A + f'/assets/book_covers/book{n}.jpg'); c = cv2.resize(c, (int(c.shape[1] * ch / c.shape[0]), ch), interpolation=cv2.INTER_AREA).astype(np.float32); c = np.minimum(c * gain + 3, 255); c[:3] = c[-3:] = c[:, :3] = c[:, -3:] = edge; return c
def end(im, t, t0, T, cover, dim=.90):
    e = sm((t - t0) / .6)
    if e <= 0: return im
    ch, cw = cover.shape[:2]; im = im * (1 - dim * e); z = .92 + .08 * e + .02 * (t - t0) / (T - t0); w, h = int(cw * z), int(ch * z); x, y = 540 - w // 2, int(1165 - h / 2 + 160 * (1 - e))
    s = np.zeros((H // 8, W // 8), np.float32); cv2.rectangle(s, (x // 8, y // 8 + 3), ((x + w) // 8, (y + h) // 8 + 4), 1, -1); im = im * (1 - .5 * e * cv2.resize(cv2.GaussianBlur(s, (0, 0), 5), (W, H))[..., None])
    im[y:y + h, x:x + w] = im[y:y + h, x:x + w] * (1 - e) + cv2.resize(cover, (w, h), interpolation=cv2.INTER_AREA) * e; return im
