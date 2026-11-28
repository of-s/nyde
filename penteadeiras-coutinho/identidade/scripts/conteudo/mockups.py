"""Mockups da marca (1080x1350): objetos desenhados em CSS/SVG, com sombras e luz suaves, sem fotos de banco."""
import json, os, random
from textos import IG, TAGS, cap
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); MAR = f"{R}/marca"; OUT = f"{H}/html_mk"; os.makedirs(OUT, exist_ok=True)
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
P = "penteadeiras-coutinho"; M = lambda n: f"file://{MAR}/{P}-{n}.svg"
CSS = f"""@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant.ttf)}}@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant-Italic.ttf);font-style:italic}}@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:J;font-weight:300;-webkit-font-smoothing:antialiased}}.a{{position:absolute}}
.lb{{font:400 18px J;letter-spacing:.4em;text-transform:uppercase}}
.sh{{position:absolute;border-radius:50%;filter:blur(22px);background:rgba(30,20,12,.42)}}
.grain:after{{content:"";position:absolute;inset:0;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .55 0'/></filter><rect width='300' height='300' filter='url(%23n)'/></svg>");opacity:.09;mix-blend-mode:multiply;pointer-events:none;z-index:50}}
.cyl{{background:linear-gradient(90deg,rgba(0,0,0,.42),rgba(0,0,0,.06) 18%,rgba(255,255,255,.22) 32%,rgba(255,255,255,0) 46%,rgba(0,0,0,.08) 70%,rgba(0,0,0,.5))}}"""
BG = lambda a, b: f"radial-gradient(ellipse at 50% 35%,{a},{b} 75%)"
jobs, POSTS = [], []
def page(key, bg, body, nome, legenda, label):
    name = f"{P}-mockup-{len(POSTS)+1:02d}-{key}"
    lab = f'<div class="a lb" style="left:0;right:0;bottom:64px;text-align:center;color:{label}">{nome}</div>'
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body class="grain" style="background:{bg}">{body}{lab}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": 1080, "h": 1350}); POSTS.append(dict(f=f"{name}.jpg", n=nome, cap=legenda))

# 1 · Copos de café (um café com símbolo, um creme com a logo)
def cup(x, y, w, h, body, mark, lid):
    return (f'<div class="sh" style="left:{x-10}px;top:{y+h-20}px;width:{w+40}px;height:60px"></div>'
            f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;clip-path:polygon(0 0,100% 0,88% 100%,12% 100%);background:{body}">'
            f'<div class="a" style="left:0;right:0;top:{h*.36}px;display:flex;justify-content:center">{mark}</div><div class="a cyl" style="inset:0"></div></div>'
            f'<div class="a" style="left:{x-14}px;top:{y-58}px;width:{w+28}px;height:64px;border-radius:14px 14px 6px 6px;background:linear-gradient(90deg,{lid[1]},{lid[0]} 40%,{lid[1]})"></div>'
            f'<div class="a" style="left:{x-4}px;top:{y-86}px;width:{w+8}px;height:36px;border-radius:50%/60% 60% 40% 40%;background:linear-gradient(90deg,{lid[1]},{lid[0]} 45%,{lid[1]})"></div>'
            f'<div class="a" style="left:{x+w*.36}px;top:{y-80}px;width:{w*.28}px;height:10px;border-radius:6px;background:rgba(0,0,0,.25)"></div>')
page("copos", BG("#efe4d0", "#cdb89a"),
     cup(190, 380, 330, 560, CAFE, f'<img src="{M("monograma-metalico-claro")}" style="width:170px">', ("#3a2c20", "#16100b"))
     + cup(580, 470, 300, 500, CREME, f'<img src="{M("logo-metalica")}" style="width:220px">', ("#fbf6ee", "#cbb89c"))
     + f'<div class="a" style="left:620px;top:690px;width:220px;height:70px;background:{CARA};opacity:.0"></div>',
     "Copos", cap("A marca no copo de café ☕", "Detalhes que fazem a marca ser lembrada.", tags=TAGS), CHOC)

# 2 · Caderno com caneta
page("caderno-caneta", BG("#e9dcc6", "#bfa886"), f'''
<div class="sh" style="left:250px;top:1080px;width:620px;height:90px"></div>
<div class="a" style="left:230px;top:230px;width:600px;height:840px;transform:rotate(-7deg);border-radius:10px 22px 22px 10px;background:linear-gradient(100deg,#1d150f,{CAFE} 12%,#33271c 60%,{CAFE});box-shadow:0 2px 2px rgba(0,0,0,.3),30px 50px 70px rgba(43,33,24,.45)">
<div class="a" style="left:0;top:0;bottom:0;width:38px;background:linear-gradient(90deg,#120c08,#2b2118);border-radius:10px 0 0 10px"></div>
<div class="a" style="right:-8px;top:12px;bottom:12px;width:10px;background:repeating-linear-gradient(#f6eee0 0 3px,#ddd0b8 3px 5px);border-radius:0 6px 6px 0"></div>
<div class="a" style="right:120px;top:-6px;width:28px;height:200px;background:{BRONZE};clip-path:polygon(0 0,100% 0,100% 100%,50% 88%,0 100%)"></div>
<img class="a" src="{M("logo-metalica-clara")}" style="left:50%;top:44%;transform:translate(-40%,-50%);width:330px;filter:drop-shadow(0 1px 0 rgba(0,0,0,.6))">
<div class="a lb" style="left:0;right:0;bottom:70px;text-align:center;color:{BEGE};font-size:15px;padding-left:38px">projetos · medidas · ideias</div></div>
<div class="a" style="left:690px;top:300px;width:26px;height:700px;transform:rotate(18deg);border-radius:13px 13px 4px 4px;background:linear-gradient(90deg,{CHOC},{BEGE} 35%,{BRONZE} 60%,{CARA});box-shadow:-24px 40px 40px rgba(43,33,24,.4)">
<div class="a" style="left:-4px;top:110px;width:34px;height:10px;background:linear-gradient(90deg,#8a6a40,#f3e8d3,#8a6a40);border-radius:3px"></div>
<div class="a" style="left:10px;top:-60px;width:6px;height:150px;background:linear-gradient(90deg,#a58450,#f3e8d3,#a58450);border-radius:3px"></div>
<div class="a" style="left:3px;bottom:-34px;border-left:10px solid transparent;border-right:10px solid transparent;border-top:36px solid #b8a079"></div>
<div class="a lb" style="left:-2px;top:260px;writing-mode:vertical-rl;font-size:11px;letter-spacing:.35em;color:#3a2a1a">PENTEADEIRAS COUTINHO</div></div>''',
     "Caderno e caneta", cap("Caderno e caneta com a nossa marca ✍️", "Onde nascem os projetos de cada penteadeira.", tags=TAGS), CHOC)

# 3 · Caneca
page("caneca", BG("#3b2c20", "#1b140e"), f'''
<div class="sh" style="left:300px;top:1000px;width:520px;height:80px;background:rgba(0,0,0,.6)"></div>
<div class="a" style="left:300px;top:450px;width:430px;height:560px;border-radius:12px 12px 70px 70px/12px 12px 40px 40px;background:{CREME};overflow:hidden">
<img class="a" src="{M("logo-metalica")}" style="left:50%;top:46%;transform:translate(-50%,-50%);width:290px"><div class="a cyl" style="inset:0;opacity:.8"></div></div>
<div class="a" style="left:300px;top:418px;width:430px;height:70px;border-radius:50%;background:radial-gradient(ellipse at 50% 60%,#2b1d12 0 55%,#e7dccb 58%,#c9b597 100%)"></div>
<div class="a" style="left:690px;top:560px;width:200px;height:300px;border:40px solid #e9dfcf;border-left:none;border-radius:0 150px 150px 0;box-shadow:inset -10px 0 14px rgba(0,0,0,.25),12px 10px 20px rgba(0,0,0,.3)"></div>
{"".join(f'<div class="a" style="left:{470+i*40}px;top:{260-i*30}px;width:40px;height:160px;border-radius:50%;border-left:3px solid rgba(243,232,211,.22);filter:blur(3px);transform:rotate({-10+i*12}deg)"></div>' for i in range(3))}''',
     "Caneca", cap("Café com a nossa marca ☕🤎", "Comece o dia com calma, de preferência diante do espelho.", tags=TAGS), BEGE)

# 4 · Fachada (letreiro retangular com luminárias)
page("fachada", "#cdb99d", f'''
<div class="a" style="inset:0;background:repeating-linear-gradient(90deg,rgba(0,0,0,.035) 0 2px,transparent 2px 120px),linear-gradient(180deg,#d9c8ae,#bda483)"></div>
<div class="a" style="left:0;right:0;top:920px;bottom:0;background:linear-gradient(#3a2c20,#1d150f)"></div>
<div class="a" style="left:120px;right:120px;top:930px;bottom:0;background:linear-gradient(90deg,#4b3a2b,#2b2118);border:14px solid #1a120c"></div>
<div class="a" style="left:180px;top:990px;width:330px;height:400px;background:linear-gradient(160deg,rgba(255,232,190,.55),rgba(255,214,150,.15));border:6px solid #1a120c"></div>
<div class="a" style="left:570px;top:990px;width:330px;height:400px;background:linear-gradient(200deg,rgba(255,232,190,.45),rgba(255,214,150,.1));border:6px solid #1a120c"></div>
<div class="a" style="left:120px;right:120px;top:330px;height:420px;background:linear-gradient(180deg,#30241a,{CAFE});box-shadow:0 40px 60px -20px rgba(0,0,0,.6);display:flex;align-items:center;justify-content:center">
<img src="{M("logo-metalica-clara")}" style="width:520px;filter:drop-shadow(0 3px 2px rgba(0,0,0,.6)) drop-shadow(0 0 14px rgba(216,185,138,.25))"></div>
{"".join(f'<div class="a" style="left:{x}px;top:250px;width:10px;height:70px;background:#1a120c"></div><div class="a" style="left:{x-36}px;top:300px;width:82px;height:34px;border-radius:40px 40px 6px 6px;background:linear-gradient(#3a2c20,#1a120c)"></div><div class="a" style="left:{x-90}px;top:330px;width:190px;height:330px;background:radial-gradient(ellipse at 50% 0,rgba(255,230,180,.5),transparent 70%);filter:blur(6px)"></div>' for x in (300, 540, 780))}''',
     "Fachada", cap("A nossa fachada ✨", "Uma marca que dá vontade de entrar.", tags=TAGS), CREME)

# 5 · Caixa de entrega com adesivo e fita
page("caixa-entrega", BG("#efe5d6", "#cbb594"), f'''
<div class="sh" style="left:150px;top:1050px;width:800px;height:110px"></div>
<div class="a" style="left:120px;top:330px;width:840px;height:720px;transform:perspective(1600px) rotateX(48deg);transform-origin:50% 100%;background:linear-gradient(160deg,#c99b68,#b08350);box-shadow:inset 0 0 60px rgba(0,0,0,.15)">
<div class="a" style="left:0;right:0;top:330px;height:70px;background:{CAFE}"></div>
<div class="a" style="left:0;right:0;top:340px;height:50px;display:flex;align-items:center;justify-content:space-around;font:400 18px J;letter-spacing:.38em;color:{BEGE}"><span>PENTEADEIRAS COUTINHO</span><span>FRÁGIL · ESPELHO</span><span>PENTEADEIRAS COUTINHO</span></div>
<img class="a" src="{M("selo-circular-creme")}" style="left:120px;top:60px;width:240px;transform:rotate(-12deg);filter:drop-shadow(0 3px 4px rgba(0,0,0,.25))"></div>
<div class="a" style="left:120px;top:870px;width:840px;height:300px;background:linear-gradient(180deg,#a87b4a,#8f6639);clip-path:polygon(0 0,100% 0,100% 100%,0 100%)">
<div class="a" style="left:0;right:0;top:0;height:70px;background:{CAFE}"></div>
<div class="a lb" style="left:60px;top:150px;color:#4a3420;font-size:16px">peça montada com carinho para você</div>
<img class="a" src="{M("monograma-cafe")}" style="right:60px;top:120px;width:120px;opacity:.75"></div>''',
     "Caixa de entrega", cap("Chegou! 📦🤎", "A sua penteadeira vem embalada com todo o cuidado, do adesivo à fita.", tags=TAGS), CHOC)

# 6 · Tag de produto pendurada com fita
page("tag-na-penteadeira", "linear-gradient(180deg,#f7f1e6,#e8dcc8)", f'''
<div class="a" style="left:0;right:0;top:0;height:300px;background:linear-gradient(180deg,#ffffff,#f3ece0);box-shadow:0 20px 40px -20px rgba(0,0,0,.25)"></div>
<div class="a" style="left:-20px;right:-20px;top:286px;height:22px;background:linear-gradient(#fff,#ddd2c0)"></div>
<svg class="a" style="left:0;top:0" width="1080" height="700"><path d="M520 300 C 500 420, 560 470, 540 560" fill="none" stroke="{BRONZE}" stroke-width="7"/><path d="M560 300 C 600 400, 520 460, 548 560" fill="none" stroke="{CARA}" stroke-width="6"/></svg>
<div class="a" style="left:400px;top:540px;width:300px;height:500px;transform:rotate(6deg);background:{CHOC};border-radius:16px;box-shadow:24px 40px 50px rgba(43,33,24,.4);overflow:hidden">
<div class="a" style="left:50%;top:26px;transform:translateX(-50%);width:30px;height:30px;border-radius:50%;background:#e8dcc8;box-shadow:inset 0 3px 6px rgba(0,0,0,.4)"></div>
<img class="a" src="{M("selo-circular-chocolate")}" style="left:50%;top:52%;transform:translate(-50%,-50%);width:250px"></div>''',
     "Tag de produto", cap("Toda penteadeira sai daqui com a nossa tag 🏷️", "Um detalhe pequeno que mostra o cuidado com cada peça.", tags=TAGS), CARA)

# 7 · Avental de montagem
page("avental", BG("#d9c6a9", "#a98b64"), f'''
<svg class="a" style="left:0;top:0" width="1080" height="500"><path d="M390 380 C 380 180, 470 110, 540 110 C 610 110, 700 180, 690 380" fill="none" stroke="{CARA}" stroke-width="34" stroke-linecap="round"/></svg>
<div class="a" style="left:270px;top:360px;width:540px;height:820px;background:linear-gradient(90deg,#24190f,{CAFE} 30%,#33271c 70%,#22180f);clip-path:polygon(18% 0,82% 0,82% 22%,100% 30%,100% 100%,0 100%,0 30%,18% 22%);box-shadow:0 40px 60px rgba(0,0,0,.4)">
<div class="a" style="inset:0;background:repeating-linear-gradient(45deg,rgba(255,255,255,.025) 0 2px,transparent 2px 6px)"></div>
<img class="a" src="{M("logo-metalica-clara")}" style="left:50%;top:22%;transform:translateX(-50%);width:250px">
<div class="a" style="left:70px;right:70px;top:540px;height:190px;border:2px dashed rgba(216,185,138,.5);border-radius:8px"></div>
<div class="a" style="left:50%;top:560px;width:2px;height:150px;border-left:2px dashed rgba(216,185,138,.5)"></div></div>
<div class="a" style="left:170px;top:600px;width:740px;height:36px;background:{CARA};z-index:-1"></div>''',
     "Avental da equipe", cap("Por trás de cada penteadeira, uma equipe dedicada 🔧🤎", "Montagem e entrega feitas com cuidado.", tags=TAGS), CAFE)

# 8 · Celular com o perfil
grid = ["post-03-logo", "post-02-simbolo", "post-01-padrao", "post-08-frase", "post-10-paleta", "post-06-fachada", "post-05-sacola", "post-09-embalagem", "post-12-papelaria"]
page("perfil-celular", BG("#eadfcc", "#c7b08e"), f'''
<div class="sh" style="left:340px;top:1180px;width:420px;height:70px"></div>
<div class="a" style="left:300px;top:110px;width:480px;height:1000px;border-radius:72px;background:#120c08;padding:18px;box-shadow:30px 50px 70px rgba(43,33,24,.45)"><div style="width:100%;height:100%;border-radius:56px;background:#fff;overflow:hidden;position:relative">
<div class="a" style="left:50%;top:14px;transform:translateX(-50%);width:120px;height:32px;border-radius:20px;background:#120c08"></div>
<div class="a" style="left:26px;top:90px;display:flex;align-items:center;gap:22px"><img src="{M("avatar-cafe")}" style="width:110px"><div style="display:flex;gap:22px;font:500 22px J;color:#222;text-align:center"><div>128<br><span style="font:300 15px J">posts</span></div><div>12,4 mil<br><span style="font:300 15px J">seguidores</span></div></div></div>
<div class="a" style="left:26px;top:218px;font:500 19px J;color:#222">Penteadeiras Coutinho</div><div class="a" style="left:26px;top:244px;font:300 17px/1.4 J;color:#444">Penteadeiras com LED · Fábrica de sonhos ✨<br>Atendimento pelo direct</div>
<div class="a" style="left:26px;right:26px;top:318px;height:40px;border-radius:10px;background:{CAFE};color:{CREME};font:400 16px J;display:flex;align-items:center;justify-content:center">Enviar mensagem</div>
<div class="a" style="left:0;right:0;top:380px;display:grid;grid-template-columns:repeat(3,1fr);gap:2px">{"".join(f'<div style="aspect-ratio:4/5;background:url(file://{R}/feed/{P}-{g}.png) center/cover"></div>' for g in grid)}</div></div></div>''',
     "Perfil no Instagram", cap("O nosso perfil de cara nova ✨", "Cada detalhe pensado para você se apaixonar.", tags=TAGS), CHOC)

# 9 · Papel de seda + selo (embrulho de presente)
page("papel-de-seda", "#2b2118", f'''
<div class="a" style="inset:-60px;transform:rotate(-8deg);background:url({M("padrao-bronze-no-cafe")}) 0 0/520px;opacity:.9"></div>
<div class="a" style="inset:0;background:radial-gradient(ellipse at 50% 50%,transparent 30%,rgba(0,0,0,.45))"></div>
<div class="a" style="left:300px;top:380px;width:480px;height:480px;border-radius:50%;background:rgba(0,0,0,.35);filter:blur(30px)"></div>
<img class="a" src="{M("selo-circular-creme")}" style="left:330px;top:370px;width:420px;transform:rotate(-8deg)">
<div class="a" style="left:0;right:0;bottom:0;height:170px;background:linear-gradient(transparent,{CAFE} 60%)"></div>''',
     "Papel de seda e selo", cap("Embrulhado com carinho 🎁", "Papel de seda com o nosso padrão e o selo que fecha cada presente.", tags=TAGS), BEGE)
json.dump(jobs, open(f"{H}/jobs_mk.json", "w")); json.dump(POSTS, open(f"{H}/mockups.json", "w"), ensure_ascii=False); print(len(jobs))
