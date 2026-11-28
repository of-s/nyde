"""Gera HTML de cada arte (feed 1080x1350, stories 1080x1920) e um jobs.json para o render.js."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from textos import *
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); FOT = os.path.abspath(f"{H}/../../fotos"); MAR = f"{R}/marca"
OUT = f"{H}/html"; os.makedirs(OUT, exist_ok=True)
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
BG = {"cafe": (CAFE, CREME, BEGE, True), "choc": (CHOC, CREME, BEGE, True), "creme": (CREME, CAFE, CARA, False), "bege": (BEGE, CAFE, CHOC, False), "papel": (PAPEL, CAFE, CARA, False)}
P = "penteadeiras-coutinho"
def mono(dark): return f"file://{MAR}/{P}-monograma-{'metalico-claro' if dark else 'metalico'}.svg"
def logo(dark): return f"file://{MAR}/{P}-logo-{'metalica-clara' if dark else 'metalica'}.svg"
CSS = f"""@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant.ttf);font-weight:300 700}}
@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant-Italic.ttf);font-style:italic;font-weight:300 700}}
@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{overflow:hidden;font-family:J;font-weight:300;-webkit-font-smoothing:antialiased;position:relative}}
.eyb{{font:400 22px J;letter-spacing:.42em;text-transform:uppercase}}
.t{{font-family:C;font-weight:400;line-height:1.02;letter-spacing:-.01em}}.t i{{font-style:italic}}
.x{{font:300 30px/1.5 J}}.h{{font:400 18px J;letter-spacing:.32em;text-transform:uppercase}}
.grain:after{{content:"";position:absolute;inset:0;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .5 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>");opacity:.07;mix-blend-mode:multiply;pointer-events:none}}
"""
jobs = []
def page(name, w, h, body, bg):
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{h}px;background:{bg}}}</style><body class="grain">{body}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": w, "h": h})

def foto(name, it, story=False):
    W, Hh = 1080, 1920 if story else 1350
    ph = 1180 if story else 790
    img = f"file://{FOT}/foto-{it['foto']}.jpg"
    if story:
        body = (f'<div style="position:absolute;inset:0 0 auto 0;height:{ph}px;background:url({img}) center 40%/cover"></div>'
                f'<div style="position:absolute;left:0;right:0;top:{ph-360}px;height:360px;background:linear-gradient(transparent,{PAPEL})"></div>'
                f'<img src="{mono(False)}" style="position:absolute;left:80px;top:90px;width:150px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.25))">'
                f'<div class="t" style="position:absolute;left:80px;right:80px;top:{ph-110}px;font-size:104px;color:{CAFE}">{it["tit"]}</div>'
                f'<div class="h" style="position:absolute;left:0;right:0;bottom:90px;text-align:center;color:{CARA}">{IG}</div>')
    else:
        body = (f'<div style="position:absolute;inset:0 0 auto 0;height:{ph}px;background:url({img}) center 45%/cover"></div>'
                f'<div style="position:absolute;left:80px;right:80px;top:{ph+64}px"><p class="eyb" style="color:{CARA}">{it["eyb"]}</p>'
                f'<div class="t" style="font-size:84px;color:{CAFE};margin-top:18px">{it["tit"]}</div>'
                f'<p class="x" style="color:{CHOC};margin-top:20px;max-width:780px">{it["txt"]}</p></div>'
                f'<img src="{mono(False)}" style="position:absolute;right:80px;bottom:64px;width:110px">'
                f'<div class="h" style="position:absolute;left:80px;bottom:72px;color:{CARA}">{IG}</div>')
    page(name, W, Hh, body, PAPEL)

def tipo(name, it, story=False):
    bg, fg, ac, dark = BG[it.get("bg", "creme")]
    W, Hh = 1080, 1920 if story else 1350
    top = 300 if story else 0
    eyb = f'<p class="eyb" style="color:{ac}">{it.get("eyb","")}</p>' if it.get("eyb") else ""
    txt = f'<p class="x" style="color:{fg};opacity:.85;max-width:760px;margin:34px auto 0">{it["txt"]}</p>' if it.get("txt") else ""
    if story:
        body = (f'<img src="{mono(dark)}" style="position:absolute;left:50%;transform:translateX(-50%);top:170px;width:200px">'
                f'<div style="position:absolute;left:90px;right:90px;top:430px;text-align:center"><div class="t" style="font-size:118px;color:{fg}">{it["tit"]}</div>'
                f'<div style="width:90px;height:2px;background:{ac};margin:46px auto 0"></div></div>'
                f'<div class="h" style="position:absolute;left:0;right:0;bottom:110px;text-align:center;color:{ac}">{IG}</div>')
    else:
        body = (f'<img src="{mono(dark)}" style="position:absolute;left:50%;transform:translateX(-50%);top:120px;width:170px">'
                f'<div style="position:absolute;left:90px;right:90px;top:50%;transform:translateY(-42%);text-align:center">{eyb}'
                f'<div class="t" style="font-size:{112 if len(it["tit"])<40 else 96}px;color:{fg};margin-top:26px">{it["tit"]}</div>'
                f'<div style="width:90px;height:2px;background:{ac};margin:40px auto 0"></div>{txt}</div>'
                f'<div class="h" style="position:absolute;left:0;right:0;bottom:80px;text-align:center;color:{ac}">{IG}</div>')
    page(name, W, Hh, body, bg)

def lista(name, it):
    bg, fg, ac, dark = BG[it.get("bg", "papel")]
    rows = "".join(f'<div style="display:flex;gap:34px;align-items:baseline;padding:26px 0;border-top:1.5px solid {ac}55"><span class="t" style="font-style:italic;font-size:54px;color:{ac};width:60px">{i+1}</span><span style="font:300 34px/1.35 J;color:{fg}">{x}</span></div>' for i, x in enumerate(it["itens"]))
    body = (f'<div style="position:absolute;left:90px;right:90px;top:120px"><p class="eyb" style="color:{ac}">{it["eyb"]}</p>'
            f'<div class="t" style="font-size:104px;color:{fg};margin:22px 0 56px">{it["tit"]}</div>{rows}</div>'
            f'<img src="{mono(dark)}" style="position:absolute;right:90px;bottom:70px;width:110px">'
            f'<div class="h" style="position:absolute;left:90px;bottom:80px;color:{ac}">{IG}</div>')
    page(name, 1080, 1350, body, bg)

S = f'fill="none" stroke="{CARA}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'
DRAW = {
 "camarim": f'<rect x="190" y="40" width="220" height="230" rx="6" {S}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="10" {S}/>' for x, y in [(190,70),(190,125),(190,180),(190,235),(410,70),(410,125),(410,180),(410,235),(245,40),(300,40),(355,40)]) + f'<path d="M110 300h380M120 300v80h360v-80M300 300v80M200 340h20M380 340h20M130 380v120M470 380v120" {S}/><ellipse cx="300" cy="440" rx="62" ry="18" {S}/><path d="M250 440v62M350 440v62" {S}/>',
 "suspensa": f'<path d="M220 70c60-40 170-20 180 60s-40 150-120 150-120-80-100-140c6-30 20-55 40-70z" {S}/><path d="M140 320h320v46H140zM140 343h320M60 500h480" {S}/><ellipse cx="300" cy="430" rx="58" ry="16" {S}/><path d="M246 430c0 40 10 66 54 66s54-26 54-66" {S}/>',
 "compacta": f'<path d="M210 70h90v170h-90zM300 70l80 20v130l-80 20M190 260h220M200 260v60h200v-60M210 320v150M390 320v150" {S}/><circle cx="210" cy="482" r="12" {S}/><circle cx="390" cy="482" r="12" {S}/><path d="M60 500h480" {S}/>',
 "classica": f'<ellipse cx="300" cy="150" rx="88" ry="112" {S}/><path d="M70 290h460M80 290v100h120V290M400 290v100h120V290M80 323h120M80 356h120M400 323h120M400 356h120M90 390v110M510 390v110M200 320h200" {S}/><path d="M60 500h480" {S}/>',
 "natural": f'<path d="M220 270V130a80 80 0 0 1 160 0v140z" {S}/><path d="M120 290h360M130 290v80h340v-80M130 370v130M470 370v130" {S}/>' + "".join(f'<path d="M{x} 300l20 60M{x+20} 300l-20 60" {S} stroke-width="1.6"/>' for x in range(145, 455, 24)) + f'<path d="M460 290v-50c-12 0-20-10-20-24h40c0 14-8 24-20 24M460 216c-10-40-30-70-40-90M460 216c8-40 26-70 40-96M460 216c0-50 4-80 4-110" {S}/>',
 "minimalista": f'<circle cx="300" cy="150" r="110" {S}/><path d="M130 310h340M150 310l-14 190M450 310l14 190M60 500h480" {S}/><path d="M262 400h76M270 400l-8 100M330 400l8 100" {S}/>',
}
def estilo(name, e, i):
    tr = "".join(f'<div style="padding:18px 0;border-top:1.5px solid {CARA}44;font:300 32px J;color:{CHOC}">{t}</div>' for t in e["tr"])
    body = (f'<svg viewBox="0 0 600 520" style="position:absolute;left:240px;top:90px;width:600px">{DRAW[e["id"]]}</svg>'
            f'<div style="position:absolute;left:110px;right:110px;top:660px"><p class="eyb" style="color:{CARA}">estilo {i:02d} de 06</p>'
            f'<div class="t" style="font-size:120px;color:{CAFE};margin:14px 0 30px"><i>{e["n"]}</i></div>{tr}</div>'
            f'<img src="{mono(False)}" style="position:absolute;right:110px;bottom:70px;width:100px">')
    page(name, 1080, 1350, body, CREME)

def carrossel(name, s, i, n):
    pg = f'<div class="h" style="position:absolute;right:90px;top:90px;color:{{c}}">{i:02d} / {n:02d}</div>'
    if s["t"] in ("capa", "fim"):
        body = (pg.format(c=BEGE) + f'<img src="{logo(True) if s["t"]=="fim" else mono(True)}" style="position:absolute;left:90px;top:{"880" if s["t"]=="fim" else "90"}px;width:{"420" if s["t"]=="fim" else "160"}px">'
                f'<div style="position:absolute;left:90px;right:90px;top:{"300" if s["t"]=="fim" else "430"}px"><div class="t" style="font-size:{120 if s["t"]=="capa" else 104}px;color:{CREME}">{s["tit"]}</div>'
                f'<p class="x" style="color:{BEGE};margin-top:34px;max-width:780px">{s["txt"]}</p></div>'
                + (f'<div class="h" style="position:absolute;left:90px;bottom:90px;color:{BEGE}">arrasta para o lado →</div>' if s["t"]=="capa" else ""))
        page(name, 1080, 1350, body, CAFE)
    else:
        body = (pg.format(c=CARA) + f'<div class="t" style="position:absolute;left:80px;top:40px;font-size:300px;font-style:italic;color:{BRONZE};opacity:.9">{s["n"]}</div>'
                f'<div style="position:absolute;left:90px;right:90px;top:470px"><div class="t" style="font-size:100px;color:{CAFE}">{s["tit"]}</div>'
                f'<div style="width:90px;height:2px;background:{CARA};margin:40px 0"></div><p class="x" style="font-size:34px;color:{CHOC};max-width:820px">{s["txt"]}</p></div>'
                f'<img src="{mono(False)}" style="position:absolute;right:90px;bottom:70px;width:100px">')
        page(name, 1080, 1350, body, CREME)

for it in CONTEUDO:
    {"foto": foto, "tipo": tipo, "lista": lista}[it["tipo"]](f"{P}-conteudo-{it['id']}", it)
for it in DATAS:
    {"foto": foto, "tipo": tipo}[it["tipo"]](f"{P}-data-{it['id']}", it)
for i, e in enumerate(ESTILOS, 1): estilo(f"{P}-estilo-{i:02d}-{e['id']}", e, i)
for i, s in enumerate(CARROSSEL, 1): carrossel(f"{P}-carrossel-{i:02d}", s, i, len(CARROSSEL))
for it in STORIES:
    {"foto": foto, "tipo": tipo}[it["tipo"]](f"{P}-story-{it['id']}", it, story=True)
json.dump(jobs, open(f"{H}/jobs.json", "w")); print(len(jobs))
