import os, sys
from shapely import affinity
from mono import M
from geo import to_d
from text import text_path
OUT=os.path.abspath('..')
CAFE="#2B2118";CHOC="#59402B";CARA="#89613A";BRONZE="#B58B56";BEGE="#D8B98A";CREME="#F3E8D3"
NAMES={'1':('Traço contínuo','Um único gesto desenha o C e, sem tirar a pena do papel, se curva para dentro formando o bojo do p. O topo do C é também o topo do p.'),
       '2':('O p que vira C','O bojo do p se abre e se torna o C. Haste firme, curvas em alto contraste e terminal em gota, como nas grandes grifes editoriais.'),
       '3':('Infinito','O bojo do p e o C são os dois laços de um infinito. O cruzamento por cima e por baixo dá profundidade sem efeitos.'),
       '4':('Geométrico','O C envolve o p em anéis concêntricos de mesma espessura. O espaço negativo separa as letras e cria o encaixe.')}
os.makedirs(OUT+'/svg',exist_ok=True); os.makedirs(OUT+'/apresentacao',exist_ok=True)
def norm(g,h=200):
    x0,y0,x1,y1=g.bounds; s=h/(y1-y0)
    return affinity.affine_transform(g,[s,0,0,s,-x0*s,-y0*s])
def mono_svg(k,color,bg=None,pad=0.18):
    g=norm(M[k]); x0,y0,x1,y1=g.bounds; w=x1;h=y1; P=pad*h
    vb=f"{-P:.1f} {-P:.1f} {w+2*P:.1f} {h+2*P:.1f}"
    bgr=f'<rect x="{-P}" y="{-P}" width="{w+2*P}" height="{h+2*P}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{bgr}<path d="{to_d(g)}" fill="{color}" fill-rule="evenodd"/></svg>'
def lockup_svg(k,style,c1=CAFE,c2=CARA,c3=CAFE,bg=None):
    g=norm(M[k],200); gw=g.bounds[2]
    if style=='serif': d1,w1,b1=text_path('Penteadeiras','serif',60,0.015)
    else: d1,w1,b1=text_path('Penteadeiras','script',70,0)
    d2,w2,b2=text_path('COUTINHO','sans',19,0.62)
    W=max(w1,w2,gw)+40; cx=W/2
    y1=200+ (78 if style=='serif' else 86); y2=y1+(50 if style=='serif' else 46)
    H=y2+10
    P=50
    bgr=f'<rect x="{-P}" y="{-P}" width="{W+2*P}" height="{H+2*P}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-P} {-P} {W+2*P:.1f} {H+2*P:.1f}">{bgr}'
      f'<path transform="translate({cx-gw/2:.2f},0)" d="{to_d(g)}" fill="{c1}" fill-rule="evenodd"/>'
      f'<path transform="translate({cx-(b1[0]+b1[2])/2:.2f},{y1})" d="{d1}" fill="{c3}"/>'
      f'<path transform="translate({cx-w2/2:.2f},{y2})" d="{d2}" fill="{c2}"/></svg>')
for k,(n,_) in NAMES.items():
    slug=f"0{k}"
    open(f"{OUT}/svg/monograma-{slug}-cafe.svg","w").write(mono_svg(k,CAFE))
    open(f"{OUT}/svg/monograma-{slug}-creme.svg","w").write(mono_svg(k,CREME))
    for st in ('serif','script'):
        open(f"{OUT}/svg/assinatura-{slug}-{st}.svg","w").write(lockup_svg(k,st))
        open(f"{OUT}/svg/assinatura-{slug}-{st}-negativo.svg","w").write(lockup_svg(k,st,CREME,BEGE,CREME))
# presentation boards
def inline(svg,cls=''): return svg.replace('<svg ',f'<svg class="{cls}" ',1)
css=f"""*{{margin:0;box-sizing:border-box}}body{{width:1600px;height:1000px;background:#FBF7F0;font-family:J;color:{CAFE}}}
@font-face{{font-family:J;src:url(file://{os.path.abspath('../../')}/x)}}
.wrap{{display:grid;grid-template-columns:900px 1fr;height:100%}}
.hero{{background:{CREME};display:flex;align-items:center;justify-content:center;position:relative}}
.hero svg{{height:540px;overflow:visible}}
.tag{{position:absolute;left:56px;top:48px;font:500 13px/1.4 sans-serif;letter-spacing:.35em;color:{CARA}}}
.tag b{{display:block;font:400 34px Georgia,serif;letter-spacing:0;color:{CAFE};margin-top:10px}}
.desc{{position:absolute;left:56px;bottom:48px;right:120px;font:400 15px/1.6 sans-serif;color:{CHOC}}}
.side{{display:grid;grid-template-rows:1fr 1fr 210px}}
.cell{{display:flex;align-items:center;justify-content:center;border-left:1px solid #eadfcc;border-bottom:1px solid #eadfcc;background:#fff}}
.cell svg{{height:300px}}
.apps{{display:grid;grid-template-columns:repeat(4,1fr)}}
.apps div{{display:flex;align-items:center;justify-content:center}}
.apps svg{{height:120px}}
.ig{{width:140px;height:140px;border-radius:50%;background:{CAFE};display:flex;align-items:center;justify-content:center}}
.ig svg{{height:92px!important}}
"""
for k,(n,desc) in NAMES.items():
    html=f"""<html><head><style>{css}</style></head><body><div class=wrap>
<div class=hero><div class=tag>CONCEITO 0{k}<b>{n}</b></div>{inline(mono_svg(k,CAFE,pad=.03))}<div class=desc>{desc}</div></div>
<div class=side><div class=cell>{inline(lockup_svg(k,'serif'))}</div><div class=cell>{inline(lockup_svg(k,'script'))}</div>
<div class=apps>
<div style="background:{CAFE}"><div class=ig>{inline(mono_svg(k,BEGE,pad=0))}</div></div>
<div style="background:{CHOC}">{inline(mono_svg(k,CREME,pad=.1))}</div>
<div style="background:{BEGE}">{inline(mono_svg(k,CAFE,pad=.1))}</div>
<div style="background:#fff;flex-direction:column;gap:14px">{inline(mono_svg(k,BRONZE,pad=.1))}<span style="display:flex;gap:14px;align-items:end">{inline(mono_svg(k,CAFE,pad=0)).replace('<svg ','<svg style="height:32px" ',1)}{inline(mono_svg(k,CAFE,pad=0)).replace('<svg ','<svg style="height:16px" ',1)}</span></div>
</div></div></div></body></html>"""
    open(f"board{k}.html","w").write(html)
