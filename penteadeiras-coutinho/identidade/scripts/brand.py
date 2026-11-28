"""Biblioteca da marca Penteadeiras Coutinho: paleta, logo vetorial em partes e monograma."""
import json, os, itertools
H = os.path.dirname(os.path.abspath(__file__))
J = json.load(open(f"{H}/logo.json"))
LW, LH = J["W"], J["H"]
MX0, MY0, MX1, MY1 = J["MB"]
CAFE, CHOC, CARA, BRONZE, BEGE, CREME = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3"
PAPEL = "#FBF6EE"  # creme bem claro (fundo de página)
NOMES = {CAFE: "Café profundo", CHOC: "Marrom chocolate", CARA: "Caramelo", BRONZE: "Bronze", BEGE: "Bege dourado", CREME: "Creme"}
_ids = itertools.count(1)
# degradê metálico só com cores da paleta (escuro → bronze → brilho bege → bronze → escuro)
GRAD = [(0, CHOC), (.22, CARA), (.42, BRONZE), (.52, BEGE), (.62, BRONZE), (.82, CARA), (1, CHOC)]
GRADL = [(0, CARA), (.25, BRONZE), (.48, BEGE), (.55, CREME), (.65, BEGE), (.85, BRONZE), (1, CARA)]  # para fundo escuro

def grad_def(gid, stops, x0, y0, x1, y1):
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}">{st}</linearGradient>'

def paint(c, defs, box):
    """c: cor hex, 'metal' ou 'metal-claro' → devolve fill."""
    if c in ("metal", "metal-claro"):
        gid = f"g{next(_ids)}"
        x0, y0, x1, y1 = box
        defs.append(grad_def(gid, GRAD if c == "metal" else GRADL, x0, y1, x1, y0))
        return f"url(#{gid})"
    return c

def logo_inner(m, t1=None, t2=None):
    """Conteúdo do logo no sistema de coordenadas do logo (0 0 LW LH)."""
    t1 = t1 or (m if m not in ("metal", "metal-claro") else CHOC)
    t2 = t2 or t1
    defs = []
    fm = paint(m, defs, (MX0, MY0, MX1, MY1))
    f1 = paint(t1, defs, (0, MY1, LW, LH)); f2 = paint(t2, defs, (0, MY1, LW, LH))
    return (f'<defs>{"".join(defs)}</defs><path fill="{fm}" fill-rule="evenodd" d="{J["m"]}"/>'
            f'<path fill="{f1}" fill-rule="evenodd" d="{J["t1"]}"/><path fill="{f2}" fill-rule="evenodd" d="{J["t2"]}"/>')

def logo_svg(m, t1=None, t2=None, bg=None, w=2400, h=1800, frac=.62, extra=""):
    if bg is None:
        pad = LW * .04
        return f'<svg xmlns="http://www.w3.org/2000/svg" {extra} viewBox="{-pad:.0f} {-pad:.0f} {LW+2*pad:.0f} {LH+2*pad:.0f}">{logo_inner(m,t1,t2)}</svg>'
    lw = w * frac; s = lw / LW; lh = LH * s
    if lh > h * .7: s = h * .7 / LH; lw = LW * s; lh = LH * s
    return (f'<svg xmlns="http://www.w3.org/2000/svg" {extra} viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{bg}"/>'
            f'<g transform="translate({(w-lw)/2:.1f} {(h-lh)/2:.1f}) scale({s:.5f})">{logo_inner(m,t1,t2)}</g></svg>')

def logo_g(m, t1=None, t2=None, w=600, x=0, y=0):
    """grupo posicionado (para montar mockups): largura w, canto superior esquerdo (x,y)."""
    s = w / LW
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.5f})">{logo_inner(m,t1,t2)}</g>'

def mono_inner(c, bold=0):
    defs = []; f = paint(c, defs, (MX0, MY0, MX1, MY1))
    st = f' stroke="{f}" stroke-width="{bold}" stroke-linejoin="round"' if bold else ""
    return f'<defs>{"".join(defs)}</defs><path fill="{f}" fill-rule="evenodd"{st} d="{J["m"]}"/>'

def mono_g(c, w, cx, cy, bold=0):
    """monograma centrado em (cx,cy) com largura w."""
    s = w / (MX1 - MX0); h = (MY1 - MY0) * s
    return f'<g transform="translate({cx - w/2 - MX0*s:.1f} {cy - h/2 - MY0*s:.1f}) scale({s:.5f})">{mono_inner(c, bold)}</g>'

def mono_svg(c, shape=None, shape_color=None, frac=.64, extra="", bold=0):
    if shape is None:
        mw, mh = MX1 - MX0, MY1 - MY0; p = mw * .03
        return f'<svg xmlns="http://www.w3.org/2000/svg" {extra} viewBox="{MX0-p:.0f} {MY0-p:.0f} {mw+2*p:.0f} {mh+2*p:.0f}">{mono_inner(c)}</svg>'
    S = 1000
    if shape == "circle": bg = f'<circle cx="500" cy="500" r="500" fill="{shape_color}"/>'
    elif shape == "ring": bg = f'<circle cx="500" cy="500" r="488" fill="none" stroke="{shape_color}" stroke-width="24"/>'; frac = frac * .92
    elif shape == "square": bg = f'<rect width="1000" height="1000" rx="220" fill="{shape_color}"/>'
    else: bg = f'<rect width="1000" height="1000" fill="{shape_color}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" {extra} viewBox="0 0 {S} {S}">{bg}{mono_g(c, S*frac, 500, 515, bold)}</svg>'

def mono_path_raw(): return J["m"], (MX0, MY0, MX1, MY1)

def wordmark_svg(c1, c2=None, extra=""):
    """Só o nome (PENTEADEIRAS + COUTINHO com filetes), sem o símbolo."""
    c2 = c2 or c1; y0 = MY1 + (LH - MY1) * .18
    return (f'<svg xmlns="http://www.w3.org/2000/svg" {extra} viewBox="0 {y0:.0f} {LW:.0f} {LH - y0 + 8:.0f}">'
            f'<path fill="{c1}" fill-rule="evenodd" d="{J["t1"]}"/><path fill="{c2}" fill-rule="evenodd" d="{J["t2"]}"/></svg>')
