"""Padrões, versões reforçadas, logo sobre foto e papelaria (HTML → JPG/PDF pelo extras.js)."""
import json, os, re
from brand import *
R = os.path.abspath(f"{H}/../.."); MAR = f"{R}/marca"; PAP = f"{R}/papelaria"; FOT = f"{R}/identidade/fotos"; FONTS = f"{H}/fonts"
os.makedirs(PAP, exist_ok=True); P = "penteadeiras-coutinho"; jobs = []
def png(name, svg, w, h, transparent=True, folder=MAR):
    open(f"{folder}/{name}.svg", "w").write(svg); jobs.append({"kind": "png", "file": f"{folder}/{name}.png", "w": w, "h": h, "transparent": transparent, "html": svg})
# padrões 2048
def padrao(fg, bg, cell=300):
    S = 2048; it = []
    for y in range(-1, int(S / (cell * .62)) + 2):
        for x in range(-1, S // cell + 2):
            cx = x * cell + (cell / 2 if y % 2 else 0); cy = y * cell * .62; it.append(mono_g(fg, cell * .62, cx, cy))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}"><rect width="{S}" height="{S}" fill="{bg}"/>{"".join(it)}</svg>'
for n, fg, bg in [("bronze-no-cafe", BRONZE, CAFE), ("caramelo-no-creme", CARA, CREME), ("bege-no-chocolate", BEGE, CHOC)]:
    png(f"{P}-padrao-{n}", padrao(fg, bg), 2048, 2048, False)
# reforçados (traço mais grosso para tamanhos pequenos)
def reforca(svg, w): return re.sub(r'<path fill="(#[0-9A-Fa-f]{6})"', lambda m: f'<path fill="{m.group(1)}" stroke="{m.group(1)}" stroke-width="{w}" stroke-linejoin="round"', svg)
for n, c in [("cafe", CAFE), ("creme", CREME)]:
    png(f"{P}-monograma-reforcado-{n}", reforca(mono_svg(c), 60), 1024, 512)
    png(f"{P}-logo-reforcado-{n}", reforca(logo_svg(c), 14), 2000, round(2000 * (LH + LW * .08) / (LW * 1.08)))
json.dump(jobs, open(f"{H}/jobs_extras.json", "w"))
# logo sobre foto e papelaria: HTML
CSS = f"""@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant.ttf)}}@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant-Italic.ttf);font-style:italic}}@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{overflow:hidden;font-family:J;font-weight:300;-webkit-font-smoothing:antialiased}}.f{{position:relative;width:100%;height:100%}}"""
pages = []
def html(name, body, w, h, unit="px"): open(f"{H}/html_{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{width:{w}{unit};height:{h}{unit}}}</style><body>{body}</body>'); return f"{H}/html_{name}.html"
L = lambda n: f"file://{MAR}/{P}-{n}.svg"
foto = f"file://{FOT}/foto-nogueira.jpg"
pages.append({"kind": "img", "html": html("foto-escura", f'<div class="f" style="background:url({foto}) center/cover"><div style="position:absolute;inset:45% 0 0;background:linear-gradient(transparent,rgba(30,20,14,.88))"></div><img src="{L("logo-metalica-clara")}" style="position:absolute;left:50%;transform:translateX(-50%);bottom:90px;width:560px"></div>', 1080, 1350), "w": 1080, "h": 1350, "out": f"{MAR}/{P}-logo-sobre-foto-escura.jpg"})
pages.append({"kind": "img", "html": html("foto-clara", f'<div class="f" style="background:url({foto}) center/cover"><div style="position:absolute;inset:0;background:rgba(251,246,238,.55)"></div><img src="{L("logo-metalica")}" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:620px"></div>', 1080, 1350), "w": 1080, "h": 1350, "out": f"{MAR}/{P}-logo-sobre-foto-clara.jpg"})
# papelaria: (nome, largura mm, altura mm, frente, verso). Sangria de 3 mm.
B = 3
def face(bg, inner): return f'<div class="f" style="background:{bg}"><div style="position:absolute;inset:{B+4}mm;display:flex;align-items:center;justify-content:center">{inner}</div></div>'
IG = "@penteadeirascoutinho"
PAPEL = [
 ("cartao-visita", 90, 50,
  face(CAFE, f'<img src="{L("logo-metalica-clara")}" style="width:46mm">'),
  face(CREME, f'<div style="display:flex;align-items:center;gap:6mm;width:100%"><img src="{L("monograma-metalico")}" style="width:20mm"><div style="border-left:.25mm solid {BRONZE};padding-left:5mm;color:{CAFE}"><div style="font:400 4.6mm C">Penteadeiras Coutinho</div><div style="font:300 2.3mm J;letter-spacing:.2em;text-transform:uppercase;color:{CARA};margin-top:1.6mm;white-space:nowrap">elegância diante do espelho</div><div style="font:300 2.6mm J;margin-top:3mm;color:{CHOC}">{IG}</div><div style="font:300 2.6mm J;color:{CHOC}">Atendimento pelo direct</div></div></div>')),
 ("tag-produto", 55, 90,
  f'<div class="f" style="background:{CHOC}"><div style="position:absolute;left:50%;top:{B+6}mm;transform:translateX(-50%);width:5mm;height:5mm;border-radius:50%;border:.3mm solid {BEGE}"></div><img src="{L("selo-circular-chocolate")}" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-44%);width:44mm"></div>',
  face(CREME, f'<div style="text-align:center;color:{CAFE}"><img src="{L("monograma-metalico")}" style="width:16mm"><div style="font:400 5.4mm/1.1 C;margin-top:5mm">Feita para os seus <i>melhores</i> momentos</div><div style="width:8mm;height:.25mm;background:{BRONZE};margin:4mm auto"></div><div style="font:300 2.5mm/1.6 J;color:{CHOC}">Limpe com pano seco ou levemente úmido.<br>Evite sol direto o dia todo.<br>Perfumes sempre sobre uma bandeja.</div><div style="font:400 2.1mm J;letter-spacing:.25em;color:{CARA};margin-top:5mm">{IG.upper()}</div></div>')),
 ("cartao-agradecimento", 100, 150,
  face(CREME, f'<div style="text-align:center"><img src="{L("logo-metalica")}" style="width:62mm"><div style="font:italic 400 9mm C;color:{CHOC};margin-top:12mm">Obrigada</div></div>'),
  face(PAPEL if False else "#FBF6EE", f'<div style="text-align:center;color:{CAFE};padding:0 4mm"><div style="font:400 2.4mm J;letter-spacing:.3em;text-transform:uppercase;color:{CARA}">com carinho</div><div style="font:400 7.4mm/1.12 C;margin-top:5mm">Obrigada por escolher a <i>Penteadeiras Coutinho</i></div><div style="width:10mm;height:.25mm;background:{BRONZE};margin:7mm auto"></div><div style="font:300 3.1mm/1.7 J;color:{CHOC}">Que a sua nova penteadeira seja o seu canto preferido da casa. Para ela durar muitos anos, limpe com pano seco, evite sol direto e use uma bandeja para os perfumes.</div><img src="{L("monograma-metalico")}" style="width:16mm;margin:9mm auto 0;display:block"><div style="font:400 2.3mm J;letter-spacing:.25em;color:{CARA};margin-top:4mm">{IG.upper()}</div></div>')),
]
for n, w, h, fr, vs in PAPEL:
    W2, H2 = w + 2 * B, h + 2 * B
    for side, body in (("frente", fr), ("verso", vs)):
        pages.append({"kind": "img", "html": html(f"{n}-{side}", body, W2, H2, "mm"), "mm": [W2, H2], "bleed": B, "out": f"{PAP}/{P}-{n}-{side}.jpg"})
    pages.append({"kind": "pdf", "htmls": [f"{H}/html_{n}-frente.html", f"{H}/html_{n}-verso.html"], "mm": [W2, H2], "out": f"{PAP}/{P}-{n}-grafica.pdf"})
json.dump(pages, open(f"{H}/jobs_pages.json", "w")); print(len(jobs), len(pages))
