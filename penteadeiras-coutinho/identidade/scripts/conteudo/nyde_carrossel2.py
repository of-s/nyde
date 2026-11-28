"""Carrossel NYDE no estilo portfólio: tudo em tela cheia, mosaicos colados, sem moldura nem legenda."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); MAR = f"{R}/marca"; OUT = f"{H}/html_nc2"; os.makedirs(OUT, exist_ok=True)
NK = "/home/user/nydeprojetos/nyde/acervo/a/kit"
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
P = "penteadeiras-coutinho"
M = lambda n: f"file://{MAR}/{P}-{n}.svg"
def I(p, pos="center", size="cover"): return f"background:url(file://{R}/{p}) {pos}/{size} no-repeat"
FM = lambda n: f"mockups-foto/{P}-foto-{n}.jpg"
CSS = f"""@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:J}}.a{{position:absolute}}.c{{display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative}}
.sw{{display:flex;align-items:flex-end;justify-content:center;padding-bottom:14px;font:400 14px J;letter-spacing:.14em}}"""
jobs, VIDS = [], {}
def slide(i, body, bg=CREME):
    name = f"nyde-penteadeiras-coutinho-{i:02d}"
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body style="background:{bg}">{body}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": 1080, "h": 1350})
def full(p, pos="center"): return f'<div class="a" style="inset:0;{I(p, pos)}"></div>'
def pattern(fg, bg, w, h, cell=150, top=-20):
    out = "".join(f'<img class="a" src="{M(fg)}" style="left:{x*cell+(cell//2 if y%2 else 0)}px;top:{y*92+top}px;width:{cell*.62}px">' for y in range(h // 90 + 2) for x in range(-1, w // cell + 2))
    return f'<div class="c" style="width:100%;height:100%;background:{bg}">{out}</div>'
def grid(cols, rows, cells, gap=0):
    return f'<div class="a" style="inset:0;display:grid;grid-template-columns:{cols};grid-template-rows:{rows};gap:{gap}px">' + "".join(cells) + '</div>'
def logo(bg, n, w): return f'<div class="c" style="background:{bg}"><img src="{M(n)}" style="width:{w}px"></div>'
def ph(p, pos="center"): return f'<div style="{I(p, pos)}"></div>'
def tint(p, color, svg, w, pos="center"): return f'<div class="c" style="{I(p, pos)}"><div class="a" style="inset:0;background:{color}"></div><img src="{M(svg)}" style="width:{w}px;position:relative"></div>'

slide(1, full(FM("placa-luz-janela")))
VIDS[2] = f"{R}/movimento/{P}-movimento-selo-4x5.mp4"; slide(2, "")
slide(3, f'<div class="c" style="position:absolute;inset:0;background:{CREME}"><img src="{M("logo-metalica")}" style="width:640px"></div>')
slide(4, grid("1fr 1fr", "1fr 1fr", [ph(FM("ecobag"), "50% 45%"), logo(CAFE, "logo-metalica-clara", 380), f'<div class="c">{pattern("monograma-bege-dourado", CHOC, 540, 675, 140)}</div>', logo(PAPEL, "monograma-metalico", 300)]))
slide(5, f'<div class="a" style="inset:0;{I("brand-boards/"+P+"-brandboard-01.jpg")}"></div>', CAFE)
slide(6, full(FM("caneca"), "45% 50%"))
slide(7, grid("1fr 1fr", "1fr 1fr", [tint("identidade/fotos/foto-nogueira.jpg", "rgba(43,33,24,.6)", "monograma-metalico-claro", 330), ph("identidade/fotos/foto-gaveta.jpg"), logo(CREME, "logo-metalica", 400), ph(FM("placa-sombra-planta"), "45% 60%")]))
slide(8, full(FM("cartoes-pedra")))
slide(9, pattern("monograma-metalico-claro", CAFE, 1080, 1350, 200, 10))
pal = "".join(f'<div class="sw" style="background:{c};color:{t}">{c}</div>' for c, t in [(CREME, CARA), (BEGE, CHOC), (BRONZE, CREME), (CARA, CREME), (CHOC, BEGE)])
slide(10, grid("1fr", "560px 110px 1fr", [tint("identidade/fotos/foto-camarim.jpg", "rgba(43,33,24,.55)", "logo-metalica-clara", 560),
      f'<div style="display:grid;grid-template-columns:repeat(5,1fr)">{pal}</div>',
      f'<div style="display:grid;grid-template-columns:1fr 1fr">{ph(FM("cartoes-pedra"), "50% 40%")}{ph(FM("caneca"), "45% 45%")}</div>']))
slide(11, full(FM("placa-sombra-planta")))
slide(12, f'<div class="a" style="inset:0;{I("brand-boards/"+P+"-brandboard-03.jpg")}"></div>')
slide(13, grid("1fr", "380px 1fr", [logo(CREME, "logo-metalica", 460), f'<div style="display:grid;grid-template-columns:1fr 1fr">{ph(FM("faixa-tijolo"), "50% 45%")}{logo(CAFE, "selo-circular-cafe", 400)}</div>']))
slide(14, f'<div class="a" style="inset:0;{I("brand-boards/"+P+"-brandboard-02.jpg")}"></div>')
slide(15, full(FM("ecobag"), "50% 45%"))
col = {c["d"]: c["f"] for c in json.load(open(f"{H}/colecao.json"))}
ok = [f for f in col.values() if not any(r in f for r in ("-02-", "-03-", "-05-", "-10-"))][:6]
slide(16, grid("1fr 1fr 1fr", "1fr 1fr", [ph(f"colecao-dezembro/{f}") for f in ok], 4), CAFE)
slide(17, grid("1fr 1fr", "1fr 1fr", [ph(f"humor/{P}-humor-{h}.jpg") for h in ["01-pai-eu-quero", "02-carta-papai-noel", "04-ninguem-eu", "06-lista-de-natal"]], 4), CAFE)
slide(18, grid("1fr 1fr", "1fr 1fr", [ph(f"posteres/{P}-poster-{p}.png") for p in ["natal-bolinhas", "ano-novo-fogos", "metas-2027", "brilhe-na-virada"]], 4), CAFE)
slide(19, f'<div class="a" style="inset:0;{I("brand-boards/"+P+"-brandboard-04.jpg")}"></div>')
slide(20, f'''<div class="a" style="left:72px;right:120px;top:470px"><div style="font:300 80px/1.08 J;color:#F7F7F5">quer uma marca <b style="font-weight:500">assim?</b></div>
<p style="font:300 26px/1.6 J;color:#9A9994;margin-top:40px">Logo, posts, mockups, papelaria e agenda de postagens.<br><b style="font-weight:500;color:#D6D5D1">Chama no direct.</b></p></div>
<img class="a" src="file://{NK}/nyde-logo-branco.svg" style="left:72px;bottom:120px;width:200px"><div class="a" style="left:72px;bottom:70px;font:400 15px J;letter-spacing:.34em;color:#9A9994">@NYDE.CREATIVE</div>''', "#1C1C1D")
json.dump(jobs, open(f"{H}/jobs_nc2.json", "w")); json.dump(VIDS, open(f"{H}/nc2_videos.json", "w")); print(len(jobs))
