"""Série de humor de Natal (10 posts 1080x1350), no visual da marca."""
import json, os
from textos import IG, TAGS, cap
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); FOT = f"{R}/identidade/fotos"; CLI = f"{FOT}/cliente"; MAR = f"{R}/marca"
OUT = f"{H}/html_hu"; os.makedirs(OUT, exist_ok=True)
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
P = "penteadeiras-coutinho"; W, HT = 1080, 1350
M = lambda n: f"file://{MAR}/{P}-{n}.svg"
PH = lambda n: f"file://{CLI}/{n}.jpg"
CSS = f"""@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant.ttf);font-weight:300 700}}@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant-Italic.ttf);font-style:italic;font-weight:300 700}}
@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}@font-face{{font-family:S;src:url(file://{FONTS}/Pinyon.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{W}px;height:{HT}px;overflow:hidden;position:relative;font-family:J;font-weight:300;-webkit-font-smoothing:antialiased}}
.a{{position:absolute}}.hl{{font-family:C;font-weight:400;line-height:1;letter-spacing:-.01em}}.hl i{{font-style:italic}}
.lb{{font:400 18px J;letter-spacing:.38em;text-transform:uppercase}}.s{{font-family:S;line-height:1}}
.grain:after{{content:"";position:absolute;inset:0;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .5 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>");opacity:.06;mix-blend-mode:multiply;pointer-events:none;z-index:50}}"""
jobs, POSTS = [], []
def foot(c, mono="monograma-metalico", left=True):
    return (f'<div class="a lb" style="{"left" if left else "right"}:70px;bottom:62px;color:{c};letter-spacing:.3em">{IG}</div>'
            f'<img class="a" src="{M(mono)}" style="{"right" if left else "left"}:70px;bottom:52px;width:96px">')
def tag(txt, bg, fg): return f'<span class="lb" style="display:inline-block;background:{bg};color:{fg};padding:10px 18px;border-radius:999px;font-size:16px;letter-spacing:.3em">{txt}</span>'
def page(key, bg, body, nome, legenda):
    name = f"{P}-humor-{len(POSTS)+1:02d}-{key}"
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body class="grain" style="background:{bg}">{body}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": W, "h": HT}); POSTS.append(dict(f=f"{name}.jpg", n=nome, cap=legenda))
HT_ = "#penteadeira #humor #natal #penteadeirascoutinho #sonhodemenina"

# 1 · Conversa com o pai (WhatsApp)
def bub(txt, me, extra=""):
    side = "margin-left:auto;background:#E9D7B5;border-radius:30px 30px 8px 30px" if me else "background:#fff;border-radius:30px 30px 30px 8px"
    return f'<div style="max-width:72%;{side};padding:22px 28px;font:400 31px/1.35 J;color:{CAFE};box-shadow:0 2px 2px rgba(0,0,0,.06);{extra}">{txt}</div>'
msgs = [("Pai, sabe o que eu quero de Natal?", 1), ("Uma bicicleta? 🚲", 0), ("Uma penteadeira 🥹", 1), ("Daquelas com luz no espelho", 1), ("Quanto custa isso?", 0), ("Pai?", 1), ("Paaaai", 1)]
page("pai-eu-quero", CREME, f'''
<div class="a" style="inset:0 0 auto 0;height:150px;background:{CAFE};display:flex;align-items:center;gap:26px;padding:0 60px">
<div style="width:84px;height:84px;border-radius:50%;background:{BEGE};display:flex;align-items:center;justify-content:center;font:500 36px J;color:{CAFE}">P</div>
<div><div style="font:500 34px J;color:{CREME}">Pai ❤️</div><div style="font:300 22px J;color:{BEGE}">visto por último hoje às 21:47</div></div></div>
<div class="a" style="left:56px;right:56px;top:200px;display:flex;flex-direction:column;gap:18px">{"".join(bub(t, m) for t, m in msgs)}
<div style="align-self:center;margin-top:10px;font:400 22px J;letter-spacing:.2em;color:{CARA};text-transform:uppercase">Pai saiu do grupo</div></div>
<div class="a" style="left:56px;right:56px;bottom:150px;text-align:center"><div class="hl" style="font-size:62px;color:{CAFE}">Pai, a gente parcela. <i style="color:{CARA}">Chama no direct</i> 🙏</div></div>{foot(CARA)}''',
     "Pai, eu quero uma penteadeira", cap("Pai, eu quero uma penteadeira 🥹", "Todo Natal a mesma conversa... e o pai sumindo 😂", "Marca aqui o seu pai (ou o seu mozão) 👇", tags=HT_))

# 2 · Carta ao Papai Noel
page("carta-papai-noel", CAFE, f'''
<div class="a" style="left:110px;right:110px;top:110px;bottom:170px;background:#FBF4E6;transform:rotate(-2deg);box-shadow:0 40px 80px -20px rgba(0,0,0,.6);padding:80px 80px;background-image:repeating-linear-gradient(transparent 0 82px,rgba(137,97,58,.18) 82px 84px)">
<div class="s" style="font-size:74px;color:{CHOC}">Querido Papai Noel,</div>
<div class="s" style="font-size:62px;line-height:84px;color:{CAFE};margin-top:30px">este ano eu fui boazinha <span style="font-size:40px">(quase sempre)</span>. Não quero bicicleta, não quero boneca. Só quero uma <span style="color:{CARA}">penteadeira com LED</span>.</div>
<div class="s" style="font-size:62px;line-height:84px;color:{CAFE};margin-top:30px">P.S.: pode ser a LISA. P.S. 2: com gavetas, por favor.</div>
<img class="a" src="{M("selo-circular-chocolate")}" style="right:40px;bottom:30px;width:200px;transform:rotate(14deg)"></div>
<div class="a lb" style="left:0;right:0;bottom:70px;text-align:center;color:{BEGE};letter-spacing:.3em">{IG}</div>''',
     "Carta ao Papai Noel", cap("Querido Papai Noel ✉️🎅", "Só uma coisinha nessa lista. Com LED. E gavetas. 😇", "Já escreveu a sua cartinha? Comenta o seu pedido 👇", tags=HT_))

# 3 · Expectativa x realidade
page("expectativa-realidade", PAPEL, f'''
<div class="a" style="left:70px;right:70px;top:80px"><div class="hl" style="font-size:78px;color:{CAFE}">Me arrumando para a <i style="color:{CARA}">ceia</i></div></div>
<div class="a" style="left:70px;top:230px;width:455px;height:880px;background:#E7DCCB;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:40px;text-align:center">
<div style="font-size:150px">🪞</div><div style="font:400 30px/1.45 J;color:{CHOC};margin-top:24px">espelho do banheiro, luz amarela, cotovelo dentro da pia e o batom caindo no ralo</div></div>
<div class="a" style="left:555px;top:230px;width:455px;height:880px;background:url({PH("mi-led-frente")}) center/cover"></div>
<div class="a" style="left:90px;top:250px">{tag("sem penteadeira", CAFE, CREME)}</div><div class="a" style="left:575px;top:250px">{tag("com penteadeira", BEGE, CAFE)}</div>
<div class="a" style="left:70px;right:70px;top:1140px;font:300 30px J;color:{CHOC}">Qual das duas é você hoje? 😅</div>{foot(CARA)}''',
     "Expectativa x realidade", cap("Me arrumando para a ceia: sem x com penteadeira 😅", "Qual das duas é você hoje? Comenta 1 ou 2 👇", tags=HT_))

# 4 · Ninguém: / Eu em dezembro:
page("ninguem-eu", CAFE, f'''
<div class="a" style="left:80px;top:150px"><div class="hl" style="font-size:96px;color:{BEGE}">Ninguém:</div><div class="hl" style="font-size:96px;color:{CREME};margin-top:70px">Eu em <i style="color:{BEGE}">dezembro</i>:</div></div>
<div class="a" style="left:80px;right:80px;top:600px;background:{PAPEL};border-radius:60px;padding:34px 44px;display:flex;align-items:center;gap:26px;box-shadow:0 30px 60px -20px rgba(0,0,0,.6)">
<svg width="46" height="46" viewBox="0 0 46 46"><circle cx="20" cy="20" r="13" fill="none" stroke="{CARA}" stroke-width="4"/><path d="M30 30l11 11" stroke="{CARA}" stroke-width="4" stroke-linecap="round"/></svg>
<span style="font:400 36px J;color:{CAFE}">penteadeira com led preço|</span></div>
<div class="a" style="left:80px;right:80px;top:770px;font:300 30px/2 J;color:{BEGE}">penteadeira com led parcelado<br>penteadeira cabe em quarto pequeno?<br>como convencer o marido a comprar penteadeira</div>
<div class="a lb" style="left:80px;top:1150px;color:{BEGE};letter-spacing:.3em">Pesquisado às 2h14 da manhã</div>
{foot(BEGE, "monograma-metalico-claro")}''',
     "Ninguém: / Eu em dezembro:", cap("Ninguém: / Eu em dezembro: 🔍😂", "Pode parar de pesquisar, a resposta está aqui: chama no direct 💬", tags=HT_))

# 5 · Sonho de menina (linha do tempo)
fases = [("5 anos", "maquiando a boneca no espelho da mamãe"), ("12 anos", "pedindo penteadeira de presente pela primeira vez"), ("18 anos", "salvando foto de penteadeira no Pinterest"), ("Hoje", "finalmente a minha 🤍")]
page("sonho-de-menina", CREME, f'''
<div class="a" style="left:80px;right:80px;top:100px"><div class="s" style="font-size:88px;color:{BRONZE}">Sonho de menina</div><div class="hl" style="font-size:72px;color:{CAFE};margin-top:6px">uma linha do <i style="color:{CARA}">tempo</i></div></div>
<div class="a" style="left:80px;width:520px;top:390px">{"".join(f'<div style="display:flex;gap:26px;padding-bottom:46px;position:relative"><div style="flex:none;width:22px;height:22px;border-radius:50%;background:{BRONZE if i==3 else "transparent"};border:2px solid {BRONZE};margin-top:12px"></div><div><div class="hl" style="font-size:52px;font-style:italic;color:{CARA}">{a}</div><div style="font:300 29px/1.4 J;color:{CHOC};margin-top:6px">{b}</div></div></div>' for i, (a, b) in enumerate(fases))}
<div class="a" style="left:10px;top:30px;bottom:80px;width:2px;background:{BEGE};z-index:-1"></div></div>
<div class="a" style="left:640px;top:400px;width:370px;height:560px;background:#fff;padding:18px 18px 80px;transform:rotate(4deg);box-shadow:0 30px 60px -24px rgba(43,33,24,.5)"><div style="width:100%;height:100%;background:url({PH("lisa-inteira")}) center/cover"></div>
<div class="a s" style="left:0;right:0;bottom:16px;text-align:center;font-size:48px;color:{CHOC}">a minha!</div></div>{foot(CARA)}''',
     "Sonho de menina", cap("Sonho de menina: uma linha do tempo ✨", "5 anos: maquiando a boneca no espelho da mamãe\n12 anos: pedindo penteadeira de presente\n18 anos: salvando foto no Pinterest\nHoje: finalmente a minha 🤍", "Em qual fase você está? 👇", tags=HT_))

# 6 · Lista de Natal
def item(t, st):
    mark = {"ok": f'<span style="color:{BRONZE}">✓</span>', "x": f'<span style="color:{BEGE}">✕</span>', "star": f'<span style="color:{CARA}">★★★</span>'}[st]
    deco = "text-decoration:line-through;text-decoration-color:" + BEGE + ";opacity:.55" if st == "x" else ""
    return f'<div style="display:flex;justify-content:space-between;align-items:center;padding:42px 0;border-top:1.5px dashed {BEGE}"><span class="s" style="font-size:68px;color:{CAFE};{deco}">{t}</span><span style="font:400 34px J">{mark}</span></div>'
page("lista-de-natal", BEGE, f'''
<div class="a" style="left:150px;right:150px;top:90px;bottom:150px;background:{PAPEL};padding:70px 70px;box-shadow:0 30px 60px -20px rgba(43,33,24,.45)">
<div class="lb" style="color:{CARA};text-align:center">Minha lista de Natal</div><div style="height:30px"></div>
{item("Paz", "ok")}{item("Saúde", "ok")}{item("Viagem para Paris", "x")}{item("Carro novo", "x")}{item("Penteadeira com LED", "star")}
<div style="margin-top:50px;text-align:center"><span class="hl" style="font-size:54px;font-style:italic;color:{CARA}">prioridade máxima</span></div></div>
<div class="a" style="left:0;right:0;bottom:60px;text-align:center"><img src="{M("nome-cafe")}" style="width:280px"></div>''',
     "Minha lista de Natal", cap("Minha lista de Natal 📝", "✔️ Paz\n✔️ Saúde\n❌ Viagem para Paris\n❌ Carro novo\n⭐ Penteadeira com LED (prioridade máxima)", "Manda essa lista para quem vai te dar presente 😉", tags=HT_))

# 7 · Dica para os maridos
page("dica-maridos", CHOC, f'''
<div class="a" style="left:80px;right:80px;top:130px">{tag("aviso aos maridos e namorados", BEGE, CAFE)}</div>
<div class="a" style="left:80px;right:80px;top:290px"><div class="hl" style="font-size:96px;color:{CREME}">Não sabe o que dar de Natal?</div>
<div class="hl" style="font-size:96px;color:{BEGE};margin-top:40px"><i>Ela já deu 47 indiretas.</i></div>
<div class="hl" style="font-size:96px;color:{CREME};margin-top:40px">Todas eram uma penteadeira.</div></div>
<div class="a" style="left:80px;bottom:150px;font:300 30px J;color:{BEGE}">Marca ele aqui. A gente resolve o resto. 😉</div>{foot(BEGE, "monograma-metalico-claro")}''',
     "Aviso aos maridos", cap("Aviso aos maridos e namorados 📢", "Ela já deu 47 indiretas. Todas eram uma penteadeira. 😂", "Marca ele aqui 👇 A gente resolve o resto no direct.", tags=HT_))

# 8 · Sinais de que você precisa de uma penteadeira
sinais = ["Seus pincéis moram numa caneca de café", "Você se maquia pela câmera do celular", "Seu batom já foi encontrado no sofá", "Você conhece a melhor luz da casa às 15h", "Você salvou este post"]
page("sinais", PAPEL, f'''
<div class="a" style="left:80px;right:80px;top:110px"><div class="hl" style="font-size:88px;color:{CAFE}">Sinais de que você precisa de uma <i style="color:{CARA}">penteadeira</i></div></div>
<div class="a" style="left:80px;right:80px;top:440px">{"".join(f'<div style="display:flex;gap:30px;align-items:baseline;padding:36px 0;border-top:1.5px solid rgba(137,97,58,.3)"><span class="hl" style="font-size:60px;font-style:italic;color:{BRONZE};width:50px">{i+1}</span><span style="font:300 37px/1.35 J;color:{CAFE}">{t}</span></div>' for i, t in enumerate(sinais))}</div>{foot(CARA)}''',
     "Sinais de que você precisa de uma penteadeira", cap("Sinais de que você precisa de uma penteadeira 👀", "1. Seus pincéis moram numa caneca de café\n2. Você se maquia pela câmera do celular\n3. Seu batom já foi encontrado no sofá\n4. Você conhece a melhor luz da casa às 15h\n5. Você salvou este post 😂", "Quantos você marcou? 👇", tags=HT_))

# 9 · Notificação do Papai Noel (tela de bloqueio)
page("notificacao-papai-noel", CAFE, f'''
<div class="a" style="inset:0;background:url({PH("lisa-bancada")}) center/cover"></div><div class="a" style="inset:0;background:rgba(30,20,14,.55)"></div>
<div class="a" style="left:0;right:0;top:150px;text-align:center;color:{CREME}"><div style="font:300 34px J">sexta-feira, 24 de dezembro</div><div style="font:200 210px/1 J;margin-top:10px">23:59</div></div>
<div class="a" style="left:70px;right:70px;top:620px;background:rgba(251,246,238,.94);border-radius:40px;padding:34px 38px;box-shadow:0 30px 60px -20px rgba(0,0,0,.6)">
<div style="display:flex;align-items:center;gap:20px"><div style="width:74px;height:74px;border-radius:18px;background:{CHOC};display:flex;align-items:center;justify-content:center;font-size:42px">🎅</div>
<div style="flex:1"><div style="display:flex;justify-content:space-between"><b style="font:500 30px J;color:{CAFE}">Papai Noel</b><span style="font:300 24px J;color:{CARA}">agora</span></div>
<div style="font:300 30px/1.4 J;color:{CHOC};margin-top:6px">Pedido recebido: penteadeira com LED ✅<br>Status: depende de você ter sido boazinha 👀</div></div></div></div>
<div class="a lb" style="left:0;right:0;bottom:70px;text-align:center;color:{BEGE};letter-spacing:.3em">{IG}</div>''',
     "Notificação do Papai Noel", cap("Notificação que toda menina quer receber no dia 24 🎅📲", "Pedido recebido: penteadeira com LED ✅\nStatus: depende de você ter sido boazinha 👀", "Foi boazinha este ano? Comenta 😇", tags=HT_))

# 10 · A amiga viu a sua penteadeira
page("amiga-viu", CREME, f'''
<div class="a" style="left:70px;right:70px;top:90px;height:760px;background:url({PH("lisa-inteira")}) center/cover"></div>
<div class="a" style="left:110px;top:130px">{tag("alerta", CAFE, CREME)}</div>
<div class="a" style="left:70px;right:70px;top:900px"><div class="hl" style="font-size:82px;color:{CAFE}">Sua amiga viu a sua penteadeira.</div><div class="hl" style="font-size:82px;color:{CARA};margin-top:14px"><i>Pronto. Agora ela também quer uma.</i></div></div>{foot(CARA)}''',
     "A amiga viu a sua penteadeira", cap("Sua amiga viu a sua penteadeira. Pronto. 😂", "Agora ela também quer uma.", "Marca aqui a amiga que vai pedir o nosso @ 👇", tags=HT_))
json.dump(jobs, open(f"{H}/jobs_hu.json", "w")); json.dump(POSTS, open(f"{H}/humor.json", "w"), ensure_ascii=False); print(len(jobs))
