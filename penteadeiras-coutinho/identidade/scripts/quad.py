import numpy as np
from PIL import Image, ImageDraw, ImageFilter
def quad(ph, seed, thr=None, tol=28):
    g = ph.convert("L").filter(ImageFilter.GaussianBlur(1.5)); a = np.asarray(g, np.int16)
    v = a[seed[1], seed[0]] if thr is None else thr
    m = Image.fromarray(((a > v - tol) * 255).astype("uint8")).copy(); m.load(); ImageDraw.floodfill(m, seed, 128)
    mm = np.asarray(m) == 128; ys, xs = np.nonzero(mm)
    pts = [(xs[np.argmin(xs+ys)], ys[np.argmin(xs+ys)]), (xs[np.argmax(xs-ys)], ys[np.argmax(xs-ys)]),
           (xs[np.argmax(xs+ys)], ys[np.argmax(xs+ys)]), (xs[np.argmin(xs-ys)], ys[np.argmin(xs-ys)])]
    return [tuple(map(int, p)) for p in pts], mm
def coeffs(dst, src):
    A = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()
def warp(design, q, size):
    w, h = design.size; c = coeffs(q, [(0, 0), (w, 0), (w, h), (0, h)])
    d = design.convert("RGBA").transform(size, Image.PERSPECTIVE, c, Image.BICUBIC)
    return d
