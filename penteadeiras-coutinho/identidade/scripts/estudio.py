"""Mockups de estúdio em fundo liso nas cores da marca (fotos Pexels com o fundo recolorido)."""
import os, sys, numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quad import quad, warp
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../.."); ST = f"{R}/identidade/fotos"; MAR = f"{R}/marca"
OUT = f"{R}/mockups-estudio"; os.makedirs(OUT, exist_ok=True); P = "penteadeiras-coutinho"
CAFE, CREME = np.array([43,33,24], float), np.array([243,232,211], float)
def L(n, w): im = Image.open(f"{MAR}/{P}-{n}.png").convert("RGBA"); return im.resize((w, int(im.height*w/im.width)), Image.LANCZOS)
def recolor(ph, mask, color, ref):
    """troca o fundo neutro pela cor da marca mantendo luz e sombra"""
    a = np.asarray(ph, np.float32); lum = a.mean(2, keepdims=True); s = lum / ref
    new = np.clip(color * s, 0, 255); m = mask[..., None]
    return Image.fromarray((a * (1 - m) + new * m).astype("uint8"))
def save(im, name, cx=.5, cy=.5, zoom=1.0):
    W, Hh = 1080, 1350; k = max(W / im.width, Hh / im.height) * zoom; im = im.resize((int(im.width*k)+1, int(im.height*k)+1), Image.LANCZOS)
    x = int(np.clip(im.width*cx - W/2, 0, im.width-W)); y = int(np.clip(im.height*cy - Hh/2, 0, im.height-Hh))
    im.crop((x, y, x+W, y+Hh)).convert("RGB").save(f"{OUT}/{P}-estudio-{name}.jpg", quality=94); print("ok", name)

# celular na mão, fundo creme, tela café com o símbolo
ph = Image.open(f"{ST}/stock/estudio/p8217475.jpg").convert("RGB")
q, scr = quad(ph, (850, 1300), tol=20)
a = np.asarray(ph.filter(ImageFilter.GaussianBlur(2)), np.float32); sat = a.max(2) - a.min(2); lum = a.mean(2)
bg = np.clip((14 - sat) / 6, 0, 1) * np.clip((lum - 120) / 30, 0, 1)
bg = np.asarray(Image.fromarray((bg * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255
ref = np.percentile(lum[bg > .9], 70)
ph = recolor(ph, bg, CREME, ref)
w, h = 600, 1300; d = Image.new("RGBA", (w, h), (43, 33, 24, 255)); lg = L("monograma-creme", 330); d.alpha_composite(lg, ((w-lg.width)//2, (h-lg.height)//2))
cx_, cy_ = sum(p[0] for p in q)/4, sum(p[1] for p in q)/4; q = [(cx_+(x-cx_)*1.045, cy_+(y-cy_)*1.02) for x, y in q]
wd = np.asarray(warp(d, q, ph.size), np.float32); al = wd[..., 3:4] / 255
base = np.asarray(ph, np.float32); ph = Image.fromarray((base * (1 - al) + wd[..., :3] * al).astype("uint8"))
save(ph, "celular", cy=.5)

# ecobag no café: o fundo cinza vira café, a sombra continua
from PIL import ImageDraw
ph = Image.open(f"{R}/mockups-foto/{P}-foto-ecobag.jpg").convert("RGB")
a = np.asarray(ph.filter(ImageFilter.GaussianBlur(2)), np.float32); lum = a.mean(2)
body = [(196, 446), (500, 414), (926, 418), (934, 800), (922, 1246), (172, 1246), (178, 800)]
def poly(pts, grow):
    im = Image.new("L", ph.size, 0); ImageDraw.Draw(im).polygon(pts, fill=255)
    im = im.filter(ImageFilter.MaxFilter(grow) if grow > 0 else ImageFilter.MinFilter(-grow)); return np.asarray(im, np.float32) / 255
inner, outer = poly(body, -3), poly(body, -3)
hb = np.zeros_like(lum); hb[100:430, 380:720] = 1
bright = np.clip((lum - 165) / 18, 0, 1)
bag = np.maximum(inner, np.maximum(outer, hb) * bright)
bg = 1 - np.asarray(Image.fromarray((bag * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
ref = np.percentile(lum[bg > .9], 75)
save(recolor(ph, bg, CAFE * 1.08, ref), "ecobag")
