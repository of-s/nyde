"""Brand boards no estilo de portfólio de designers (1080x1350): mosaico de logo, paleta, padrão e mockups, sem texto explicativo."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); MAR = f"{R}/marca"; OUT = f"{H}/html_bb"; os.makedirs(OUT, exist_ok=True)
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
P = "penteadeiras-coutinho"
M = lambda n: f"file://{MAR}/{P}-{n}.svg"
I = lambda p, pos="center", size="cover": f"url(file://{R}/{p}) {pos}/{size} no-repeat"
FOT = "identidade/fotos"; MK = lambda n: f"mockups/{P}-mockup-{n}.jpg"
CSS = f"""@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:J}}.a{{position:absolute}}.c{{display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative}}
.sw{{display:flex;align-items:flex-end;justify-content:center;padding-bottom:16px;font:400 15px J;letter-spacing:.14em}}"""
jobs = []
def page(n, bg, body):
    name = f"{P}-brandboard-{n}"
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body style="background:{bg}">{body}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": 1080, "h": 1350})
def pattern(fg, bg, w, h, cell=150):
    out = ""
    for y in range(0, h // 90 + 2):
        for x in range(-1, w // cell + 2):
            out += f'<img class="a" src="{M(fg)}" style="left:{x*cell+(cell//2 if y%2 else 0)}px;top:{y*92-20}px;width:{cell*.62}px">'
    return f'<div class="c" style="width:100%;height:100%;background:{bg}">{out}</div>'

G = 14  # respiro entre os blocos
# 01 · estilo "Soul Lash": logo grande, paleta, padrão, três mockups
page("01", CAFE, f'''<div class="a" style="inset:{G}px;display:grid;grid-template-columns:1fr 1fr 1fr 1fr;grid-template-rows:420px 120px 250px 1fr;gap:{G}px">
<div class="c" style="grid-column:1/5;background:{CREME};border-radius:22px"><img src="{M("logo-metalica")}" style="width:520px"></div>
{"".join(f'<div class="sw" style="background:{c};color:{t};border-radius:16px">{c}</div>' for c,t in [(CREME,CARA),(BEGE,CHOC),(BRONZE,CREME),(CHOC,BEGE)])}
<div class="c" style="grid-column:1/5;border-radius:22px">{pattern("monograma-bronze", PAPEL, 1060, 250)}</div>
<div style="grid-column:1/3;border-radius:22px;background:{I("mockups-foto/"+P+"-foto-placa-luz-janela.jpg","50% 55%")}"></div>
<div style="grid-column:3/5;height:100%;display:grid;grid-template-rows:1fr 1fr;gap:{G}px"><div style="border-radius:22px;background:{I("mockups-foto/"+P+"-foto-caneca.jpg","50% 45%")}"></div><div style="border-radius:22px;background:{I("mockups-foto/"+P+"-foto-cartoes-pedra.jpg","50% 40%")}"></div></div></div>''')
# 02 · estilo "Ingrid": 2x2 com foto + símbolo, foto, logo completa, placa
page("02", CREME, f'''<div class="a" style="inset:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr">
<div class="c" style="background:{I(FOT+"/foto-nogueira.jpg")}"><div class="a" style="inset:0;background:rgba(43,33,24,.62)"></div><img src="{M("monograma-metalico-claro")}" style="width:330px;position:relative"></div>
<div style="background:{I(FOT+"/foto-gaveta.jpg")}"></div>
<div class="c" style="background:{CREME}"><img src="{M("logo-metalica")}" style="width:400px"></div>
<div style="background:{I("mockups-foto/"+P+"-foto-placa-sombra-planta.jpg","45% 60%")}"></div></div>''')
# 03 · estilo "Noatra": logo, sacola + negativa, padrão + símbolo, cartões
page("03", CREME, f'''<div class="a" style="inset:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:300px 1fr 1fr">
<div class="c" style="grid-column:1/3;background:{CREME}"><img src="{M("logo-metalica")}" style="width:400px"></div>
<div style="background:{I("mockups-foto/"+P+"-foto-ecobag.jpg","50% 45%")}"></div>
<div class="c" style="background:{CAFE}"><img src="{M("logo-metalica-clara")}" style="width:380px"></div>
<div class="c">{pattern("monograma-bege-dourado", CHOC, 540, 525, 140)}</div>
<div class="c" style="background:{PAPEL}"><img src="{M("selo-circular-creme")}" style="width:360px"></div></div>''')
# 04 · estilo "Janaina": símbolo grande, foto real, logo sobre foto, ambiente
page("04", CREME, f'''<div class="a" style="inset:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr">
<div class="c" style="background:{PAPEL}"><img src="{M("monograma-metalico")}" style="width:380px"></div>
<div style="background:{I("mockups-foto/"+P+"-foto-cartoes-pedra.jpg")}"></div>
<div class="c" style="background:{I(FOT+"/foto-camarim.jpg")}"><div class="a" style="inset:0;background:rgba(89,64,43,.66)"></div><img src="{M("logo-metalica-clara")}" style="width:400px;position:relative"></div>
<div style="background:{I("mockups-foto/"+P+"-foto-caneca.jpg","45% 50%")}"></div></div>''')
json.dump(jobs, open(f"{H}/jobs_bb.json", "w")); print(len(jobs))
