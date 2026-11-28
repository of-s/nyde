"""Carrossel de 20 slides no molde do feed da NYDE: fundo grafite, textos em Jost minúsculo com destaque em negrito,
rótulos pequenos, contador e o "n" no canto. A cor entra só pelo trabalho do cliente."""
import json, os, random
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); MAR = f"{R}/marca"; OUT = f"{H}/html_nc"; os.makedirs(OUT, exist_ok=True)
NK = "/home/user/nydeprojetos/nyde/acervo/a/kit"
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
INK, DARK, GRAPH, STONE, MIST, P0 = "#1C1C1D", "#262628", "#57565A", "#9A9994", "#D6D5D1", "#F7F7F5"
P = "penteadeiras-coutinho"; N = 20
M = lambda n: f"file://{MAR}/{P}-{n}.svg"
F = lambda sub, n: f"file://{R}/{sub}/{n}"
CSS = f"""@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:J;font-weight:300;-webkit-font-smoothing:antialiased;color:{P0}}}.a{{position:absolute}}
.lb{{font:400 15px J;letter-spacing:.34em;text-transform:uppercase;color:{STONE}}}
.h{{font:300 64px/1.08 J;letter-spacing:-.015em;color:{P0}}}.h b{{font-weight:500}}
.p{{font:300 24px/1.6 J;color:{STONE}}}.p b{{font-weight:500;color:{MIST}}}
.card{{box-shadow:0 30px 60px -20px rgba(0,0,0,.7)}}"""
jobs, VIDS = [], {}
def chrome(i, sec): return (f'<div class="a lb" style="left:64px;top:58px">{sec}</div><div class="a lb" style="right:64px;top:58px">{i:02d} / {N}</div>'
                            f'<img class="a" src="file://{NK}/nyde-monograma-branco.svg" style="right:64px;bottom:58px;height:26px;opacity:.55">')
NEWPOS = {13: 1, 9: 2, 1: 3, 2: 4, 3: 5, 4: 6, 5: 7, 6: 8, 7: 9, 8: 10, 10: 11, 11: 12, 12: 13}
def slide(i, sec, body, bg=INK, video=None, clean=False):
    i = NEWPOS.get(i, i)
    name = f"nyde-penteadeiras-coutinho-{i:02d}" + ("-bg" if video else "")
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body style="background:{bg}">{body}{(f'<img class="a" src="file://{NK}/nyde-monograma-preto.svg" style="right:64px;bottom:58px;height:26px;opacity:.45">') if clean else chrome(i, sec)}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": 1080, "h": 1350})
    if video: VIDS[i] = video
def foot(h, p=""): return f'<div class="a" style="left:64px;right:140px;bottom:120px"><div class="h" style="font-size:54px">{h}</div>{f"<p class=p style=margin-top:18px>{p}</p>" if p else ""}</div>'
def grid(cols, items, top=150, side=64, gap=10, ratio="1/1"):
    return f'<div class="a" style="left:{side}px;right:{side}px;top:{top}px;display:grid;grid-template-columns:repeat({cols},1fr);gap:{gap}px">' + "".join(f'<div style="aspect-ratio:{ratio};{x}"></div>' for x in items) + '</div>'
def tile(bg, svg, w="66%"): return f'background:{bg} url({M(svg)}) center/{w} no-repeat'
def img(src): return f'background:url({src}) center/cover'

rnd = random.Random(5); cells = ""
for y in range(0, 9):
    for x in range(-1, 6):
        cx = x * 205 + (102 if y % 2 else 0); cy = 110 + y * 150
        cells += f'<img class="a" src="{M("monograma-metalico-claro")}" style="left:{cx}px;top:{cy}px;width:150px;opacity:{rnd.choice([1,.85,.6,.4])}">'
slide(1, "o padrão", cells)
slide(2, "o desafio", f'''<div class="a" style="left:64px;right:120px;top:420px"><div class="h">como fazer uma fábrica de penteadeiras parecer <b>uma grife?</b></div>
<p class="p" style="margin-top:44px;max-width:780px">A Penteadeiras Coutinho já tinha clientes apaixonadas. Faltava uma marca à altura: <b>elegante, memorável e com cara de luxo</b>, sem perder o carinho de sempre.</p></div>''')
slide(3, "o símbolo", f'''<img class="a" src="{M("monograma-metalico-claro")}" style="left:140px;top:260px;width:800px">
<div class="a lb" style="left:240px;top:200px;color:{BEGE}">p · penteadeiras</div><div class="a lb" style="right:240px;top:200px;color:{BEGE}">c · coutinho</div>
{foot("o P e o C viraram <b>um infinito.</b>", "Uma fita contínua em bronze, como um reflexo no espelho.")}''')
slide(4, "em movimento", f'<div class="a card" style="left:200px;top:140px;width:680px;height:850px;background:{CAFE}"></div>' + foot("a marca <b>ganha vida.</b>"), video=(f"{R}/movimento/{P}-movimento-desenho-4x5.mp4", 200, 140, 680))
slide(5, "logo principal", f'''<div class="a card" style="left:64px;right:64px;top:150px;height:500px;background:{CREME} url({M("logo-metalica")}) center/50% no-repeat"></div>
<div class="a card" style="left:64px;right:64px;top:670px;height:360px;background:{CAFE} url({M("logo-metalica-clara")}) center/42% no-repeat"></div>{foot("metálica e <b>negativa.</b>")}''')
slide(6, "o sistema", grid(3, [tile(CREME, "logo-metalica", "78%"), tile(CAFE, "logo-metalica-clara", "78%"), tile(BEGE, "monograma-cafe", "56%"),
    tile(CHOC, "monograma-bege-dourado", "56%"), tile(PAPEL, "selo-circular-creme", "80%"), tile(CARA, "logo-creme", "78%"),
    tile(CAFE, "avatar-creme", "72%"), tile(BRONZE, "monograma-creme", "56%"), tile(CREME, "nome-cafe", "82%")], side=120) + foot("uma marca, <b>muitas formas.</b>"))
slide(7, "uma cor só", grid(2, [tile(PAPEL, "logo-cafe", "72%"), tile(BEGE, "logo-chocolate", "72%"), tile(CARA, "logo-creme", "72%"), tile(CHOC, "logo-bege-dourado", "72%")], side=120) + foot("para gravar, bordar e <b>carimbar.</b>"))
slide(8, "selos e perfil", grid(2, [tile(CREME, "selo-circular-creme", "78%"), tile(CAFE, "logo-redonda-cafe", "78%"), tile(BEGE, "avatar-cafe", "70%"), tile(PAPEL, "selo-bronze-e-cafe", "78%")], side=120) + foot("perfil, etiqueta e <b>embalagem.</b>"))
# slide 2: vídeo do selo em tela cheia, sem moldura (montado direto com ffmpeg, com o "n" por cima)
sw = [CAFE, CHOC, CARA, BRONZE, BEGE, CREME]
slide(10, "cores", f'''<div class="a" style="left:64px;right:64px;top:280px;display:flex;justify-content:space-between">{"".join(f'<div style="text-align:center"><div style="width:140px;height:140px;border-radius:50%;background:{c};box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)"></div><div class="lb" style="margin-top:20px;font-size:12px;letter-spacing:.2em">{c}</div></div>' for c in sw)}</div>
<div class="a" style="left:64px;top:560px;font:300 200px/1 J;color:{BEGE}">Aa <span style="font-weight:500">Aa</span></div>
{foot("café, bronze e <b>creme.</b>", "Uma paleta quente, que lembra madeira, metal e luz suave.")}''')
for i, (f, h) in zip(range(11, 15), [("01-copos", "a marca no <b>dia a dia.</b>"), ("02-caderno-caneta", "caderno e <b>caneta.</b>"), ("04-fachada", "a <b>fachada.</b>"), ("05-caixa-entrega", "do adesivo à <b>fita da caixa.</b>")]):
    if f == "04-fachada":
        slide(i, "", f'<div class="a" style="inset:0;background:url(file://{R}/feed/{P}-post-06-fachada.png) center/cover"></div>', clean=True); continue
    if f == "05-caixa-entrega":
        slide(i, "detalhe", f'<div class="a card" style="left:120px;right:120px;top:140px;height:880px;background:url(file://{R}/identidade/fotos/foto-nogueira.jpg) 50% 55%/cover"></div>' + foot("uma gaveta pensada <b>para cada detalhe.</b>")); continue
    slide(i, "mockup", f'<div class="a card" style="left:120px;right:120px;top:140px;height:880px;background:url({F("mockups", P + "-mockup-" + f + ".jpg")}) 50% 40%/cover"></div>' + foot(h))
slide(15, "papelaria", f'''<div class="a card" style="left:90px;top:190px;width:620px;height:344px;transform:rotate(-7deg);{img(F("papelaria", P + "-cartao-visita-frente.jpg"))}"></div>
<div class="a card" style="left:340px;top:460px;width:620px;height:344px;transform:rotate(-2deg);{img(F("papelaria", P + "-cartao-visita-verso.jpg"))}"></div>
<div class="a card" style="left:110px;top:620px;width:210px;height:344px;transform:rotate(6deg);{img(F("papelaria", P + "-tag-produto-frente.jpg"))}"></div>
{foot("pronta para a <b>gráfica.</b>", "Cartão de visita, tag de produto e cartão de agradecimento.")}''')
# --- sem fotos rosa: só exemplos neutros ---
import calendar
COL = {c["d"]: c["f"] for c in json.load(open(f"{H}/colecao.json"))}
ROSA_COL = ("-02-", "-03-", "-05-", "-10-")
col_ok = {d: f for d, f in COL.items() if not any(r in f for r in ROSA_COL)}
cont = [f"conteudo/{f}" for f in sorted(os.listdir(f"{R}/conteudo")) if f.startswith(P + "-conteudo-")]
hum_ok = [f"humor/{P}-humor-{h}.jpg" for h in ["01-pai-eu-quero", "02-carta-papai-noel", "04-ninguem-eu", "06-lista-de-natal", "07-dica-maridos", "08-sinais"]]
pos_ok = [f"posteres/{P}-poster-{p}.png" for p in ["natal-bolinhas", "ano-novo-fogos", "metas-2027", "brilhe-na-virada", "peca-de-destaque", "luz-certa", "tudo-no-lugar"]]
pool = []
neutros = [f"posteres/{P}-poster-{p}.png" for p in ["peca-de-destaque", "luz-certa", "tudo-no-lugar"]]
fixos = {"30/12": f"posteres/{P}-poster-brilhe-na-virada.png"}
for i in range(max(len(cont), len(hum_ok), len(neutros))):
    for L in (cont, hum_ok, neutros):
        if i < len(L): pool.append(L[i])
cells = ""; pi = 0
first = calendar.weekday(2026, 12, 1)  # segunda = 0
offset = (first + 1) % 7               # domingo primeiro
for _ in range(offset): cells += "<div></div>"
for d in range(1, 32):
    k = f"{d:02d}/12"
    if k in col_ok: src = f"colecao-dezembro/{col_ok[k]}"
    elif k in fixos: src = fixos[k]
    else: src = pool[pi % len(pool)]; pi += 1
    cells += f'<div style="position:relative;aspect-ratio:4/5;background:url(file://{R}/{src}) center/cover"><span style="position:absolute;left:4px;top:4px;font:500 13px J;color:{INK};background:rgba(247,247,245,.92);border-radius:99px;padding:0 7px">{d}</span></div>'
wd = "".join(f'<div class="lb" style="text-align:center;font-size:12px;letter-spacing:.2em">{w}</div>' for w in "DSTQQSS")
slide(16, "proposta para o mês", f'''<div class="a" style="left:110px;right:110px;top:130px;display:grid;grid-template-columns:repeat(7,1fr);gap:5px">{wd}{cells}</div>
{foot("dezembro inteiro, <b>planejado.</b>", "Um post por dia, com legenda pronta: pôsteres, humor, dicas e datas.")}''')
mos = [f"colecao-dezembro/{col_ok[d]}" for d in sorted(col_ok, key=lambda x: x[3:] + x[:2])]
slide(17, "coleção dezembro", grid(4, [img(f"file://{R}/{m}") for m in mos], top=170, side=110, gap=6, ratio="3/4") + foot("pôsteres pensados para <b>o mosaico.</b>", "Série numerada, com a logo variando em cada peça."))
slide(18, "humor", grid(2, [img(f"file://{R}/{h}") for h in hum_ok[:4]], top=140, side=170, ratio="4/5") + foot("humor com <b>a cara da marca.</b>"))
slide(19, "natal e ano novo", grid(2, [img(f"file://{R}/{p}") for p in pos_ok[:4]], top=140, side=200, ratio="3/4") + foot("fim de ano <b>completo.</b>"))
slide(20, "nyde creative", f'''<div class="a" style="left:64px;right:120px;top:440px"><div class="h" style="font-size:80px">quer uma marca <b>assim?</b></div>
<p class="p" style="margin-top:40px">Logo, posts, mockups, papelaria e agenda de postagens.<br><b>Chama no direct.</b></p></div>
<img class="a" src="file://{NK}/nyde-logo-branco.svg" style="left:64px;bottom:120px;width:200px">
<div class="a lb" style="left:64px;bottom:70px">@nyde.creative</div>''')
json.dump(jobs, open(f"{H}/jobs_nc.json", "w")); json.dump(VIDS, open(f"{H}/nc_videos.json", "w")); print(len(jobs), "slides")
