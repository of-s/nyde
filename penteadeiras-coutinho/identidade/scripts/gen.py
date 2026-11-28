"""Gera SVG + PNG de todas as variações (pasta marca/ e site/)."""
import json, os, sys
from brand import *
R = os.path.abspath(f"{H}/../..")
OUT = f"{R}/marca"; SITE = f"{R}/site"
os.makedirs(OUT, exist_ok=True); os.makedirs(SITE, exist_ok=True)
P = "penteadeiras-coutinho"
jobs = []
def add(name, svg, w, h, transparent=True, folder=OUT, svgfile=True):
    if svgfile: open(f"{folder}/{name}.svg", "w").write(svg)
    jobs.append({"file": f"{folder}/{name}.png", "w": w, "h": h, "transparent": transparent, "html": svg})
W3 = 3000; H3 = round(W3 * (LH + LW * .08) / (LW * 1.08))
# 1. logo com fundo transparente
LOGOS = [("metalica", "metal", CHOC, CARA), ("metalica-clara", "metal-claro", BEGE, BEGE),
         ("duas-cores", CARA, CHOC, BRONZE), ("cafe", CAFE, None, None), ("chocolate", CHOC, None, None),
         ("caramelo", CARA, None, None), ("bronze", BRONZE, None, None), ("bege-dourado", BEGE, None, None), ("creme", CREME, None, None)]
for nm, m, t1, t2 in LOGOS:
    add(f"{P}-logo-{nm}", logo_svg(m, t1, t2), W3, H3)
# 2. logo sobre fundo (2400 x 1800)
FUNDOS = [("metalica-fundo-creme", "metal", CHOC, CARA, CREME), ("metalica-fundo-papel", "metal", CHOC, CARA, PAPEL),
          ("metalica-clara-fundo-cafe", "metal-claro", BEGE, BEGE, CAFE), ("creme-fundo-cafe", CREME, None, None, CAFE),
          ("bege-fundo-chocolate", BEGE, CREME, BEGE, CHOC), ("creme-fundo-caramelo", CREME, None, None, CARA),
          ("cafe-fundo-bege", CAFE, None, None, BEGE), ("chocolate-fundo-creme", CHOC, None, None, CREME),
          ("creme-fundo-bronze", CREME, None, None, BRONZE)]
for nm, m, t1, t2, bg in FUNDOS:
    add(f"{P}-logo-{nm}", logo_svg(m, t1, t2, bg=bg), 2400, 1800, transparent=False)
# 3. monograma
for nm, c in [("metalico", "metal"), ("metalico-claro", "metal-claro"), ("cafe", CAFE), ("chocolate", CHOC), ("bronze", BRONZE), ("bege-dourado", BEGE), ("creme", CREME)]:
    sv = mono_svg(c); vb = sv.split('viewBox="')[1].split('"')[0].split()
    add(f"{P}-monograma-{nm}", sv, 2048, round(2048 * float(vb[3]) / float(vb[2])))
# 4. aplicações
APL = [("avatar-cafe", mono_svg("metal-claro", "circle", CAFE)), ("avatar-creme", mono_svg("metal", "circle", CREME)),
       ("avatar-chocolate", mono_svg(BEGE, "circle", CHOC)),
       ("selo-vazado-bronze", mono_svg(BRONZE, "ring", BRONZE)), ("selo-vazado-cafe", mono_svg(CAFE, "ring", CAFE)),
       ("icone-quadrado-cafe", mono_svg("metal-claro", "square", CAFE)), ("icone-quadrado-creme", mono_svg("metal", "square", CREME))]
for nm, sv in APL:
    add(f"{P}-{nm}", sv, 2048, 2048)
# 5. site: favicon 32 (só símbolo, chapado, ocupando mais área), 180 e 512
FAV = mono_svg(BEGE, "full", CAFE, frac=.86, bold=70)
add("favicon", FAV, 32, 32, transparent=False, folder=SITE)
add("favicon-48", FAV, 48, 48, transparent=False, folder=SITE, svgfile=False)
add("apple-touch-icon", mono_svg("metal-claro", "full", CAFE, frac=.74), 180, 180, transparent=False, folder=SITE)
add("icone-512", mono_svg("metal-claro", "full", CAFE, frac=.74), 512, 512, transparent=False, folder=SITE)
json.dump(jobs, open(f"{H}/jobs.json", "w"))
print(len(jobs), "arquivos")
