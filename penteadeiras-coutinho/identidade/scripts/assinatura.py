"""Assina os slides com o N da NYDE no canto inferior direito (branco em fundo escuro, preto em fundo claro)."""
import sys, glob, os, numpy as np
from PIL import Image
K = "/home/user/nydeprojetos/nyde/acervo/a/kit"
src, dst = sys.argv[1], sys.argv[2]
def mark(color, h):
    im = Image.open(f"{K}/nyde-monograma-{color}.png").convert("RGBA"); bb = im.getbbox(); im = im.crop(bb)
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
for f in sorted(glob.glob(f"{src}/nyde-penteadeiras-coutinho-*.jpg")):
    n = os.path.basename(f)
    im = Image.open(f).convert("RGBA")
    if n.endswith("-11.jpg"): im.convert("RGB").save(f"{dst}/{n}", quality=94); continue  # convite já tem a marca
    h = 34; m = 46; box = (im.width - m - 60, im.height - m - 60, im.width - m, im.height - m)
    lum = np.asarray(im.crop(box).convert("L"), np.float32).mean()
    mk = mark("branco" if lum < 140 else "preto", h); a = mk.split()[3].point(lambda v: int(v * .78)); mk.putalpha(a)
    im.alpha_composite(mk, (im.width - m - mk.width, im.height - m - h))
    im.convert("RGB").save(f"{dst}/{n}", quality=94); print(n, "branco" if lum < 140 else "preto")
