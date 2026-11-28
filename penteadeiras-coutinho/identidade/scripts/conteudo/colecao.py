"""Coleção Dezembro: 12 pôsteres 1080x1440 (3:4) com um sistema único, pensados para o mosaico do perfil.
Sistema: moldura fina a 36 px, cabeçalho com numeração da série, título em Cormorant com uma palavra em itálico,
texto em Jost Light, filete bronze de 64 px, fundos alternando escuro e claro em tabuleiro, logo variando a cada peça."""
import json, os, math, random
from textos import IG, TAGS, cap
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); FOT = f"{R}/identidade/fotos"; CLI = f"{FOT}/cliente"; MAR = f"{R}/marca"
OUT = f"{H}/html_col"; os.makedirs(OUT, exist_ok=True)
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
P = "penteadeiras-coutinho"; W, HT = 1080, 1440
M = lambda n: f"file://{MAR}/{P}-{n}.svg"
CSS = f"""@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant.ttf);font-weight:300 700}}@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant-Italic.ttf);font-style:italic;font-weight:300 700}}
@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{HT}px;overflow:hidden;position:relative;font-family:J;font-weight:300;-webkit-font-smoothing:antialiased}}
.a{{position:absolute}}
.hl{{font-family:C;font-weight:400;line-height:.98;letter-spacing:-.012em}}.hl i{{font-style:italic;font-weight:400}}
.lb{{font:400 17px J;letter-spacing:.4em;text-transform:uppercase}}
.tx{{font:300 29px/1.5 J}}
.rule{{width:64px;height:1.5px}}
.grain:after{{content:"";position:absolute;inset:0;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .5 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>");opacity:.06;mix-blend-mode:multiply;pointer-events:none;z-index:40}}"""
DARK = dict(bg=CAFE, fg=CREME, ac=BEGE, soft="rgba(243,232,211,.78)", line="rgba(216,185,138,.42)")
LIGHT = dict(bg=CREME, fg=CAFE, ac=CARA, soft=CHOC, line="rgba(137,97,58,.38)")
jobs, POSTS = [], []

def frame(t, n, extra_right="DEZEMBRO 2026"):
    """Elementos fixos da série: moldura, numeração, data e @."""
    return (f'<div class="a" style="inset:36px;border:1.5px solid {t["line"]};z-index:30;pointer-events:none"></div>'
            f'<div class="a lb" style="left:72px;top:66px;color:{t["ac"]};z-index:31">Nº {n:02d}</div>'
            f'<div class="a lb" style="right:72px;top:66px;color:{t["ac"]};z-index:31">{extra_right}</div>')
def handle(t, align="left"):
    pos = "left:72px" if align == "left" else ("right:72px" if align == "right" else "left:0;right:0;text-align:center")
    return f'<div class="a lb" style="{pos};bottom:66px;color:{t["ac"]};z-index:31;letter-spacing:.32em">{IG}</div>'
def rule(t, extra=""): return f'<div class="rule" style="background:{t["ac"]};{extra}"></div>'
def page(n, key, t, body, nome, legenda, d):
    name = f"{P}-dezembro-{n:02d}-{key}"
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body class="grain" style="background:{t["bg"]}">{body}{frame(t, n)}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": W, "h": HT}); POSTS.append(dict(f=f"{name}.jpg", n=nome, cap=legenda, d=d, nr=n))

# ---------- ilustrações vetoriais (cores exatas da marca) ----------
def bauble(x, y, r, s, kind=0, uid="b"):
    """bolinha metálica pendurada: fio de comprimento s, tampa, esfera com brilho; kind muda o acabamento."""
    pal = [(CREME, BEGE, BRONZE, CHOC), (BEGE, BRONZE, CARA, CAFE), ("#FFF8EC", CREME, BEGE, CARA)][kind % 3]
    g = f"{uid}{x}{y}"
    rib = "".join(f'<ellipse cx="{x}" cy="{y+s+r}" rx="{r*k:.1f}" ry="{r:.1f}" fill="none" stroke="{pal[3]}" stroke-opacity=".18" stroke-width="1.2"/>' for k in (.35, .7)) if kind == 1 else ""
    return (f'<defs><radialGradient id="{g}" cx=".34" cy=".3" r=".8"><stop offset="0" stop-color="{pal[0]}"/><stop offset=".35" stop-color="{pal[1]}"/><stop offset=".75" stop-color="{pal[2]}"/><stop offset="1" stop-color="{pal[3]}"/></radialGradient>'
            f'<linearGradient id="{g}c" x1="0" x2="1"><stop offset="0" stop-color="{CARA}"/><stop offset=".5" stop-color="{CREME}"/><stop offset="1" stop-color="{CARA}"/></linearGradient></defs>'
            f'<line x1="{x}" y1="0" x2="{x}" y2="{y+s-r*.18}" stroke="{BEGE}" stroke-opacity=".7" stroke-width="1.4"/>'
            f'<ellipse cx="{x+r*.18}" cy="{y+s+r*1.98}" rx="{r*.8}" ry="{r*.12}" fill="#000" opacity=".18"/>'
            f'<circle cx="{x}" cy="{y+s+r}" r="{r}" fill="url(#{g})"/>{rib}'
            f'<rect x="{x-r*.2}" y="{y+s-r*.12}" width="{r*.4}" height="{r*.24}" rx="2" fill="url(#{g}c)"/>'
            f'<ellipse cx="{x-r*.35}" cy="{y+s+r*.62}" rx="{r*.16}" ry="{r*.1}" fill="#fff" opacity=".55" transform="rotate(-35 {x-r*.35} {y+s+r*.62})"/>')
def burst(cx, cy, R, n, seed, c1=BEGE, c2=CREME):
    rnd = random.Random(seed); out = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-.06, .06); L = R * rnd.uniform(.55, 1)
        x1, y1 = cx + math.cos(a) * L * .18, cy + math.sin(a) * L * .18; x2, y2 = cx + math.cos(a) * L, cy + math.sin(a) * L
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="url(#fw)" stroke-width="{rnd.uniform(1.2,2.4):.1f}" stroke-linecap="round" opacity="{rnd.uniform(.55,1):.2f}"/>')
        out.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="{rnd.uniform(1.6,3.6):.1f}" fill="{c2 if rnd.random()<.4 else c1}"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R*.05:.1f}" fill="{c2}" opacity=".9"/>')
    return "".join(out)
def fireworks(spec):
    return (f'<svg class="a" style="left:0;top:0" width="{W}" height="{HT}" viewBox="0 0 {W} {HT}"><defs><linearGradient id="fw" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BRONZE}" stop-opacity="0"/><stop offset="1" stop-color="{BEGE}"/></linearGradient></defs>'
            + "".join(burst(*s) for s in spec) + "".join(f'<circle cx="{random.Random(k).randint(80,1000)}" cy="{random.Random(k+99).randint(120,700)}" r="{random.Random(k+7).uniform(1,2.4):.1f}" fill="{CREME}" opacity=".7"/>' for k in range(40)) + '</svg>')
def photo(src, css): return f'<div class="a" style="{css};background:url(file://{src}) center/cover"></div>'
def btn(t, txt, dark_on=False): return f'<span style="display:inline-block;border:1.5px solid {t["ac"]};color:{t["fg"]};border-radius:999px;padding:16px 34px;font:400 19px J;letter-spacing:.3em;text-transform:uppercase">{txt}</span>'

L, D = LIGHT, DARK
# Nº01 · Dezembro chegou · claro · LOGO COMPLETA como protagonista
page(1, "dezembro-chegou", L, f'''
<img class="a" src="{M("logo-metalica")}" style="left:50%;transform:translateX(-50%);top:150px;width:470px">
<div class="a" style="left:0;right:0;top:520px;text-align:center"><div class="hl" style="font-size:132px;color:{L["fg"]}">Dezembro <i style="color:{L["ac"]}">chegou</i></div>
{rule(L, "margin:40px auto")}<p class="tx" style="color:{L["soft"]};max-width:640px;margin:0 auto">O mês dos presentes, das festas e dos novos começos. E de um canto bonito para se arrumar.</p></div>
{photo(f"{FOT}/foto-nogueira.jpg", "left:330px;top:960px;width:420px;height:400px;border-radius:210px 210px 0 0")}''',
     "Dezembro chegou", cap("Dezembro chegou ✨", "O mês dos presentes, das festas e dos novos começos. E de um canto bonito para se arrumar.", "Acompanhe a nossa série de dezembro por aqui 🤎"), "01/12")
# Nº02 · O presente que ela vai usar todos os dias · escuro · SÓ O SÍMBOLO
page(2, "presente-todos-os-dias", D, f'''
{photo(f"{CLI}/lisa-inteira.jpg", "inset:0 0 auto 0;height:860px")}<div class="a" style="inset:0 0 auto 0;height:860px;background:linear-gradient(rgba(43,33,24,.15),rgba(43,33,24,.35) 55%,{CAFE})"></div>
<div class="a" style="left:72px;right:72px;top:820px"><div class="hl" style="font-size:104px;color:{D["fg"]}">O presente que ela vai usar <i style="color:{D["ac"]}">todos os dias</i></div>
{rule(D, "margin:36px 0")}<p class="tx" style="color:{D["soft"]};max-width:620px">Penteadeira LISA, com espelho de LED e gavetas dos dois lados.</p></div>
<img class="a" src="{M("monograma-metalico-claro")}" style="right:72px;bottom:60px;width:120px;z-index:31">{handle(D)}''',
     "O presente que ela vai usar todos os dias", cap("O presente que ela vai usar todos os dias 🎁", "Penteadeira LISA, com espelho de LED e gavetas dos dois lados.", "Fale com a gente no direct para ver modelos e prazos 💬"), "05/12")
# Nº03 · Entre em contato · claro · AVATAR REDONDO (como perfil)
page(3, "entre-em-contato", L, f'''
<div class="a" style="left:72px;top:170px;width:460px"><div class="hl" style="font-size:128px;color:{L["fg"]}">Entre em <i style="color:{L["ac"]}">contato</i></div>
{rule(L, "margin:40px 0")}<p class="tx" style="color:{L["soft"]}">Quer uma penteadeira assim no seu quarto? A gente tira todas as dúvidas sobre modelos, medidas e entrega.</p></div>
<div class="a" style="left:560px;top:190px;width:430px;height:600px;background:#fff;padding:20px 20px 90px;transform:rotate(3deg);box-shadow:0 30px 60px -24px rgba(43,33,24,.5)"><div style="width:100%;height:100%;background:url(file://{CLI}/mi-led-frente.jpg) center/cover"></div>
<div class="a lb" style="left:0;right:0;bottom:34px;text-align:center;color:{CARA};letter-spacing:.3em">Mi de LED</div></div>
<div class="a" style="left:72px;right:72px;top:980px;display:flex;align-items:center;gap:30px;padding:34px 0;border-top:1.5px solid {L["line"]};border-bottom:1.5px solid {L["line"]}">
<img src="{M("avatar-cafe")}" style="width:120px"><div style="flex:1"><div style="font:500 30px J;color:{CAFE}">penteadeirascoutinho</div><div style="font:300 24px J;color:{CHOC};margin-top:4px">Penteadeiras · atendimento pelo direct</div></div>{btn(L, "Chamar")}</div>''',
     "Entre em contato", cap("Entre em contato 💬", "Quer uma penteadeira assim no seu quarto? Chama a gente no direct e tire todas as dúvidas sobre modelos, medidas e entrega."), "08/12")
# Nº04 · Para chegar antes do Natal · escuro · SÍMBOLO GIGANTE COMO MARCA D'ÁGUA + NOME
steps = [("Escolha o modelo", "LISA, Mi de LED ou outro do nosso catálogo."), ("Mande as medidas", "Largura da parede e distância até a tomada."), ("Confira o prazo", "A gente confirma a entrega para a sua região.")]
page(4, "antes-do-natal", D, f'''
<img class="a" src="{M("monograma-bege-dourado")}" style="left:430px;top:820px;width:1100px;opacity:.07">
<div class="a" style="left:72px;right:72px;top:170px"><div class="hl" style="font-size:118px;color:{D["fg"]}">Para chegar <i style="color:{D["ac"]}">antes</i> do Natal</div>{rule(D, "margin:40px 0 20px")}</div>
<div class="a" style="left:72px;right:72px;top:560px">{"".join(f'<div style="display:flex;gap:40px;padding:34px 0;border-top:1.5px solid {D["line"]}"><span class="hl" style="font-size:84px;font-style:italic;color:{BRONZE};width:70px">{i+1}</span><div><div style="font:400 34px J;color:{CREME}">{a}</div><div class="tx" style="color:{D["soft"]};font-size:26px;margin-top:6px">{b}</div></div></div>' for i, (a, b) in enumerate(steps))}</div>
<img class="a" src="{M("nome-creme")}" style="left:72px;bottom:62px;width:270px;z-index:31">''',
     "Para chegar antes do Natal", cap("Quer a sua penteadeira antes do Natal? 🎄", "1. Escolha o modelo\n2. Mande as medidas do seu espaço\n3. Confira o prazo para a sua região", "Quanto antes, melhor 💬"), "10/12")
# Nº05 · Presente para quem você ama · claro · SELO CARIMBADO sobre a foto
quem = [("Para a mãe", "que merece um canto só dela"), ("Para a filha", "que sonha com um quarto de princesa"), ("Para você", "que merece começar o dia diante de um espelho bonito")]
page(5, "presente-para-quem-ama", L, f'''
{photo(f"{CLI}/quarto-princesa.jpg", "left:72px;top:150px;width:440px;height:640px;border-radius:220px 220px 0 0")}
<img class="a" src="{M("selo-circular-creme")}" style="left:400px;top:650px;width:220px;transform:rotate(-12deg);filter:drop-shadow(0 10px 18px rgba(43,33,24,.3))">
<div class="a" style="left:580px;right:72px;top:190px"><div class="hl" style="font-size:104px;color:{L["fg"]}">Presente para quem você <i style="color:{L["ac"]}">ama</i></div></div>
<div class="a" style="left:72px;right:72px;top:900px">{"".join(f'<div style="display:flex;align-items:baseline;gap:28px;padding:22px 0;border-top:1.5px solid {L["line"]}"><span class="hl" style="font-size:44px;font-style:italic;color:{CARA};width:230px">{a}</span><span class="tx" style="color:{L["soft"]};font-size:27px">{b}</span></div>' for a, b in quem)}</div>{handle(L, "right")}''',
     "Presente para quem você ama", cap("Presente para quem você ama 🎁", "Para a mãe que merece um canto só dela.\nPara a filha que sonha com um quarto de princesa.\nPara você, que merece começar o dia diante de um espelho bonito.", "Fale com a gente no direct 💬"), "12/12")
# Nº06 · O Natal está chegando · escuro · bolinhas vetoriais + LOGO COMPLETA CLARA
bb = "".join([bauble(250, 0, 74, 160, 0, "a"), bauble(430, 0, 52, 330, 2, "a"), bauble(620, 0, 96, 90, 1, "a"), bauble(820, 0, 60, 260, 0, "a"), bauble(150, 0, 40, 420, 1, "a")])
page(6, "natal-chegando", D, f'''<svg class="a" style="left:0;top:0" width="{W}" height="660" viewBox="0 0 {W} 660">{bb}</svg>
<div class="a" style="left:0;right:0;top:600px;text-align:center"><div class="hl" style="font-size:128px;color:{D["fg"]}">O Natal está<br><i style="color:{D["ac"]}">chegando</i></div>
{rule(D, "margin:40px auto")}<p class="tx" style="color:{D["soft"]};max-width:640px;margin:0 auto">Garanta a sua penteadeira a tempo das festas. Fale com a gente no direct.</p></div>
<img class="a" src="{M("logo-metalica-clara")}" style="left:50%;transform:translateX(-50%);bottom:96px;width:260px">''',
     "O Natal está chegando", cap("O Natal está chegando 🎄", "Garanta a sua penteadeira a tempo das festas. Fale com a gente no direct e confira modelos e prazos 💬"), "15/12")
# Nº07 · A make de festa começa aqui · claro · SÍMBOLO PEQUENO
page(7, "make-de-festa", L, f'''
{photo(f"{FOT}/foto-camarim.jpg", "left:72px;right:72px;top:130px;height:760px")}
<div class="a" style="left:72px;right:72px;top:950px"><div class="hl" style="font-size:108px;color:{L["fg"]}">A make de <i style="color:{L["ac"]}">festa</i> começa aqui</div>
{rule(L, "margin:32px 0")}<p class="tx" style="color:{L["soft"]};max-width:700px">Espelho com luz para acertar a base, o contorno e o brilho das noites de dezembro.</p></div>
<img class="a" src="{M("monograma-metalico")}" style="right:72px;bottom:62px;width:110px;z-index:31">{handle(L)}''',
     "A make de festa começa aqui", cap("A make de festa começa aqui ✨", "Espelho com luz para acertar a base, o contorno e o brilho das noites de dezembro.", "Qual vai ser a sua make de Natal? Conta aqui 👇"), "19/12")
# Nº08 · Faltam 3 dias · escuro · SELO VAZADO
page(8, "faltam-3-dias", D, f'''
<div class="a hl" style="left:0;right:0;top:120px;text-align:center;font-size:860px;line-height:1;font-style:italic;background:linear-gradient(160deg,{BEGE},{BRONZE} 45%,{CARA});-webkit-background-clip:text;color:transparent">3</div>
<div class="a" style="left:0;right:0;top:1010px;text-align:center"><div class="hl" style="font-size:96px;color:{D["fg"]}">dias para o <i style="color:{D["ac"]}">Natal</i></div>
<p class="tx" style="color:{D["soft"]};margin-top:24px">Já escolheu o seu canto preferido da casa?</p></div>
<img class="a" src="{M("selo-bronze")}" style="right:72px;bottom:56px;width:130px;z-index:31">{handle(D)}''',
     "Faltam 3 dias para o Natal", cap("Faltam 3 dias para o Natal 🎄", "Já escolheu o seu canto preferido da casa?", "💬 Chama no direct."), "22/12")
# Nº09 · Feliz Natal · claro · bolinhas sobre creme + LOGO COMPLETA METÁLICA
bb2 = "".join([bauble(300, 0, 90, 120, 1, "c"), bauble(520, 0, 64, 300, 0, "c"), bauble(720, 0, 110, 60, 2, "c"), bauble(900, 0, 50, 360, 1, "c")])
page(9, "feliz-natal", L, f'''<svg class="a" style="left:0;top:0" width="{W}" height="720" viewBox="0 0 {W} 720">{bb2}</svg>
<div class="a" style="left:0;right:0;top:720px;text-align:center"><div class="hl" style="font-size:168px;color:{L["fg"]}">Feliz <i style="color:{L["ac"]}">Natal</i></div>
{rule(L, "margin:40px auto")}<p class="tx" style="color:{L["soft"]};max-width:640px;margin:0 auto">Que a sua noite seja leve, bonita e cheia de afeto.</p></div>
<img class="a" src="{M("logo-metalica")}" style="left:50%;transform:translateX(-50%);bottom:110px;width:300px">''',
     "Feliz Natal", cap("Feliz Natal 🎄", "Que a sua noite seja leve, bonita e cheia de afeto.", "Com carinho, Penteadeiras Coutinho 🤎"), "24/12")
# Nº10 · Ano novo, quarto novo · escuro · fogos + SÍMBOLO CLARO
page(10, "ano-novo-quarto-novo", D, f'''{fireworks([(840, 300, 190, 54, 2), (640, 560, 100, 34, 3), (960, 620, 80, 28, 4)])}
{photo(f"{CLI}/led-cadeira-branca.jpg", "left:300px;top:640px;width:480px;height:560px;border-radius:240px 240px 0 0")}
<div class="a" style="left:72px;top:170px;width:470px"><div class="hl" style="font-size:118px;color:{D["fg"]}">Ano novo, <i style="color:{D["ac"]}">quarto novo</i></div>{rule(D, "margin:36px 0")}</div>
<div class="a" style="left:0;right:0;top:1230px;text-align:center"><p class="tx" style="color:{D["soft"]}">Comece 2027 com um canto só seu.</p></div>
<img class="a" src="{M("monograma-metalico-claro")}" style="right:72px;bottom:62px;width:110px;z-index:31">{handle(D)}''',
     "Ano novo, quarto novo", cap("Ano novo, quarto novo 🥂", "Comece 2027 com um canto só seu, bonito e organizado.", "Fale com a gente no direct 💬"), "27/12")
# Nº11 · Metas para 2027 · claro · SÓ O NOME
metas = ["Ter um canto só meu", "Organizar a maquiagem de vez", "Começar o dia com mais calma", "Me arrumar com a luz certa"]
ck = '<svg width="34" height="34" viewBox="0 0 34 34"><circle cx="17" cy="17" r="15.5" fill="none" stroke="#B58B56" stroke-width="1.6"/><path d="M10 17.5l5 5 10-11" fill="none" stroke="#89613A" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
page(11, "metas-2027", L, f'''
<div class="a" style="left:72px;right:72px;top:170px"><div class="hl" style="font-size:150px;color:{L["fg"]}">Metas para <i style="color:{L["ac"]}">2027</i></div>{rule(L, "margin:44px 0")}</div>
<div class="a" style="left:72px;right:72px;top:560px;background:{PAPEL};padding:30px 48px;box-shadow:0 30px 60px -30px rgba(43,33,24,.35)">{"".join(f'<div style="display:flex;align-items:center;gap:30px;padding:30px 0;{"border-top:1.5px solid " + L["line"] if i else ""}">{ck}<span style="font:300 34px J;color:{CAFE}">{m}</span></div>' for i, m in enumerate(metas))}</div>
<p class="a tx" style="left:72px;top:1150px;color:{L["soft"]}">Qual dessas é a sua? Conta nos comentários.</p>
<img class="a" src="{M("nome-cafe")}" style="left:50%;transform:translateX(-50%);bottom:64px;width:300px;z-index:31">''',
     "Metas para 2027", cap("Metas para 2027 ✅", "✔️ Ter um canto só meu\n✔️ Organizar a maquiagem de vez\n✔️ Começar o dia com mais calma\n✔️ Me arrumar com a luz certa", "Qual dessas é a sua? Conta aqui 👇"), "29/12")
# Nº12 · Feliz 2027 · escuro · fogos + SELO CIRCULAR
page(12, "feliz-2027", D, f'''{fireworks([(540, 360, 260, 64, 7), (200, 200, 120, 34, 8), (880, 520, 140, 40, 9)])}
<div class="a" style="left:0;right:0;top:640px;text-align:center"><div class="hl" style="font-size:190px;color:{D["fg"]}">Feliz <i style="color:{D["ac"]}">2027</i></div>
<p class="tx" style="color:{D["soft"]};margin-top:30px">Que o novo ano traga muitos começos bonitos diante do espelho.</p></div>
<img class="a" src="{M("selo-circular-cafe")}" style="left:50%;transform:translateX(-50%);bottom:90px;width:250px">''',
     "Feliz 2027", cap("Feliz 2027 ✨🎆", "Que o novo ano traga muitos começos bonitos diante do espelho.", "Obrigada por estar com a gente!"), "31/12")
json.dump(jobs, open(f"{H}/jobs_col.json", "w")); json.dump(POSTS, open(f"{H}/colecao.json", "w"), ensure_ascii=False); print(len(jobs))
