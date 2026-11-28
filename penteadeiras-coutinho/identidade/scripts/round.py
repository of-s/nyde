"""Estilos redondos (como na Nath Lash): logo redonda e selo com texto em volta, texto em curvas."""
import json, math, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from brand import *
R0 = os.path.abspath(f"{H}/../..")
F = TTFont(f"{H}/Jost-400.ttf"); GS = F.getGlyphSet(); CM = F.getBestCmap(); UPM = F["head"].unitsPerEm; HM = F["hmtx"]
CAP = F["OS/2"].sCapHeight
def arc_text(txt, cx, cy, r, size, track, top=True, center_deg=None):
    """texto em arco. top: em cima, lendo no sentido horário; senão embaixo, legível da esquerda para a direita."""
    s = size / UPM
    advs = [HM[CM[ord(c)]][0] * s + (track * size if i < len(txt) - 1 else 0) for i, c in enumerate(txt)]
    total = sum(advs); span = total / r  # radianos
    out = []
    if top:
        a = math.radians(center_deg if center_deg is not None else -90) - span / 2
        for c, adv in zip(txt, advs):
            g = HM[CM[ord(c)]][0] * s; th = a + (g / 2) / r
            pen = SVGPathPen(GS)
            # glifo centrado em x, linha de base no raio r, topo para fora
            ca, sa = math.cos(th + math.pi / 2), math.sin(th + math.pi / 2)
            px, py = cx + r * math.cos(th), cy + r * math.sin(th)
            # matriz: rotação (th+90°) aplicada ao glifo (x direita, y para cima → para fora)
            m = (s * ca, s * sa, s * sa, -s * ca, 0, 0)
            ox, oy = -g / 2, 0
            m = (s * ca, s * sa, s * sa, -s * ca, px + ox * ca, py + ox * sa)
            GS[CM[ord(c)]].draw(TransformPen(pen, m)); out.append(pen.getCommands()); a += adv / r
    else:
        a = math.radians(center_deg if center_deg is not None else 90) + span / 2
        for c, adv in zip(txt, advs):
            g = HM[CM[ord(c)]][0] * s; th = a - (g / 2) / r
            pen = SVGPathPen(GS)
            ca, sa = math.cos(th - math.pi / 2), math.sin(th - math.pi / 2)
            # linha de base fora do raio para que o topo da letra toque o raio
            rb = r + CAP * s
            px, py = cx + rb * math.cos(th), cy + rb * math.sin(th)
            ox = -g / 2
            m = (s * ca, s * sa, -s * sa, s * ca, px + ox * ca, py + ox * sa)
            m = (s * ca, s * sa, s * sa, -s * ca, px + ox * ca, py + ox * sa)
            GS[CM[ord(c)]].draw(TransformPen(pen, m)); out.append(pen.getCommands()); a -= adv / r
    return "".join(out)

def selo(bg, ring, txt1, txt2, mono_c, dot=None):
    T1 = arc_text("PENTEADEIRAS", 500, 500, 372, 56, .36, True)
    T2 = arc_text("COUTINHO", 500, 500, 372, 56, .42, False)
    dot = dot or ring
    fill = f'<circle cx="500" cy="500" r="500" fill="{bg}"/>' if bg else ""
    o = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">{fill}'
         f'<circle cx="500" cy="500" r="{486 if bg else 490}" fill="none" stroke="{ring}" stroke-width="{3 if bg else 9}"/>'
         f'<circle cx="500" cy="500" r="345" fill="none" stroke="{ring}" stroke-width="2.5"/>'
         f'<path d="{T1}" fill="{txt1}"/><path d="{T2}" fill="{txt2}"/>'
         f'<circle cx="104" cy="500" r="7" fill="{dot}"/><circle cx="896" cy="500" r="7" fill="{dot}"/>'
         f'{mono_g(mono_c, 430, 500, 492)}</svg>')
    return o

def selo_circular(bg, ring, txt, mono_c):
    T = "PENTEADEIRAS COUTINHO · ELEGÂNCIA DIANTE DO ESPELHO · "
    r, size = 372, 44
    s_ = size / UPM
    base = sum(HM[CM[ord(c)]][0] * s_ for c in T)
    track = (2 * math.pi * r - base) / (size * len(T))  # espaço para fechar o círculo
    adv = [HM[CM[ord(c)]][0] * s_ + track * size for c in T]
    head = sum(adv[:len("PENTEADEIRAS COUTINHO")]) - track * size
    start = -90 - math.degrees(head / r) / 2  # PENTEADEIRAS COUTINHO centralizado no alto
    d = arc_text(T, 500, 500, r, size, track, True, center_deg=start + 180)
    fill = f'<circle cx="500" cy="500" r="500" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">{fill}'
            f'<circle cx="500" cy="500" r="{484 if bg else 488}" fill="none" stroke="{ring}" stroke-width="{4 if bg else 10}"/>'
            f'<circle cx="500" cy="500" r="345" fill="none" stroke="{ring}" stroke-width="2.5"/>'
            f'<path d="{d}" fill="{txt}"/>{mono_g(mono_c, 470, 500, 500)}</svg>')

def redonda(bg, m, t1, t2):
    lw = 660; s = lw / LW; lh = LH * s
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000"><circle cx="500" cy="500" r="500" fill="{bg}"/>'
            f'{logo_g(m, t1, t2, lw, (1000-lw)/2, (1000-lh)/2 + 10)}</svg>')

if __name__ == "__main__":
    OUT = f"{R0}/marca"; P = "penteadeiras-coutinho-"; jobs = []
    items = [("selo-premium-creme", selo(CREME, BRONZE, CHOC, CARA, "metal")),
             ("selo-bronze-no-cafe", selo(CAFE, BRONZE, BEGE, BEGE, "metal-claro")),
             ("selo-creme-no-chocolate", selo(CHOC, BEGE, CREME, BEGE, BEGE)),
             ("selo-cafe", selo(None, CAFE, CAFE, CAFE, CAFE)),
             ("selo-bronze", selo(None, BRONZE, BRONZE, BRONZE, BRONZE)),
             ("logo-redonda-bronze", redonda(BRONZE, CREME, CREME, CREME)),
             ("logo-redonda-cafe", redonda(CAFE, "metal-claro", CREME, BEGE)),
             ("logo-redonda-creme", redonda(CREME, "metal", CHOC, CARA)),
             ("logo-redonda-chocolate", redonda(CHOC, BEGE, CREME, BEGE)),
             ("selo-creme", selo(None, CREME, CREME, CREME, CREME)),
             ("selo-bronze-e-cafe", selo(PAPEL, CAFE, CAFE, CARA, "metal", dot=BRONZE)),
             ("avatar-bronze", mono_svg(CREME, "circle", BRONZE)),
             ("selo-circular-creme", selo_circular(CREME, BRONZE, CHOC, "metal")),
             ("selo-circular-cafe", selo_circular(CAFE, BRONZE, BEGE, "metal-claro")),
             ("selo-circular-chocolate", selo_circular(CHOC, BEGE, CREME, BEGE)),
             ("selo-circular-vazado-cafe", selo_circular(None, CAFE, CAFE, CAFE)),
             ("icone-cafe", mono_svg("metal-claro", "full", CAFE, frac=.7)),
             ("icone-creme", mono_svg("metal", "full", CREME, frac=.7)),
             ("icone-bronze", mono_svg(CREME, "full", BRONZE, frac=.7))]
    for n, sv in items:
        open(f"{OUT}/{P}{n}.svg", "w").write(sv)
        jobs.append({"file": f"{OUT}/{P}{n}.png", "w": 2048, "h": 2048, "transparent": True, "html": sv})
    json.dump(jobs, open(f"{H}/jobs_round.json", "w")); print(len(jobs))
