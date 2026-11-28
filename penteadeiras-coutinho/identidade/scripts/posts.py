"""Feed de apresentação Penteadeiras Coutinho (12 artes 1080x1350)."""
import base64, os, random
from brand import *
R = os.path.abspath(f"{H}/../..")
OUT = f"{H}/feed_html"; os.makedirs(OUT, exist_ok=True)
FONT = base64.b64encode(open(f"{H}/Jost.ttf", "rb").read()).decode()
IG = "@penteadeirascoutinho"  # confirmar com a cliente

def svg(w, h, inner, style=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block;{style}">{inner}</svg>'
def logo(m, w, t1=None, t2=None):
    return svg(w, round(w * LH / LW), logo_g(m, t1, t2, w))
def mono(c, w, bold=0):
    h = round(w * (MY1 - MY0) / (MX1 - MX0))
    return svg(w, h, mono_g(c, w, w / 2, h / 2, bold))

def pattern(w, h, cell, fg, bg, seed=3, scale=.66):
    r = random.Random(seed); items = []
    for y in range(-1, int(h / (cell * .62)) + 2):
        for x in range(-1, w // cell + 2):
            cx = x * cell + (cell / 2 if y % 2 else 0); cy = y * cell * .62
            rot = 0
            items.append(f'<g transform="rotate({rot} {cx:.0f} {cy:.0f})">{mono_g(fg, cell*scale, cx, cy)}</g>')
    return svg(w, h, f'<rect width="{w}" height="{h}" fill="{bg}"/>' + "".join(items))

def b64svg(s): return "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()
GRAIN = b64svg('<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0"/></filter><rect width="300" height="300" filter="url(#n)"/></svg>')
PLASTER = b64svg('<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="5" seed="7"/><feColorMatrix values="0 0 0 0 .55  0 0 0 0 .45  0 0 0 0 .36  0 0 0 .55 -.15"/></filter><rect width="600" height="600" filter="url(#n)"/></svg>')
WOOD = b64svg('<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350"><filter id="w"><feTurbulence type="fractalNoise" baseFrequency=".004 .09" numOctaves="4" seed="4"/><feColorMatrix values="0 0 0 0 .23  0 0 0 0 .13  0 0 0 0 .06  0 0 0 1.4 -.35"/></filter><rect width="1080" height="1350" fill="#8a5a33"/><rect width="1080" height="1350" filter="url(#w)"/></svg>')

BASE = f"""@font-face{{font-family:Jost;src:url(data:font/ttf;base64,{FONT}) format('truetype');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:Jost,sans-serif;font-weight:300;position:relative;-webkit-font-smoothing:antialiased}}
.grain:after{{content:"";position:absolute;inset:0;background:url({GRAIN});opacity:.08;mix-blend-mode:multiply;pointer-events:none;z-index:50}}
.c{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
.cap{{position:absolute;left:0;right:0;bottom:80px;text-align:center;font-size:19px;letter-spacing:.42em;text-transform:uppercase;padding-left:.42em}}
"""
def page(name, body, css="", bg=CREME, cls="grain"):
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body class="{cls}" style="background:{bg}">{body}</body></html>')

# 01 padrão
page("01-padrao", pattern(1080, 1350, 250, CARA, CAFE, seed=11))
# 02 símbolo
page("02-simbolo", f'<div class="c">{mono("metal", 700)}</div><div class="cap" style="color:{CARA}">o símbolo · pc infinito</div>', bg=CREME)
# 03 logo
page("03-logo", f'<div class="c">{logo("metal-claro", 720, BEGE, BEGE)}</div>', bg=CAFE)
# 04 cartões
back = (f'<div class="card back"><div class="pat">{pattern(620, 360, 130, CHOC, CREME, seed=5)}</div>'
        f'<div class="info"><b>Penteadeiras Coutinho</b><span>atendimento personalizado</span><span>{IG}</span></div></div>')
front = f'<div class="card front">{logo("metal-claro", 330, BEGE, BEGE)}</div>'
page("04-cartoes", back + front, css=f"""
.card{{position:absolute;width:620px;height:360px;border-radius:6px;overflow:hidden}}
.back{{left:300px;top:660px;transform:rotate(-14deg);background:{CREME};box-shadow:0 2px 3px rgba(43,33,24,.25),20px 40px 60px rgba(43,33,24,.35)}}
.back .pat{{position:absolute;inset:0;opacity:.35}}
.back .info{{position:absolute;right:0;top:0;bottom:0;width:60%;background:{CREME};padding:44px 44px;display:flex;flex-direction:column;justify-content:flex-end;gap:8px;color:{CHOC};font-size:18px;letter-spacing:.06em}}
.back .info b{{font-weight:500;font-size:23px;color:{CAFE};margin-bottom:4px;letter-spacing:.02em}}
.front{{left:150px;top:380px;transform:rotate(-7deg);background:{CAFE};display:flex;align-items:center;justify-content:center;box-shadow:0 1px 2px rgba(0,0,0,.2),26px 50px 70px rgba(43,33,24,.4)}}
""", bg=BEGE)
# 05 sacola + etiqueta
bag = f'''<div class="bag"><div class="handle"></div><div class="face">{logo("metal", 360)}</div><div class="side"></div></div>
<div class="tag"><div class="hole"></div>{mono("metal-claro", 130)}</div><div class="string"></div>'''
page("05-sacola", bag, css=f"""
.bag{{position:absolute;left:250px;top:330px;width:520px;height:640px}}
.bag .face{{position:absolute;inset:0;background:linear-gradient(100deg,{CREME},#f8efdf 60%,#eadcc3);display:flex;align-items:center;justify-content:center;box-shadow:40px 60px 80px rgba(43,33,24,.32)}}
.bag .side{{position:absolute;left:100%;top:0;width:90px;height:640px;background:linear-gradient(90deg,#dccbaf,#cbb796);transform-origin:left;transform:skewY(-28deg)}}
.bag .handle{{position:absolute;left:150px;top:-120px;width:220px;height:200px;border:12px solid {CHOC};border-bottom:0;border-radius:110px 110px 0 0}}
.tag{{position:absolute;left:720px;top:840px;width:240px;height:330px;background:{CAFE};border-radius:14px;display:flex;align-items:center;justify-content:center;transform:rotate(9deg);box-shadow:20px 34px 46px rgba(43,33,24,.4);z-index:3}}
.tag .hole{{position:absolute;top:26px;left:104px;width:32px;height:32px;border-radius:50%;background:{BEGE};box-shadow:inset 0 3px 6px rgba(0,0,0,.4)}}
.string{{position:absolute;left:800px;top:700px;width:5px;height:160px;background:{BRONZE};transform:rotate(-8deg);z-index:2}}
""", bg=BEGE)
# 06 fachada
sign = f'''<div class="wall"></div><div class="shade"></div><div class="bracket"></div>
<div class="sign"><div class="face">{logo("metal-claro", 380, BEGE, BEGE)}</div></div>'''
page("06-fachada", sign, css=f"""
.wall{{position:absolute;inset:0;background:#d9c6aa url({PLASTER});background-size:600px}}
.shade{{position:absolute;inset:0;background:linear-gradient(120deg,rgba(255,255,255,.25),rgba(43,33,24,.22))}}
.bracket{{position:absolute;left:0;top:540px;width:250px;height:34px;background:linear-gradient({CHOC},{CAFE});box-shadow:0 30px 40px rgba(0,0,0,.25)}}
.sign{{position:absolute;left:220px;top:340px;width:640px;height:640px;border-radius:50%;background:radial-gradient(circle at 35% 30%,{BEGE},{CARA} 55%,{CHOC});padding:22px;box-shadow:60px 70px 80px rgba(43,33,24,.4)}}
.face{{width:100%;height:100%;border-radius:50%;background:radial-gradient(circle at 40% 35%,#3a2c20,{CAFE} 70%);display:flex;align-items:center;justify-content:center;box-shadow:inset 0 0 40px rgba(0,0,0,.5)}}
""", cls="")
# 07 gravação na madeira
eng = svg(760, 380, f'''<defs><filter id="e" x="-5%" y="-5%" width="110%" height="110%">
<feOffset dx="0" dy="-3" in="SourceAlpha" result="o"/><feGaussianBlur in="o" stdDeviation="2" result="b"/>
<feComposite in="SourceAlpha" in2="b" operator="out" result="in"/><feFlood flood-color="#000" flood-opacity=".7"/><feComposite in2="in" operator="in" result="sh"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="sh"/></feMerge></filter></defs>
<g filter="url(#e)">{mono_g("#3b2414", 700, 380, 190)}</g><g opacity=".22">{mono_g(BEGE, 700, 380, 192)}</g>''')
page("07-gravacao", f'<div class="wood"></div><div class="vig"></div><div class="c">{eng}</div><div class="cap" style="color:{BEGE}">gravado na madeira</div>', css=f"""
.wood{{position:absolute;inset:0;background:url({WOOD});background-size:cover}}
.vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,rgba(255,220,170,.18),rgba(20,10,4,.55))}}
""", cls="")
# 08 frase
page("08-frase", f'''<div style="position:absolute;left:96px;top:120px">{mono("metal-claro", 170)}</div>
<div style="position:absolute;left:96px;right:96px;top:470px;color:{CREME};font-size:88px;line-height:1.06;letter-spacing:-.015em">o seu momento<br>diante do espelho<br><b style="font-weight:500;color:{BEGE}">merece elegância.</b></div>
<div style="position:absolute;left:96px;bottom:110px;color:{BRONZE};font-size:19px;letter-spacing:.38em;text-transform:uppercase">{IG}</div>''', bg=CHOC)
# 09 caixa (embalagem)
box = f'''<div class="floor"></div><div class="scene"><div class="cube">
<div class="f front">{logo("metal", 300)}</div><div class="f side">{mono("metal-claro", 260)}</div><div class="f top"><i></i></div></div></div>'''
page("09-embalagem", box, css=f"""
.floor{{position:absolute;left:180px;top:1020px;width:720px;height:90px;border-radius:50%;background:rgba(43,33,24,.4);filter:blur(30px)}}
.scene{{position:absolute;left:250px;top:340px;width:560px;height:620px;perspective:1800px}}
.cube{{position:relative;width:420px;height:420px;transform-style:preserve-3d;transform:translate(70px,120px) rotateX(-18deg) rotateY(-36deg)}}
.f{{position:absolute;display:flex;align-items:center;justify-content:center}}
.front{{width:420px;height:420px;background:linear-gradient(160deg,#f8efdf,{CREME});transform:translateZ(210px)}}
.side{{width:420px;height:420px;background:linear-gradient(160deg,{CHOC},{CAFE});transform:rotateY(90deg) translateZ(210px)}}
.top{{width:420px;height:420px;background:#efe2c8;transform:rotateX(90deg) translateZ(210px)}}
.top i{{position:absolute;left:190px;top:0;width:40px;height:420px;background:{BRONZE}}}
""", bg=BEGE)
# 10 paleta
sw = [(CREME, CAFE), (BEGE, CAFE), (BRONZE, CAFE), (CARA, CREME), (CHOC, CREME), (CAFE, CREME)]
rows = "".join(f'<div class="sw" style="background:{c};color:{t}"><span>{NOMES[c]}</span><span>{c}</span></div>' for c, t in sw)
page("10-paleta", f'<div class="hd">paleta</div><div class="sws">{rows}</div>', css=f"""
.hd{{position:absolute;left:90px;top:90px;font-size:19px;letter-spacing:.4em;text-transform:uppercase;color:{CARA}}}
.sws{{position:absolute;left:90px;right:90px;top:170px;bottom:90px;display:flex;flex-direction:column}}
.sw{{flex:1;display:flex;justify-content:space-between;align-items:flex-end;padding:0 32px 22px;font-size:22px;letter-spacing:.08em}}
""", bg=PAPEL)
# 11 tipografia
page("11-tipografia", f'''<div style="position:absolute;left:90px;top:90px;font-size:19px;letter-spacing:.4em;text-transform:uppercase;color:{CARA}">tipografia</div>
<div style="position:absolute;left:80px;top:230px;font-size:420px;line-height:1;color:{CHOC};letter-spacing:-.03em">Aa</div>
<div style="position:absolute;left:96px;top:740px;color:{CAFE};font-size:60px">Jost <b style="font-weight:500">Light / Medium</b></div>
<div style="position:absolute;left:96px;top:840px;color:{CARA};font-size:24px;letter-spacing:.5em">PENTEADEIRAS</div>
<div style="position:absolute;left:96px;right:96px;top:920px;color:{CHOC};font-size:32px;line-height:1.55;letter-spacing:.02em">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 &amp; @ ç ã é</div>''', bg=CREME)
# 12 papelaria
st = f'''<div class="env">{mono("metal-claro", 200)}</div><div class="sheet"><div class="hd">{logo("metal", 190)}</div>
{"".join(f'<i style="width:{w}%"></i>' for w in [92,100,96,88,100,74,0,98,94,100,60])}
<div class="sig">Penteadeiras Coutinho<br><small>{IG}</small></div></div>'''
page("12-papelaria", st, css=f"""
.sheet{{position:absolute;left:400px;top:130px;width:560px;height:792px;background:#fffaf2;transform:rotate(7deg);padding:64px 64px;box-shadow:0 2px 3px rgba(0,0,0,.25),30px 50px 70px rgba(43,33,24,.45)}}
.sheet .hd{{display:flex;justify-content:center;margin-bottom:80px}}
.sheet i{{display:block;height:7px;border-radius:4px;background:#eadfcc;margin-bottom:22px}}
.sig{{margin-top:60px;font-size:21px;color:{CAFE}}}.sig small{{font-size:13px;letter-spacing:.2em;color:{CARA}}}
.env{{position:absolute;left:70px;top:820px;width:600px;height:390px;z-index:2;background:linear-gradient(150deg,{CHOC},{CAFE});transform:rotate(-9deg);display:flex;align-items:center;justify-content:flex-start;padding-left:110px;box-shadow:30px 50px 70px rgba(0,0,0,.45)}}
""", bg=CARA)
print(len(os.listdir(OUT)))
