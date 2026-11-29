"""Mockups realistas: logo aplicada em fotos gratuitas do Pexels (licença Pexels, uso comercial livre)."""
import os, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageChops
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../.."); ST = f"{R}/identidade/fotos/stock"; MAR = f"{R}/marca"
OUT = f"{R}/mockups-foto"; os.makedirs(OUT, exist_ok=True); P = "penteadeiras-coutinho"
CAFE, CHOC, CARA, BRONZE, BEGE, CREME = (43,33,24), (89,64,43), (137,97,58), (181,139,86), (216,185,138), (243,232,211)
def L(n, w): im = Image.open(f"{MAR}/{P}-{n}.png").convert("RGBA"); return im.resize((w, int(im.height*w/im.width)), Image.LANCZOS)
def shade(photo, box, blur=2, lo=None):
    """mapa de luz da área (0..1), normalizado pelo ponto mais claro"""
    a = np.asarray(photo.crop(box).convert("L").filter(ImageFilter.GaussianBlur(blur)), dtype=np.float32)
    m = np.percentile(a, 99.5); s = np.clip(a / m, lo or 0, 1.08)
    return s[..., None]
def apply(photo, box, design, blur=2, strength=1.0, lo=None):
    """troca a área por 'design' (RGB do tamanho da caixa) mantendo luz/sombra da foto"""
    s = shade(photo, box, blur, lo); s = 1 - strength * (1 - s)
    d = np.asarray(design.convert("RGB"), dtype=np.float32) * s
    photo.paste(Image.fromarray(np.clip(d, 0, 255).astype("uint8")), box[:2])
def save(im, name, size=(1080, 1350)):
    W, Hh = size; k = max(W / im.width, Hh / im.height); im = im.resize((int(im.width*k)+1, int(im.height*k)+1), Image.LANCZOS)
    x = (im.width - W)//2; y = (im.height - Hh)//2; im.crop((x, y, x+W, y+Hh)).convert("RGB").save(f"{OUT}/{P}-foto-{name}.jpg", quality=93); print("ok", name)

# 1 · faixa na parede de tijolo, com a sombra das folhas passando por cima
ph = Image.open(f"{ST}/p12883028.jpg").convert("RGB"); box = (232, 306, 1366, 786); w, h = box[2]-box[0], box[3]-box[1]
d = Image.new("RGB", (w, h), CAFE); lg = L("logo-metalica-clara", int(w*.42)); d.paste(lg, ((w-lg.width)//2, (h-lg.height)//2), lg)
apply(ph, box, d, blur=1.5, strength=.9)
save(ph.crop((60, 0, 1540, 1067)), "faixa-tijolo", (1080, 1350))

# 2 · caneca: logo curvada no cilindro
ph = Image.open(f"{ST}/q13360742.jpg").convert("RGB")
cx, x0, x1, y0, y1 = 806, 532, 1098, 330, 820  # face frontal da caneca
lg = L("logo-metalica", 330); lw, lh = lg.size
canvas = Image.new("RGBA", ph.size, (0,0,0,0)); R_ = (x1 - x0) / 2
arr = np.asarray(lg); out = np.zeros((lh, int(2*R_), 4), np.uint8)
for X in range(int(2*R_)):
    u = (X - R_) / R_
    if abs(u) >= .98: continue
    src = int(np.arcsin(u) * R_ + lw/2)  # 1 px de arco = 1 px da logo: sem esticar
    if 0 <= src < lw: out[:, X] = arr[:, src]
lgc = Image.fromarray(out, "RGBA"); canvas.paste(lgc, (int(cx - R_), (y0 + y1)//2 - lh//2 - 40), lgc)
s = np.asarray(ph.convert("L").filter(ImageFilter.GaussianBlur(3)), np.float32)[..., None] / 245
c = np.asarray(canvas, np.float32); a = c[..., 3:4] / 255 * .97
base = np.asarray(ph, np.float32); mix = base * (1 - a) + np.clip(c[..., :3] * np.clip(s, 0, 1.05), 0, 255) * a
save(Image.fromarray(mix.astype("uint8")).crop((260, 0, 1500, 1067)), "caneca")

# 3 · ecobag: apaga a marca antiga e aplica a logo café com a textura do tecido
ph = Image.open(f"{ST}/q9869067.jpg").convert("RGB")
patch = ph.crop((900, 840, 1000, 940)); ph.paste(patch, (1001, 886))
box = (560, 470, 1060, 900); w, h = box[2]-box[0], box[3]-box[1]
fab = np.asarray(ph.crop(box), np.float32); lum = fab.mean(2, keepdims=True); tex = lum / np.percentile(lum, 98)
lg = L("logo-cafe", 330); lay = Image.new("RGBA", (w, h)); lay.paste(lg, ((w-lg.width)//2, (h-lg.height)//2), lg)
la = np.asarray(lay, np.float32); al = la[..., 3:4] / 255 * .9
mix = fab * (1 - al) + la[..., :3] * np.clip(tex * 1.05, 0, 1.1) * al
ph.paste(Image.fromarray(np.clip(mix, 0, 255).astype("uint8")), box[:2])
save(ph.crop((250, 0, 1350, 1067)), "ecobag")

# 4 · cartões sobre pedras: verso creme embaixo, frente café por cima
ph = Image.open(f"{ST}/q8489953.jpg").convert("RGB")
def card(fn, box):
    w, h = box[2]-box[0], box[3]-box[1]; im = Image.open(f"{R}/papelaria/{P}-{fn}.jpg").convert("RGB")
    k = max(w/im.width, h/im.height); im = im.resize((int(im.width*k)+1, int(im.height*k)+1), Image.LANCZOS)
    x = (im.width-w)//2; y = (im.height-h)//2; return im.crop((x, y, x+w, y+h))
b1 = (545, 292, 1010, 570); b2 = (646, 476, 1120, 755)
apply(ph, b1, card("cartao-visita-verso", b1), blur=2, lo=.86)
apply(ph, b2, card("cartao-visita-frente", b2), blur=2, lo=.86)
save(ph.crop((300, 0, 1400, 1067)), "cartoes-pedra")

# 5 · placa redonda na parede bege com sombra de planta
def placa(wall, name, cx, cy, r, side=1):
    ph = Image.open(f"{ST}/{wall}").convert("RGB"); W, Hh = ph.size
    sh = Image.new("L", ph.size, 0); ds = ImageDraw.Draw(sh)
    bx = cx + r + 190
    ds.ellipse((cx-r+45, cy-r+60, cx+r+45, cy+r+60), fill=150); ds.rectangle((cx+r, cy-60, bx+60, cy+110), fill=90); ds.rectangle((bx+10, cy-150, bx+80, cy+200), fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(28)); dark = Image.new("RGB", ph.size, (40, 30, 22)); ph = Image.composite(dark, ph, sh.point(lambda v: v*.55))
    lay = Image.new("RGBA", ph.size); d = ImageDraw.Draw(lay)
    for yy in (cy-55, cy+55):
        for k in range(14): d.line((cx+r-10, yy-7+k, bx, yy-7+k), fill=tuple(int(c*(.65+.5*abs(np.sin(k/14*np.pi)))) for c in BRONZE)+(255,))
    for k in range(40): d.line((bx-20+k, cy-130, bx-20+k, cy+130), fill=tuple(int(c*(.55+.45*np.sin(k/40*np.pi))) for c in BRONZE)+(255,))
    for i in range(18, 0, -1):
        t = i / 18; col = tuple(int(BRONZE[k]*(.7+.5*t) if k < 3 else 255) for k in range(3)) + (255,)
        d.ellipse((cx-r-i, cy-r-i, cx+r+i, cy+r+i), outline=col, width=2)
    d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=CAFE + (255,))
    g = Image.new("RGBA", ph.size); gd = ImageDraw.Draw(g); gd.ellipse((cx-r*.9, cy-r*.95, cx+r*.4, cy+r*.2), fill=(255, 240, 220, 26)); g = g.filter(ImageFilter.GaussianBlur(40))
    lay = Image.alpha_composite(lay, g); lg = L("logo-metalica-clara", int(r*1.25)); lay.paste(lg, (cx-lg.width//2, cy-lg.height//2), lg)
    base = ph.convert("RGBA"); base.alpha_composite(lay)
    s = np.asarray(Image.open(f"{ST}/{wall}").convert("L").filter(ImageFilter.GaussianBlur(4)), np.float32)[..., None]; s = np.clip(s / np.percentile(s, 97), .55, 1)
    al = np.asarray(lay, np.float32)[..., 3:4] / 255
    arr = np.asarray(base.convert("RGB"), np.float32); arr = arr * (1 - al) + arr * s * al
    save(Image.fromarray(np.clip(arr, 0, 255).astype("uint8")), name)
placa("q8516749.jpg", "placa-sombra-planta", 640, 1180, 400, 1)
placa("q6423451.jpg", "placa-luz-janela", 640, 1250, 400, 1)
