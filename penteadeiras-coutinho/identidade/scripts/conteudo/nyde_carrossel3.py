"""Carrossel NYDE clean: uma imagem por slide, muito respiro, sem texto (só o último)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); MAR = f"{R}/marca"; OUT = f"{H}/html_nc3"; os.makedirs(OUT, exist_ok=True)
NK = "/home/user/nydeprojetos/nyde/acervo/a/kit"
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
P = "penteadeiras-coutinho"; M = lambda n: f"file://{MAR}/{P}-{n}.svg"
U = lambda p: f"file://{R}/{p}"; FM = lambda n: f"mockups-foto/{P}-foto-{n}.jpg"
CSS = f"""@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:J}}.f{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.sh{{box-shadow:0 30px 60px -20px rgba(43,33,24,.35),0 8px 18px -8px rgba(43,33,24,.25)}}"""
jobs, VIDS = [], {}
def slide(i, body, bg=CREME):
    n = f"nyde-penteadeiras-coutinho-{i:02d}"
    open(f"{OUT}/{n}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body style="background:{bg}">{body}</body>')
    jobs.append({"html": f"{OUT}/{n}.html", "out": f"{n}.jpg", "w": 1080, "h": 1350})
def photo(p, pos="center"): return f'<div class="f" style="background:url({U(p)}) {pos}/cover no-repeat"></div>'
def logo(n, w, bg): return f'<div class="f" style="background:{bg}"><img src="{M(n)}" style="width:{w}px"></div>'
def cell(n, w, bg): return f'<div style="background:{bg};display:flex;align-items:center;justify-content:center"><img src="{M(n)}" style="width:{w}px"></div>'
def vgrid(cells):
    return '<div class="f" style="display:grid;align-items:stretch;justify-content:stretch;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr)">' + "".join(cell(*c) for c in cells) + '</div>'
def pair(a, b, bg=CREME):  # dois posts lado a lado, com bastante margem
    return f'<div class="f" style="gap:36px;background:{bg}"><img class="sh" src="{U(a)}" style="width:440px"><img class="sh" src="{U(b)}" style="width:440px"></div>'
slide(1, photo(FM("fachada-real")))
VIDS[2] = f"{R}/movimento/{P}-movimento-selo-4x5.mp4"; slide(2, "")
slide(3, logo("logo-metalica", 600, CREME))
slide(4, photo(FM("cartao-mao-creme")))
slide(5, photo(FM("madeira-dourado")))
slide(6, vgrid([("logo-metalica", 330, CREME), ("logo-creme", 330, CAFE), ("logo-cafe", 330, BEGE),
                 ("logo-metalica-clara", 330, CHOC), ("logo-bronze", 330, PAPEL), ("logo-creme", 330, BRONZE)]))
slide(7, photo(FM("sacola-porta")))
slide(8, photo(FM("caneca"), "45% 50%"))
pal = "".join(f'<div style="flex:1;background:{c};display:flex;align-items:flex-end;justify-content:center;padding-bottom:56px;font:400 17px J;letter-spacing:.16em;color:{t}">{c}</div>' for c, t in [(CREME, CARA), (BEGE, CHOC), (BRONZE, CREME), (CHOC, BEGE), (CAFE, BRONZE)])
slide(9, f'<div class="f" style="align-items:stretch">{pal}</div>')
slide(10, photo(FM("cartao-mao")))
slide(11, photo(FM("bloco")))
slide(12, photo(FM("placa-sombra-planta")))
slide(13, photo(FM("pote")))
slide(14, vgrid([("selo-circular-cafe", 330, PAPEL), ("monograma-metalico-claro", 240, CAFE), ("logo-redonda-creme", 300, CHOC),
                  ("selo-circular-creme", 330, CARA), ("monograma-cafe", 220, BEGE), ("logo-redonda-bronze", 300, CREME)]))
slide(15, photo(FM("ecobag"), "50% 45%"))
slide(16, photo(FM("cartoes-pedra")))
slide(17, photo(FM("papel-natal")))
slide(18, pair(f"colecao-dezembro/{P}-dezembro-01-dezembro-chegou.jpg", f"colecao-dezembro/{P}-dezembro-09-feliz-natal.jpg"))
slide(19, pair(f"posteres/{P}-poster-natal-bolinhas.png", f"posteres/{P}-poster-ano-novo-fogos.png", BEGE))
slide(20, f'''<div style="position:absolute;left:72px;right:120px;top:470px"><div style="font:300 80px/1.08 J;color:#F7F7F5">quer uma marca <b style="font-weight:500">assim?</b></div>
<p style="font:300 26px/1.6 J;color:#9A9994;margin-top:40px">Logo, posts, mockups, papelaria e agenda de postagens.<br><b style="font-weight:500;color:#D6D5D1">Chama no direct.</b></p></div>
<img src="file://{NK}/nyde-logo-branco.svg" style="position:absolute;left:72px;bottom:120px;width:200px"><div style="position:absolute;left:72px;bottom:70px;font:400 15px J;letter-spacing:.34em;color:#9A9994">@NYDE.CREATIVE</div>''', "#1C1C1D")
json.dump(jobs, open(f"{H}/jobs_nc3.json", "w")); json.dump(VIDS, open(f"{H}/nc3_videos.json", "w")); print(len(jobs))
