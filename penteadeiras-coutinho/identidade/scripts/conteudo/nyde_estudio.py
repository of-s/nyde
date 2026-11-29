"""Carrossel NYDE no estilo estúdio: duas cores da marca se alternando, um mockup por slide, capa em mosaico."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); MAR = f"{R}/marca"; OUT = f"{H}/html_est"; os.makedirs(OUT, exist_ok=True)
NK = "/home/user/nydeprojetos/nyde/acervo/a/kit"
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
P = "penteadeiras-coutinho"; M = lambda n: f"file://{MAR}/{P}-{n}.svg"; U = lambda p: f"file://{R}/{p}"
ES = lambda n: U(f"mockups-estudio/{P}-estudio-{n}.jpg")
CSS = f"""@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:J}}
.f{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}.a{{position:absolute}}
.grain{{position:absolute;inset:0;opacity:.07;mix-blend-mode:overlay;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>")}}"""
jobs = []
def slide(name, body, bg):
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body style="background:{bg}">{body}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": 1080, "h": 1350})
# 1 logo no creme
slide("e1-logo", f'<div class="f"><img src="{M("logo-metalica")}" style="width:600px"></div><div class="grain"></div>', CREME)
# 2 leque de cartões no café
cards = "".join(f'<div class="a" style="left:0;top:0;width:620px;height:380px;background:{PAPEL};border-radius:4px;transform-origin:4% 96%;transform:rotate({-58+i*6.4}deg);box-shadow:0 1px 0 rgba(0,0,0,.06),-6px 10px 18px rgba(0,0,0,.28);border-bottom:3px solid {BRONZE}"></div>' for i in range(9))
top = f'<div class="a" style="left:0;top:0;width:620px;height:380px;background:{PAPEL};border-radius:4px;transform-origin:4% 96%;transform:rotate(0deg);box-shadow:-10px 18px 34px rgba(0,0,0,.4);border-bottom:3px solid {BRONZE};display:flex;align-items:center;justify-content:center"><img src="{M("logo-metalica")}" style="width:300px"></div>'
slide("e2-cartoes-leque", f'<div class="a" style="left:330px;top:650px;transform:perspective(1600px) rotateX(38deg) rotateZ(-16deg) scale(.86)">{cards}{top}</div><div class="grain"></div>', CAFE)
# 3 ecobag no café (foto)
slide("e3-ecobag", f'<div class="f" style="background:url({U(f"mockups-foto/{P}-foto-ecobag.jpg")}) center/cover"></div>', CAFE)
# 4 navegador no creme
dots = "".join(f'<span style="width:26px;height:26px;border-radius:50%;background:{c};display:inline-block;margin-right:14px"></span>' for c in ("#E8695C", "#F2B544", "#5FBF5A"))
slide("e4-navegador", f'''<div class="a" style="left:-20px;right:-20px;top:470px;box-shadow:0 30px 60px -30px rgba(43,33,24,.35)">
<div style="background:{CAFE};height:120px;display:flex;align-items:flex-end;padding:0 0 0 60px;border-radius:0">
<div style="align-self:center;margin-top:12px">{dots}</div>
<div style="margin-left:40px;background:#fff;border-radius:26px 26px 0 0;width:560px;height:88px;display:flex;align-items:center;padding:0 30px;gap:20px">
<img src="{M("icone-quadrado-cafe")}" style="width:46px;border-radius:10px"><span style="font:400 27px J;color:#2B2118;flex:1">Penteadeiras Coutinho</span><span style="font:300 34px J;color:#9a9a9a">×</span></div>
<span style="color:{BEGE};font:300 46px J;margin:0 0 18px 30px">+</span></div>
<div style="background:#fff;height:120px;display:flex;align-items:center;padding:0 60px;gap:40px;color:#b8b8b8;font:300 38px J">
<span>←</span><span>→</span><span>↻</span><div style="flex:1;background:#f0eeea;border-radius:40px;height:72px;display:flex;align-items:center;padding:0 34px;font:400 27px J;color:#8a8580;gap:14px">🔒 penteadeirascoutinho.com.br</div></div></div><div class="grain"></div>''', CREME)
# 5 copo térmico com padrão, no creme
pat = "".join(f'<img class="a" src="{M("monograma-bege-dourado")}" style="width:46px;left:{x*62+(31 if y%2 else 0)-20}px;top:{y*40}px">' for y in range(22) for x in range(8))
slide("e5-copo", f'''<div class="a" style="left:330px;top:150px;width:420px;height:1000px;transform:rotate(-32deg);filter:drop-shadow(-50px 40px 40px rgba(43,33,24,.28))">
<div class="a" style="left:0;right:0;top:0;height:70px;border-radius:50%/40%;background:linear-gradient(90deg,#c9c3bb,#f4f1ec 45%,#bdb6ad)"></div>
<div class="a" style="left:0;right:0;top:30px;height:90px;background:linear-gradient(90deg,#a89c8e,#efe7dc 40%,#fff 48%,#b6a998 80%,#8f8273)"></div>
<div class="a" style="left:6px;right:6px;top:118px;height:760px;background:{CHOC};overflow:hidden;clip-path:polygon(0 0,100% 0,96% 100%,4% 100%)">{pat}
<div class="a" style="inset:0;background:linear-gradient(90deg,rgba(0,0,0,.45),rgba(255,255,255,.0) 30%,rgba(255,255,255,.18) 42%,rgba(0,0,0,0) 60%,rgba(0,0,0,.5))"></div></div>
<div class="a" style="left:22px;right:22px;top:874px;height:90px;border-radius:0 0 50% 50%/0 0 30% 30%;background:linear-gradient(90deg,#a89c8e,#efe7dc 40%,#fff 48%,#b6a998 80%,#8f8273)"></div></div><div class="grain"></div>''', CREME)
# 6 caixa no café, sobre prato redondo
slide("e6-caixa", f'''<div class="a" style="left:110px;top:240px;width:860px;height:860px;border-radius:50%;background:{CHOC};opacity:.55;box-shadow:inset 0 0 80px rgba(0,0,0,.35)"></div>
<div class="a" style="left:230px;top:450px;width:620px;height:430px;background:linear-gradient(160deg,#3a2c20,#2B2118);box-shadow:70px 90px 60px -10px rgba(0,0,0,.45),0 0 0 2px rgba(0,0,0,.25);display:flex;align-items:center;justify-content:center">
<div class="a" style="inset:0;border:2px solid rgba(255,255,255,.05)"></div><img src="{M("logo-metalica-clara")}" style="width:330px"></div>
<div class="a" style="left:230px;top:880px;width:620px;height:26px;background:#1d160f"></div><div class="grain"></div>''', CAFE)
# 7 dois cartões arredondados no café
slide("e7-cartoes", f'''<div class="a" style="inset:0;transform:scale(.84) translate(40px,10px)"><div class="a" style="left:430px;top:330px;width:640px;height:390px;border-radius:34px;background:{PAPEL};transform:rotate(-28deg);box-shadow:-20px 30px 50px rgba(0,0,0,.4);padding:60px 70px 60px 250px;display:flex;flex-direction:column;justify-content:flex-end">
<div style="font:400 24px/1.6 J;color:{CAFE};transform:translateY(-10px)">@penteadeirascoutinho<br>Atendimento pelo direct<br><span style="color:{CARA}">Elegância diante do espelho</span></div></div>
<div class="a" style="left:-40px;top:580px;width:680px;height:420px;border-radius:34px;background:{CHOC};transform:rotate(-28deg);box-shadow:-24px 40px 60px rgba(0,0,0,.5);display:flex;align-items:center;justify-content:center">
<img src="{M("logo-metalica-clara")}" style="width:360px"></div></div><div class="grain"></div>''', CAFE)
# 8 celular no creme (foto)
slide("e8-celular", f'<div class="f" style="background:url({ES("celular")}) center/cover"></div>', CREME)
json.dump(jobs, open(f"{H}/jobs_est.json", "w")); print(len(jobs))

# capa: mosaico 2x4 em xadrez, igual a um portfólio de identidade
S = lambda n: f"file://{R}/mockups-estudio/slides/{n}.jpg"
order = [("e1-logo", "50% 50%", 105), ("e2-cartoes-leque", "45% 54%", 78), ("e3-ecobag", "50% 47%", 58), ("e4-navegador", "50% 47%", 100),
         ("e5-copo", "50% 50%", 58), ("e6-caixa", "50% 50%", 72), ("e7-cartoes", "48% 47%", 82), ("e8-celular", "50% 50%", 60)]
cells = "".join(f'<div style="background:url({S(n)}) {pos}/{z*1.0}% auto no-repeat,{CREME if i in (0,3,4,7) else CAFE}"></div>' for i, (n, pos, z) in enumerate(order))
from PIL import Image as _I
def corner(n):
    im = _I.open(f"{R}/mockups-estudio/slides/{n}.jpg").convert("RGB"); w, h = im.size
    px = [im.getpixel(p) for p in [(4, 4), (w-5, 4), (4, h//2), (w-5, h//2)]]; c = [sum(v[k] for v in px)//4 for k in range(3)]
    return "#%02x%02x%02x" % tuple(c)
FOTO = ("e3-ecobag", "e8-celular")
cells = "".join((f'<div style="background:url({S(n)}) center {pos.split()[1]}/cover"></div>' if n in FOTO else f'<div style="overflow:hidden;position:relative;background:{corner(n)}"><img src="{S(n)}" style="position:absolute;{"-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent);" if n in ("e3-ecobag","e8-celular") else ""}width:{z}%;left:{100-float(pos.split()[0][:-1]):.0f}%;top:50%;transform:translate(-50%,-{float(pos.split()[1][:-1]):.0f}%)"></div>') for i, (n, pos, z) in enumerate(order))
open(f"{OUT}/capa.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body><div class="f" style="display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);align-items:stretch;justify-content:stretch">{cells}</div></body>')
json.dump([{"html": f"{OUT}/capa.html", "out": "capa.jpg", "w": 1080, "h": 1350}], open(f"{H}/jobs_est_capa.json", "w"))
