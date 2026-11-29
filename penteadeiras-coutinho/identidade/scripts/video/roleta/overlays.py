"""Textos e tela final do reel Roleta (PNG com transparência), na paleta da Penteadeiras Coutinho."""
import os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{D}/../../../.."); FON = os.path.abspath(f"{D}/../../fonts")
W, H = 1080, 1920; P = "penteadeiras-coutinho"
CAFE, CREME, BEGE, BRONZE = (43, 33, 24), (243, 232, 211), (216, 185, 138), (181, 139, 86)
J = lambda s: ImageFont.truetype(f"{FON}/Jost.ttf", s); CI = lambda s: ImageFont.truetype(f"{FON}/Cormorant-Italic.ttf", s)
def ctext(d, y, t, f, c): w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=c)
def spaced(t): return " ".join(t)
# q: pergunta no topo
q = Image.new("RGBA", (W, 420)); d = ImageDraw.Draw(q)
ctext(d, 40, spaced("PENTEADEIRAS COUTINHO"), J(22), CREME + (255,)); ctext(d, 110, "Qual penteadeira", J(76), (255, 255, 255, 255)); ctext(d, 200, "combina com você?", CI(92), BEGE + (255,))
q.save(f"{D}/q.png")
# a: depois que todas ganham cor
a = Image.new("RGBA", (W, 420)); d = ImageDraw.Draw(a)
ctext(d, 90, "Ou leva", J(80), (255, 255, 255, 255)); ctext(d, 185, "todas?", CI(110), BEGE + (255,)); a.save(f"{D}/a.png")
# n: nome da escolhida, embaixo
n = Image.new("RGBA", (W, 300)); d = ImageDraw.Draw(n)
ctext(d, 30, spaced("ESCOLHIDA"), J(24), BEGE + (255,)); ctext(d, 80, "Mi LED", CI(120), (255, 255, 255, 255)); n.save(f"{D}/n.png")
# tela final: logo, ícone do Instagram (pisca) e @
def final(on):
    im = Image.new("RGB", (W, H), CAFE); lg = Image.open(f"{R}/marca/{P}-logo-metalica-clara.png").convert("RGBA")
    lg = lg.resize((560, int(lg.height * 560 / lg.width)), Image.LANCZOS); im.paste(lg, ((W - lg.width) // 2, 700 - lg.height // 2), lg)
    d = ImageDraw.Draw(im); cx, cy, s = W // 2, 1080, 92; col = BEGE if on else BRONZE
    d.rounded_rectangle((cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2), radius=26, outline=col, width=6)
    d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), outline=col, width=6); d.ellipse((cx + 22, cy - 34, cx + 32, cy - 24), fill=col)
    ctext(d, 1160, "@penteadeirascoutinho", J(34), CREME); ctext(d, 1220, "link na bio", J(26), BRONZE)
    return im.convert("RGB")
import numpy as np, cv2
for k, on in ((0, False), (1, True)): cv2.imwrite(f"{D}/E{k}.png", cv2.cvtColor(np.asarray(final(on)), cv2.COLOR_RGB2BGR))
for nm in ("q", "a", "n"):
    im = Image.open(f"{D}/{nm}.png"); arr = np.asarray(im); cv2.imwrite(f"{D}/{nm}.png", cv2.cvtColor(arr, cv2.COLOR_RGBA2BGRA))
print("ok")
