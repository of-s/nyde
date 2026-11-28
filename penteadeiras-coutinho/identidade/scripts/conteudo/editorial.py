"""Posts em estilo revista (polaroid, celular, player, colagem…) com fotos reais da Penteadeiras Coutinho."""
import json, os
from textos import IG, TAGS, CTA, cap
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); FOT = f"{R}/identidade/fotos/cliente"; MAR = f"{R}/marca"; OUT = f"{H}/html_ed"; os.makedirs(OUT, exist_ok=True)
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
P = "penteadeiras-coutinho"
F = lambda n: f"file://{FOT}/{n}.jpg"
MONO = lambda d=False: f"file://{MAR}/{P}-monograma-{'metalico-claro' if d else 'metalico'}.svg"
CSS = f"""@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant.ttf)}}@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant-Italic.ttf);font-style:italic}}
@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}@font-face{{font-family:S;src:url(file://{FONTS}/Pinyon.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:J;font-weight:300;-webkit-font-smoothing:antialiased}}
.a{{position:absolute}}.t{{font-family:C;font-weight:400;line-height:1}}.t i{{font-style:italic}}.s{{font-family:S;font-weight:400;line-height:1}}
.eyb{{font:400 22px J;letter-spacing:.42em;text-transform:uppercase}}.h{{font:400 18px J;letter-spacing:.32em;text-transform:uppercase}}
.pol{{background:#fff;padding:26px 26px 110px;box-shadow:0 30px 60px -20px rgba(30,20,12,.45)}}.pol .im{{width:100%;height:100%;background-size:cover;background-position:center}}
.tape{{position:absolute;width:190px;height:54px;background:rgba(216,185,138,.72);box-shadow:0 2px 6px rgba(0,0,0,.08)}}
.pill{{display:inline-block;border-radius:999px;padding:12px 26px;font:400 24px J;letter-spacing:.06em}}
.grain:after{{content:"";position:absolute;inset:0;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .5 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>");opacity:.07;mix-blend-mode:multiply;pointer-events:none}}"""
jobs = []; POSTS = []
def page(id, bg, body, n, c):
    name = f"{P}-editorial-{len(POSTS)+1:02d}-{id}"
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body class="grain" style="background:{bg}">{body}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": 1080, "h": 1350}); POSTS.append(dict(f=f"{name}.jpg", n=n, cap=c))
handle = lambda c, y=60: f'<div class="h a" style="left:0;right:0;bottom:{y}px;text-align:center;color:{c}">{IG}</div>'
check = '<svg width="30" height="30" viewBox="0 0 30 30"><circle cx="15" cy="15" r="14" fill="none" stroke="{c}" stroke-width="2"/><path d="M8 15.5l5 5 9-10" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# 1 polaroid com fita
page("lisa-polaroid", CREME, f'''<div class="a t" style="left:80px;top:90px;font-size:110px;color:{CAFE}">Penteadeira</div>
<div class="a s" style="left:470px;top:150px;font-size:190px;color:{BRONZE};transform:rotate(-6deg)">Lisa</div>
<div class="a pol" style="left:150px;top:400px;width:780px;height:760px;transform:rotate(-3deg)"><div class="im" style="background-image:url({F('lisa-inteira')})"></div>
<div class="a" style="left:0;right:0;bottom:34px;text-align:center;font:400 24px J;letter-spacing:.3em;color:{CARA}">LED · GAVETAS · TAMPO DE VIDRO</div></div>
<div class="tape" style="left:460px;top:375px;transform:rotate(4deg)"></div>{handle(CARA, 54)}''', "Penteadeira LISA",
     cap("Penteadeira LISA 💜", "Espelho com LED, tampo de vidro e gavetas dos dois lados. Feita para quem quer um canto da beleza completo.", CTA))
# 2 celular com notificação
page("mi-celular", CHOC, f'''<div class="a" style="left:80px;top:110px;width:500px"><p class="eyb" style="color:{BEGE}">novidade</p><div class="t" style="font-size:92px;color:{CREME};margin-top:26px">Penteadeira <i>Mi</i> de LED</div>
<div style="margin-top:300px;display:flex;flex-direction:column;gap:16px;align-items:flex-start">{"".join(f'<span class="pill" style="background:{BEGE};color:{CAFE}">{t}</span>' for t in ["Espelho com LED", "Tampo de vidro", "Gavetas amplas"])}</div></div>
<div class="a" style="left:600px;top:250px;width:400px;height:820px;border-radius:64px;background:#120c08;padding:16px;transform:rotate(5deg);box-shadow:0 40px 80px -20px rgba(0,0,0,.6)"><div style="width:100%;height:100%;border-radius:50px;background:url({F('mi-led')}) center/cover"></div><div class="a" style="left:50%;top:30px;transform:translateX(-50%);width:110px;height:30px;border-radius:20px;background:#120c08"></div></div>
<div class="a" style="left:430px;top:420px;width:400px;background:rgba(251,246,238,.96);border-radius:26px;padding:20px 24px;display:flex;gap:16px;align-items:center;box-shadow:0 20px 40px -12px rgba(0,0,0,.4)"><img src="{MONO()}" style="width:70px"><div><div style="font:500 22px J;color:{CAFE}">Penteadeiras Coutinho</div><div style="font:300 22px J;color:{CHOC}">A sua penteadeira chegou</div></div></div>{handle(BEGE)}''',
     "Penteadeira Mi de LED", cap("Penteadeira Mi de LED ✨", "Espelho com LED, tampo de vidro e gavetas amplas para deixar tudo no lugar.", CTA))
# 3 player de música
page("player", CAFE, f'''<div class="a" style="inset:0;background:url({F('lisa-bancada')}) center/cover"></div><div class="a" style="inset:0;background:rgba(30,20,14,.45)"></div>
<div class="a" style="left:130px;right:130px;top:360px;background:rgba(43,33,24,.82);border-radius:40px;padding:46px 50px;color:{CREME};backdrop-filter:blur(6px)">
<div style="display:flex;gap:30px;align-items:center"><div style="width:170px;height:170px;border-radius:18px;background:url({F('lisa-inteira')}) center/cover"></div><div><div style="font:400 20px J;letter-spacing:.3em;color:{BEGE}">TOCANDO AGORA</div><div class="t" style="font-size:64px;margin-top:12px">O seu <i>sonho</i> de penteadeira</div></div></div>
<div style="height:4px;background:rgba(243,232,211,.25);border-radius:4px;margin:44px 0 12px"><div style="width:62%;height:100%;background:{BEGE};border-radius:4px"></div></div>
<div style="display:flex;justify-content:space-between;font:300 20px J;color:{BEGE}"><span>2:26</span><span>Penteadeiras Coutinho</span><span>3:58</span></div>
<svg viewBox="0 0 400 80" style="display:block;width:340px;margin:30px auto 0"><path d="M60 40l40-24v48zM100 40l40-24v48" fill="{CREME}"/><circle cx="200" cy="40" r="38" fill="{CREME}"/><rect x="186" y="24" width="9" height="32" fill="{CAFE}"/><rect x="205" y="24" width="9" height="32" fill="{CAFE}"/><path d="M300 16l40 24-40 24zM260 16l40 24-40 24" fill="{CREME}"/></svg></div>{handle(CREME)}''',
     "Tocando agora", cap("Tocando agora: o seu sonho de penteadeira 🎶", "Qual música você coloca para se arrumar? Conta aqui 👇", CTA))
# 4 palavra repetida
rep = "".join(f'<div class="t" style="font-size:186px;letter-spacing:-.01em;color:{CARA if i in (0,6) else "transparent"};-webkit-text-stroke:{"0" if i in (0,6) else "1.6px "+CARA};line-height:.94;white-space:nowrap">PENTEADEIRA</div>' for i in range(7))
page("repetido", CREME, f'''<div class="a" style="left:-40px;top:20px">{rep}</div><div class="a" style="left:270px;top:330px;width:540px;height:680px;background:url({F('mi-led-gavetas')}) center/cover;box-shadow:0 30px 60px -20px rgba(30,20,12,.5)"></div>{handle(CARA, 40)}''',
     "Penteadeira, penteadeira, penteadeira", cap("Aquela peça que você não para de pensar 🤍", "Penteadeira com espelho de LED, tampo de vidro e muitas gavetas.", CTA))
# 5 qual você prefere
page("qual-prefere", CARA, f'''<div class="a" style="left:0;right:0;top:110px;text-align:center"><div class="t" style="font-size:96px;color:{CREME}">Qual você <i>prefere</i>?</div></div>
<div class="a pol" style="left:70px;top:390px;width:440px;height:600px;transform:rotate(-6deg)"><div class="im" style="background-image:url({F('lisa-inteira')});background-position:40% center"></div><div class="a s" style="left:0;right:0;bottom:22px;text-align:center;font-size:62px;color:{CHOC}">Lisa</div></div>
<div class="a pol" style="left:570px;top:420px;width:440px;height:600px;transform:rotate(5deg)"><div class="im" style="background-image:url({F('mi-led')})"></div><div class="a s" style="left:0;right:0;bottom:22px;text-align:center;font-size:62px;color:{CHOC}">Mi de LED</div></div>
<div class="tape" style="left:200px;top:372px;transform:rotate(-10deg)"></div><div class="tape" style="left:700px;top:398px;transform:rotate(8deg)"></div>
<div class="a" style="left:0;right:0;bottom:120px;text-align:center"><span class="pill" style="background:{CREME};color:{CAFE}">Comenta 1 ou 2</span></div>{handle(CREME, 54)}''',
     "Qual você prefere?", cap("Qual você prefere? 👀", "1. Penteadeira LISA\n2. Penteadeira Mi de LED", "Comenta aqui o número da sua preferida 👇"))
# 6 checklist sobre foto
items = ["Espelho com LED", "Tampo de vidro", "Gavetas amplas", "Rodízios para mudar de lugar"]
page("detalhes", PAPEL, f'''<div class="a" style="inset:0 0 auto;height:860px;background:url({F('led-cadeira-branca')}) center 35%/cover"></div>
<div class="a" style="left:80px;right:80px;top:640px;background:{PAPEL};border-radius:30px;padding:50px 56px;box-shadow:0 30px 60px -20px rgba(30,20,12,.35)">
<p class="eyb" style="color:{CARA}">checklist</p><div class="t" style="font-size:78px;color:{CAFE};margin:14px 0 26px">Detalhes que fazem <i>diferença</i></div>
{"".join(f'<div style="display:flex;gap:20px;align-items:center;padding:13px 0;font:300 30px J;color:{CHOC}">{check.format(c=BRONZE)}{t}</div>' for t in items)}</div>{handle(CARA, 30)}''',
     "Detalhes que fazem diferença", cap("Detalhes que fazem diferença ✔️", "\n".join("✔️ " + t for t in items), CTA))
# 7 encomendas de natal (cartão sobre palavra gigante)
page("encomendas", CAFE, f'''<div class="a t" style="left:-30px;top:120px;font-size:430px;line-height:.86;color:{CHOC};white-space:nowrap">NA<br>TAL</div>
<div class="a" style="left:190px;top:330px;width:700px;background:{CREME};padding:56px 60px;box-shadow:0 40px 80px -20px rgba(0,0,0,.6)">
<div style="text-align:center;font:400 22px J;letter-spacing:.35em;color:{CARA}">ENCOMENDAS DE NATAL</div><div class="t" style="text-align:center;font-size:80px;color:{CAFE};margin:18px 0 34px">Como <i>funciona</i></div>
{"".join(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:20px 0;border-top:1.5px solid {BEGE};font:300 29px J;color:{CHOC}"><span>{a}</span><span style="font:400 22px J;letter-spacing:.2em;color:{CARA}">{b}</span></div>' for a, b in [("Escolha o modelo", "01"), ("Mande as medidas", "02"), ("Confira o prazo", "03"), ("Receba em casa", "04")])}
<div style="text-align:center;margin-top:34px"><span class="pill" style="background:{CAFE};color:{CREME}">Chama no direct</span></div></div>{handle(BEGE)}''',
     "Encomendas de Natal", cap("Encomendas de Natal 🎄", "1. Escolha o modelo\n2. Mande as medidas do seu espaço\n3. Confira o prazo para a sua região\n4. Receba em casa", "Quanto antes, melhor 💬"))
# 8 aspas
page("aspas", CHOC, f'''<div class="a t" style="left:80px;top:40px;font-size:400px;color:{BRONZE};line-height:1">“</div>
<div class="a t" style="left:90px;top:330px;width:560px;font-size:96px;color:{CREME}">Impossível não se <i>apaixonar</i>.</div>
<div class="a" style="left:90px;top:760px;width:80px;height:2px;background:{BEGE}"></div><div class="a" style="left:90px;top:790px;font:400 22px J;letter-spacing:.3em;color:{BEGE}">PENTEADEIRA MI DE LED</div>
<div class="a" style="right:0;bottom:0;width:440px;height:780px;border-radius:220px 0 0 0;background:url({F('mi-led-frente')}) 30% center/cover"></div><img class="a" src="{MONO(True)}" style="left:90px;bottom:80px;width:110px">''',
     "Impossível não se apaixonar", cap("Impossível não se apaixonar 💖", "Penteadeira Mi de LED: espelho iluminado, gavetas e tampo de vidro.", CTA))
# 9 conversa no direct
page("direct", CAFE, f'''<div class="a" style="inset:0;background:url({F('mi-led')}) center/cover"></div><div class="a" style="inset:0;background:linear-gradient(rgba(30,20,14,.15),rgba(30,20,14,.65))"></div>
<div class="a" style="left:80px;top:760px;max-width:620px;background:#fff;color:{CAFE};border-radius:36px 36px 36px 8px;padding:26px 34px;font:400 34px J;box-shadow:0 20px 40px -10px rgba(0,0,0,.4)">Qual o valor dessa?</div>
<div class="a" style="right:80px;top:900px;max-width:700px;background:{BRONZE};color:{CAFE};border-radius:36px 36px 8px 36px;padding:26px 34px;font:400 34px/1.35 J;box-shadow:0 20px 40px -10px rgba(0,0,0,.4)">Chama no direct que a gente te passa tudo!</div>
<div class="a" style="left:80px;top:110px"><span class="pill" style="background:{CAFE};color:{BEGE};font-size:20px;letter-spacing:.3em;padding:14px 28px">A PERGUNTA MAIS FEITA</span></div>{handle(CREME)}''',
     "Qual o valor dessa?", cap("Qual o valor dessa? 😍", "Essa é a pergunta que mais chega por aqui! Os valores mudam com o modelo e as medidas, então chama no direct que a gente te passa tudo.", "💬 Respondemos rapidinho."))
# 10 papel rasgado
import random; random.seed(3); pts = " ".join(f"{x},{40+random.randint(-22,22)}" for x in range(0, 1101, 30))
page("sonho-de-princesa", PAPEL, f'''<div class="a" style="inset:0 0 auto;height:820px;background:url({F('quarto-princesa')}) center/cover"></div>
<svg class="a" style="left:0;top:760px" width="1080" height="120" viewBox="0 0 1080 120"><polygon points="0,120 {pts} 1080,120" fill="{PAPEL}"/></svg>
<div class="a" style="left:90px;right:90px;top:850px"><div class="s" style="font-size:72px;color:{BRONZE}">Fábrica de sonhos</div><div class="t" style="font-size:88px;color:{CAFE};margin-top:14px">Vem realizar o seu sonho de <i>princesa</i></div></div>{handle(CARA, 50)}''',
     "Vem realizar o seu sonho", cap("Vem realizar com a gente o seu sonho de princesa 👸🏻", "Cada penteadeira é pensada para virar o canto preferido do quarto.", CTA))
# 11 texto em arco
page("arco", CAFE, f'''<div class="a" style="inset:0;background:url({F('lisa-prateleira')}) center/cover"></div><div class="a" style="inset:0;background:rgba(30,20,14,.55)"></div>
<svg class="a" style="left:140px;top:170px" width="800" height="800" viewBox="0 0 800 800"><defs><path id="c" d="M400 400m-320 0a320 320 0 1 1 640 0"/></defs><text font-family="J" font-size="34" letter-spacing="15" fill="{CREME}"><textPath href="#c" startOffset="50%" text-anchor="middle">ELEGÂNCIA DIANTE DO ESPELHO</textPath></text></svg>
<div class="a" style="left:0;right:0;top:600px;text-align:center"><div class="t" style="font-size:104px;color:{CREME}">Cada detalhe<br><i>no lugar</i></div></div><img class="a" src="{MONO(True)}" style="left:50%;transform:translateX(-50%);bottom:110px;width:150px">''',
     "Cada detalhe no lugar", cap("Cada detalhe no lugar ✨", "Prateleiras para perfumes e batons, espelho iluminado e bancada livre para o seu ritual.", CTA))
# 12 nossos modelos (estilo lista de preço, sem preço)
mods = [("LISA", "Espelho com LED e gavetas dos dois lados"), ("MI DE LED", "Espelho com LED, tampo de vidro e gavetas"), ("OUTRO MODELO?", "Conta o que você procura no direct")]
page("modelos", CAFE, f'''<div class="a" style="left:80px;top:110px"><p class="eyb" style="color:{BEGE}">catálogo</p><div class="t" style="font-size:120px;color:{CREME};margin-top:20px">Nossos <i>modelos</i></div></div>
<div class="a" style="left:80px;right:80px;top:470px">{"".join(f'<div style="border:1.5px solid {BRONZE};padding:36px 40px;margin-bottom:26px;position:relative"><span class="pill" style="position:absolute;top:-26px;right:30px;background:{BEGE};color:{CAFE};font-size:20px;padding:10px 22px">{"modelo " + str(i+1).zfill(2) if i<2 else "sob consulta"}</span><div style="font:500 40px J;letter-spacing:.18em;color:{CREME}">{a}</div><div style="font:300 28px J;color:{BEGE};margin-top:10px">{b}</div></div>' for i, (a, b) in enumerate(mods))}
<div style="font:400 22px J;letter-spacing:.25em;color:{BEGE};margin-top:12px">VALORES E MEDIDAS NO DIRECT</div></div>''',
     "Nossos modelos", cap("Nossos modelos ✨", "LISA: espelho com LED e gavetas dos dois lados\nMi de LED: espelho com LED, tampo de vidro e gavetas", "Procurando outro modelo? Conta pra gente no direct 💬"))
# 13 lembretes com botões
def tog(on): return f'<span style="display:inline-flex;align-items:center;gap:10px;font:400 22px J;color:{CARA}">{"on" if on else "off"}<span style="width:76px;height:40px;border-radius:20px;border:2px solid {CHOC};position:relative;background:{BEGE if on else "transparent"}"><span style="position:absolute;top:4px;{"right" if on else "left"}:4px;width:28px;height:28px;border-radius:50%;background:{CHOC}"></span></span></span>'
lem = [("Organizar a bancada", 1), ("Limpar o espelho", 1), ("Perfumes na bandeja", 1), ("Maquiagem espalhada", 0)]
page("lembretes", BEGE, f'''<div class="a" style="left:120px;right:120px;top:300px;background:{PAPEL};border-radius:30px;padding:54px 56px;box-shadow:0 30px 60px -20px rgba(30,20,12,.35)">
<div style="text-align:center;font:400 24px J;letter-spacing:.35em;color:{CARA}">LEMBRETES DA SEMANA</div><div style="height:1.5px;background:{BEGE};margin:30px 0 10px"></div>
{"".join(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:24px 0;border-bottom:1.5px solid {CREME};font:300 32px J;color:{CAFE}"><span>{a}</span>{tog(b)}</div>' for a, b in lem)}</div>
<div class="a t" style="left:0;right:0;top:120px;text-align:center;font-size:86px;color:{CAFE}">Penteadeira <i>em dia</i></div><img class="a" src="{MONO()}" style="left:50%;transform:translateX(-50%);bottom:110px;width:130px">''',
     "Lembretes da semana", cap("Lembretes da semana ✅", "✔️ Organizar a bancada\n✔️ Limpar o espelho\n✔️ Perfumes na bandeja\n❌ Maquiagem espalhada", "Salva para não esquecer 📌"))
# 14 site / link na bio
page("link-na-bio", CHOC, f'''<div class="a" style="left:0;right:0;top:110px;text-align:center"><p class="eyb" style="color:{BEGE}">catálogo completo</p><div class="t" style="font-size:96px;color:{CREME};margin-top:20px">Veja todos os <i>modelos</i></div></div>
<div class="a" style="left:110px;top:440px;width:700px;height:460px;background:#120c08;border-radius:24px 24px 0 0;padding:20px"><div style="width:100%;height:100%;background:url({F('mi-led-gavetas')}) center/cover;border-radius:8px"></div></div><div class="a" style="left:60px;top:900px;width:800px;height:34px;background:#3a2c20;border-radius:0 0 30px 30px"></div>
<div class="a" style="left:720px;top:560px;width:250px;height:500px;border-radius:40px;background:#120c08;padding:12px;box-shadow:0 30px 60px -20px rgba(0,0,0,.6)"><div style="width:100%;height:100%;border-radius:30px;background:url({F('lisa-inteira')}) 30% center/cover"></div></div>
<div class="a" style="left:0;right:0;top:1090px;text-align:center"><span class="pill" style="background:{CREME};color:{CAFE};font-size:28px;padding:16px 40px;letter-spacing:.2em">LINK NA BIO</span></div>{handle(BEGE, 54)}''',
     "Veja todos os modelos", cap("Veja todos os modelos 💻", "O catálogo completo está no link da bio.", CTA))
# 15 colagem fábrica de sonhos
page("colagem", CREME, f'''<div class="a" style="left:80px;top:90px"><div class="t" style="font-size:118px;color:{CAFE}">Fábrica de</div><div class="s" style="font-size:180px;color:{BRONZE};margin:-30px 0 0 230px">sonhos</div></div>
<div class="a pol" style="left:70px;top:520px;width:430px;height:560px;padding:20px 20px 80px;transform:rotate(-7deg)"><div class="im" style="background-image:url({F('banqueta-rosa')})"></div></div>
<div class="a pol" style="left:560px;top:470px;width:440px;height:560px;padding:20px 20px 80px;transform:rotate(6deg)"><div class="im" style="background-image:url({F('lisa-bancada')})"></div></div>
<div class="a pol" style="left:320px;top:720px;width:440px;height:500px;padding:20px 20px 80px;transform:rotate(-1deg)"><div class="im" style="background-image:url({F('gaveta-organizada')})"></div></div>
<div class="tape" style="left:200px;top:500px;transform:rotate(-14deg)"></div><div class="tape" style="left:720px;top:452px;transform:rotate(10deg)"></div><div class="tape" style="left:450px;top:700px;transform:rotate(2deg)"></div>{handle(CARA, 40)}''',
     "Fábrica de sonhos", cap("Fábrica de sonhos 🤍", "Cada penteadeira que sai daqui vira o canto preferido de alguém.", CTA))
# 16 isso ou aquilo
pares = [("Luz fria", "Luz quente"), ("Gaveta", "Prateleira"), ("Banqueta", "Cadeira"), ("Branca", "Madeira"), ("Espelho grande", "Espelho redondo")]
page("isso-ou-aquilo", PAPEL, f'''<div class="a" style="left:0;right:0;top:130px;text-align:center"><div class="t" style="font-size:118px;color:{CAFE}">Isso <i>ou</i> aquilo</div><div class="s" style="font-size:64px;color:{BRONZE};margin-top:-6px">edição penteadeira</div></div>
<div class="a" style="left:150px;right:150px;top:470px;display:grid;grid-template-columns:1fr 1fr;gap:22px">{"".join(f'<span class="pill" style="text-align:center;background:{c};color:{t};padding:22px 0;font-size:28px">{x}</span>' for a, b in pares for x, c, t in ((a, CARA, CREME), (b, BEGE, CAFE)))}</div>
<div class="a" style="left:0;right:0;bottom:150px;text-align:center;font:300 28px J;color:{CHOC}">Responde nos comentários</div>{handle(CARA, 70)}''',
     "Isso ou aquilo", cap("Isso ou aquilo? Edição penteadeira 💭", "Luz fria ou luz quente?\nGaveta ou prateleira?\nBanqueta ou cadeira?\nBranca ou madeira?\nEspelho grande ou redondo?", "Responde nos comentários 👇"))
json.dump(jobs, open(f"{H}/jobs_ed.json", "w")); json.dump(POSTS, open(f"{H}/editorial.json", "w"), ensure_ascii=False); print(len(jobs))
