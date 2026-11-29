"""Segunda leva de mockups limpos com fotos do Pexels (licença Pexels, uso livre)."""
import os, sys, numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quad import quad, warp
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../.."); ST = f"{R}/identidade/fotos/stock/novas"; MAR = f"{R}/marca"
OUT = f"{R}/mockups-foto"; P = "penteadeiras-coutinho"
CAFE, CREME, PAPEL = (43,33,24), (243,232,211), (251,246,238)
def L(n, w): im = Image.open(f"{MAR}/{P}-{n}.png").convert("RGBA"); return im.resize((w, int(im.height*w/im.width)), Image.LANCZOS)
def design(w, h, bg, logo, lw):
    d = Image.new("RGBA", (w, h), bg + (255,)); lg = L(logo, int(w*lw)); d.alpha_composite(lg, ((w-lg.width)//2, (h-lg.height)//2)); return d
def put(ph, q, des, clean=0, mask=None, white=None):
    """aplica o design no quadrilátero mantendo a luz da foto"""
    g = ph.convert("L")
    if clean:
        a = np.asarray(g, np.float32); ok = (a > np.percentile(a, 60) - 18).astype(np.float32)
        ok = np.asarray(Image.fromarray((ok*255).astype("uint8")).filter(ImageFilter.MinFilter(9)), np.float32) / 255
        bl = lambda x: np.asarray(Image.fromarray(np.clip(x, 0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(clean)), np.float32)
        g = Image.fromarray(np.clip(bl(a * ok) / np.maximum(bl(ok*255)/255, 1e-2), 0, 255).astype("uint8"))
    else: g = g.filter(ImageFilter.GaussianBlur(2))
    s = np.asarray(g, np.float32)[..., None]; s = np.clip(s / (white or np.percentile(s[np.asarray(warp(Image.new("L",(9,9),255), q, ph.size))[..., 3] > 0], 98)), 0, 1.04)
    w = np.asarray(warp(des, q, ph.size), np.float32); a = w[..., 3:4] / 255
    if mask is not None: a = a * mask[..., None]
    base = np.asarray(ph, np.float32); out = base * (1 - a) + np.clip(w[..., :3] * s, 0, 255) * a
    return Image.fromarray(out.astype("uint8"))
def save(im, name, cx=.5, cy=.5, zoom=1.0, size=(1080, 1350)):
    W, Hh = size; k = max(W / im.width, Hh / im.height) * zoom; im = im.resize((int(im.width*k)+1, int(im.height*k)+1), Image.LANCZOS)
    x = int(np.clip(im.width*cx - W/2, 0, im.width-W)); y = int(np.clip(im.height*cy - Hh/2, 0, im.height-Hh))
    im.crop((x, y, x+W, y+Hh)).convert("RGB").save(f"{OUT}/{P}-foto-{name}.jpg", quality=93); print("ok", name)
def bright(ph, thr): return np.asarray(ph.convert("L").filter(ImageFilter.GaussianBlur(1.2)), np.float32).clip(thr-25, thr) / 25 - (thr-25)/25

def grey(ph):
    a = np.asarray(ph.filter(ImageFilter.GaussianBlur(1.2)), np.float32); sat = a.max(2) - a.min(2)
    return np.clip((22 - sat) / 8, 0, 1)
# cartão na mão (fundo escuro): frente café
ph = Image.open(f"{ST}/p4066294.jpg").convert("RGB"); q, _ = quad(ph, (580, 432))
cx_, cy_ = sum(p[0] for p in q)/4, sum(p[1] for p in q)/4; q = [(cx_+(x-cx_)*1.1, cy_+(y-cy_)*1.16) for x, y in q]
ph = put(ph, q, design(850, 520, CREME, "logo-metalica", .55), mask=bright(ph, 140) * grey(ph), white=225)
save(ph, "cartao-mao", cx=.42, cy=.5)
# cartão na mão (mulher): verso creme
ph = Image.open(f"{ST}/p5240020.jpg").convert("RGB"); q = [(728, 442), (1218, 442), (1215, 760), (725, 757)]
ph = put(ph, q, design(850, 550, CREME, "logo-metalica", .6), mask=bright(ph, 185))
save(ph, "cartao-mao-creme", cx=.6, cy=.5)
# papel com prendedor e galhos de pinheiro
ph = Image.open(f"{ST}/p5485174.jpg").convert("RGB"); q, _ = quad(ph, (800, 520))
ph = put(ph, q, design(1000, 1000, PAPEL, "logo-metalica", .58))
save(ph, "papel-natal", cx=.5, cy=.5)
# bloco espiral no concreto
ph = Image.open(f"{ST}/p8947692.jpg").convert("RGB"); q, _ = quad(ph, (900, 1170))
ph = put(ph, q, design(700, 1000, CREME, "logo-metalica", .62))
save(ph, "bloco", cx=.55, cy=.52)
# sacola de papel pendurada na porta (apaga o texto original)
ph = Image.open(f"{ST}/p18362173.jpg").convert("RGB"); q = [(679, 999), (1060, 1025), (942, 1670), (585, 1599)]
ph = put(ph, q, design(700, 1000, PAPEL, "logo-cafe", .66), clean=14)
save(ph, "sacola-porta", cx=.5, cy=.55, zoom=1.7)
# logo dourada sobre madeira escura (gravação na penteadeira)
ph = Image.open(f"{ST}/p4709011.jpg").convert("RGB"); lg = L("logo-metalica-clara", 860)
sh = Image.new("RGBA", ph.size); sh.alpha_composite(lg, ((ph.width-lg.width)//2+3, (ph.height-lg.height)//2+5))
sa = np.asarray(sh.filter(ImageFilter.GaussianBlur(4)), np.float32)[..., 3:4] / 255 * .55
base = np.asarray(ph, np.float32) * (1 - sa); im = Image.fromarray(base.astype("uint8")).convert("RGBA")
im.alpha_composite(lg, ((ph.width-lg.width)//2, (ph.height-lg.height)//2)); save(im, "madeira-dourado")
# pote creme com tampa dourada: logo curvada
ph = Image.open(f"{ST}/p30345423.jpg").convert("RGB")
lg = L("logo-cafe", 300); lw, lh = lg.size; arr = np.asarray(lg); Rr = 240; out = np.zeros((lh, 2*Rr, 4), np.uint8)
for X in range(2*Rr):
    u = (X - Rr) / Rr; src = int(np.arcsin(np.clip(u, -.99, .99)) * Rr + lw/2)
    if abs(u) < .95 and 0 <= src < lw: out[:, X] = arr[:, src]
lay = Image.new("RGBA", ph.size); lay.alpha_composite(Image.fromarray(out, "RGBA"), (780 - Rr, 1490 - lh//2))
s = np.asarray(ph.convert("L").filter(ImageFilter.GaussianBlur(3)), np.float32)[..., None] / 225
c = np.asarray(lay, np.float32); a = c[..., 3:4] / 255 * .92
mix = np.asarray(ph, np.float32) * (1 - a) + np.clip(c[..., :3] * np.clip(s, 0, 1.05), 0, 255) * a
save(Image.fromarray(mix.astype("uint8")), "pote", cy=.55)

# fachada real: troca o letreiro por letras da logo em bronze com luz por trás
ph = Image.open(f"{R}/identidade/fotos/stock/fachada/p33749057.jpg").convert("RGB")
band = ph.crop((120, 190, 1480, 330)); band2 = ph.crop((120, 330, 1480, 400))
ph.paste(band, (120, 396)); ph.paste(band2.transpose(Image.FLIP_TOP_BOTTOM), (120, 470))
edge = ph.crop((120, 380, 1480, 540)).filter(ImageFilter.GaussianBlur(1)); ph.paste(edge, (120, 380))
lg = L("logo-metalica", 640); x0, y0 = (ph.width - lg.width)//2, 330 - lg.height//2
a = lg.split()[3]
glow = Image.new("L", ph.size); glow.paste(a, (x0, y0)); glow = glow.filter(ImageFilter.GaussianBlur(22))
gl = np.asarray(glow, np.float32)[..., None] / 255 * .55
sh = Image.new("L", ph.size); sh.paste(a, (x0 + 7, y0 + 12)); sh = sh.filter(ImageFilter.GaussianBlur(6))
sa = np.asarray(sh, np.float32)[..., None] / 255 * .45
base = np.asarray(ph, np.float32); base = base * (1 - sa) + np.array([255, 214, 160]) * gl * .5 + base * gl * .15
im = Image.fromarray(np.clip(base, 0, 255).astype("uint8")).convert("RGBA"); im.alpha_composite(lg, (x0, y0))
save(im.crop((0, 0, 1600, 2000)), "fachada-real", cy=.5)
