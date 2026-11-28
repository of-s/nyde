"""Carrossel de 20 slides para o Instagram da NYDE: o case Penteadeiras Coutinho (1080x1350)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); MAR = f"{R}/marca"; FOT = f"{R}/identidade/fotos"; OUT = f"{H}/html_nc"; os.makedirs(OUT, exist_ok=True)
NYDE = "/home/user/nydeprojetos/nyde/acervo/a/kit"
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
P = "penteadeiras-coutinho"; N = 20
M = lambda n: f"file://{MAR}/{P}-{n}.svg"
F = lambda sub, n: f"file://{R}/{sub}/{n}"
CSS = f"""@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant.ttf)}}@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant-Italic.ttf);font-style:italic}}@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:J;font-weight:300;-webkit-font-smoothing:antialiased}}.a{{position:absolute}}
.hl{{font-family:C;font-weight:400;line-height:1.02;letter-spacing:-.01em}}.hl i{{font-style:italic}}
.lb{{font:400 17px J;letter-spacing:.38em;text-transform:uppercase}}.tx{{font:300 30px/1.5 J}}
.img{{background-size:cover;background-position:center}}"""
jobs = []
def top(i, sec, c): return f'<div class="a lb" style="left:70px;top:62px;color:{c};opacity:.75">Penteadeiras Coutinho</div><div class="a lb" style="right:70px;top:62px;color:{c};opacity:.75">{sec}</div>'
def cap(title, sub, c, sc=None): return f'<div class="a" style="left:70px;right:70px;bottom:70px"><div class="hl" style="font-size:52px;color:{c}">{title}</div><div class="lb" style="color:{sc or c};opacity:.7;margin-top:14px;font-size:15px">{sub}</div></div>'
def slide(i, sec, bg, body, fg):
    name = f"nyde-penteadeiras-coutinho-{i:02d}"
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body style="background:{bg}">{body}{top(i, sec, fg) if sec else ""}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": 1080, "h": 1350})
def tile(bg, inner, w="100%"): return f'<div style="background:{bg};display:flex;align-items:center;justify-content:center;overflow:hidden">{inner}</div>'
def im(src, w): return f'<img src="{src}" style="width:{w}">'
VIDEO = {}

# 01 capa
slide(1, "nova identidade", CREME, f'''<img class="a" src="{M("logo-metalica")}" style="left:50%;transform:translateX(-50%);top:250px;width:560px">
<div class="a" style="left:0;right:0;top:760px;text-align:center"><div class="hl" style="font-size:84px;color:{CAFE}">Nova marca,<br><i style="color:{CARA}">o mesmo cuidado.</i></div></div>
<div class="a lb" style="left:0;right:0;bottom:80px;text-align:center;color:{CARA}">arraste para conhecer →</div>''', CARA)
# 02 o símbolo
slide(2, "o símbolo", CAFE, f'''<img class="a" src="{M("monograma-metalico-claro")}" style="left:120px;top:250px;width:840px">
<svg class="a" style="left:0;top:0" width="1080" height="700"><path d="M300 205 V160 H420" stroke="{BRONZE}" fill="none" stroke-width="1.5"/><path d="M780 205 V160 H660" stroke="{BRONZE}" fill="none" stroke-width="1.5"/></svg>
<div class="a lb" style="left:290px;top:130px;color:{BEGE};font-size:15px">P de penteadeiras</div><div class="a lb" style="right:290px;top:130px;color:{BEGE};font-size:15px">C de Coutinho</div>
<div class="a" style="left:70px;right:70px;top:860px"><div class="lb" style="color:{BRONZE};font-size:15px">por que PC</div><div class="hl" style="font-size:56px;color:{CREME};margin-top:22px">O P e o C se unem num <i style="color:{BEGE}">infinito</i>, como um reflexo no espelho. Uma fita contínua, em bronze.</div></div>''', BEGE)
# 03 vídeo: o símbolo se desenhando
VIDEO[3] = f"{R}/movimento/{P}-movimento-desenho-4x5.mp4"
# 04 o sistema
cells = [tile(CREME, im(M("logo-metalica"), "78%")), tile(CAFE, im(M("logo-metalica-clara"), "78%")), tile(BEGE, im(M("monograma-cafe"), "56%")),
         tile(CHOC, im(M("monograma-bege-dourado"), "56%")), tile(PAPEL, im(M("selo-circular-creme"), "78%")), tile(CARA, im(M("logo-creme"), "78%")),
         tile(CAFE, im(M("avatar-creme"), "70%")), tile(BRONZE, im(M("monograma-creme"), "56%")), tile(CREME, im(M("nome-cafe"), "82%"))]
slide(4, "o sistema", PAPEL, f'''<div class="a" style="left:70px;right:70px;top:130px;height:940px;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);gap:10px">{"".join(cells)}</div>
{cap("Uma marca, <i style='color:" + CARA + "'>muitas formas</i>", "logo · símbolo · selo · nome · avatar", CAFE, CARA)}''', CARA)
# 05 principal e negativa
slide(5, "principal e negativa", CREME, f'''<div class="a" style="left:0;right:0;top:0;height:675px;background:{CREME};display:flex;align-items:center;justify-content:center">{im(M("logo-metalica"), "520px")}</div>
<div class="a" style="left:0;right:0;top:675px;height:675px;background:{CAFE};display:flex;align-items:center;justify-content:center">{im(M("logo-metalica-clara"), "520px")}</div>
<div class="a lb" style="left:70px;top:610px;color:{CARA};font-size:15px">metálica · fundos claros</div><div class="a lb" style="left:70px;bottom:62px;color:{BEGE};font-size:15px">metálica clara · fundos escuros</div>''', CARA)
# 06 uma cor
rows = [(PAPEL, "logo-cafe", "café · gravação e carimbo"), (BEGE, "logo-chocolate", "chocolate"), (CARA, "logo-creme", "creme · bordado"), (CHOC, "logo-bege-dourado", "bege dourado · hot stamping")]
slide(6, "uma cor só", PAPEL, '<div class="a" style="inset:0;display:flex;flex-direction:column;padding-top:120px">' + "".join(f'<div style="flex:1;background:{b};display:flex;align-items:center;justify-content:space-between;padding:0 70px"><img src="{M(n)}" style="width:330px"><span class="lb" style="font-size:14px;color:{CAFE if b in (PAPEL, BEGE) else CREME};opacity:.75;text-align:right">{t}</span></div>' for b, n, t in rows) + '</div>', CARA)
# 07 aplicações redondas
q = [(CREME, "selo-circular-creme", "selo circular"), (CAFE, "logo-redonda-cafe", "logo redonda"), (BEGE, "avatar-cafe", "foto de perfil"), (PAPEL, "selo-bronze-e-cafe", "selo carimbo")]
slide(7, "selos e perfil", PAPEL, f'''<div class="a" style="left:70px;right:70px;top:130px;height:940px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:12px">{"".join(f'<div style="background:{b};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px"><img src="{M(n)}" style="width:66%"><span class="lb" style="font-size:13px;color:{CREME if b==CAFE else CARA}">{t}</span></div>' for b, n, t in q)}</div>
{cap("Para perfil, etiqueta e <i style='color:" + CARA + "'>embalagem</i>", "24 aplicações redondas e quadradas", CAFE, CARA)}''', CARA)
# 08 vídeo selo
VIDEO[8] = f"{R}/movimento/{P}-movimento-selo-4x5.mp4"
# 09 paleta e tipografia
sw = [(CAFE, "Café profundo"), (CHOC, "Chocolate"), (CARA, "Caramelo"), (BRONZE, "Bronze"), (BEGE, "Bege dourado"), (CREME, "Creme")]
slide(9, "cores e letras", PAPEL, f'''<div class="a" style="left:70px;right:70px;top:130px;height:560px;display:flex;flex-direction:column">{"".join(f'<div style="flex:1;background:{c};display:flex;justify-content:space-between;align-items:center;padding:0 34px;font:400 22px J;letter-spacing:.1em;color:{CREME if i<4 else CAFE}"><span>{n}</span><span>{c}</span></div>' for i, (c, n) in enumerate(sw))}</div>
<div class="a" style="left:70px;right:70px;top:740px"><div class="hl" style="font-size:170px;color:{CAFE}">Aa <i style="color:{CARA}">Aa</i></div><div class="lb" style="color:{CARA};margin-top:20px;font-size:15px">Cormorant Garamond · títulos</div>
<div style="font:300 34px J;color:{CHOC};margin-top:30px">Jost Light · textos e rótulos</div><div class="lb" style="color:{CARA};margin-top:16px;font-size:15px">PENTEADEIRAS · COUTINHO</div></div>''', CARA)
# 10–13 mockups
for i, (f, t, s) in zip(range(10, 14), [("01-copos", "Copos", "mockup"), ("02-caderno-caneta", "Caderno e caneta", "mockup"), ("04-fachada", "Fachada", "mockup"), ("05-caixa-entrega", "Caixa de entrega", "mockup")]):
    slide(i, "", CAFE, f'<div class="a img" style="inset:0;background-image:url({F("mockups", P + "-mockup-" + f + ".jpg")})"></div>'
          f'<div class="a" style="left:0;right:0;bottom:0;height:200px;background:{["#d9c8ae","#cdb89a","#2b2118","#cbb594"][i-10]}"></div>'
          f'<div class="a lb" style="left:70px;top:62px;color:{CHOC if i!=12 else CREME};opacity:.75">Penteadeiras Coutinho</div><div class="a lb" style="right:70px;top:62px;color:{CHOC if i!=12 else CREME};opacity:.75">{t}</div>', CHOC)
# 14 papelaria
slide(14, "papelaria", BEGE, f'''<div class="a" style="left:120px;top:250px;width:620px;height:344px;transform:rotate(-8deg);background:url({F("papelaria", P + "-cartao-visita-frente.jpg")}) center/cover;box-shadow:30px 40px 60px rgba(43,33,24,.45)"></div>
<div class="a" style="left:330px;top:520px;width:620px;height:344px;transform:rotate(-3deg);background:url({F("papelaria", P + "-cartao-visita-verso.jpg")}) center/cover;box-shadow:30px 40px 60px rgba(43,33,24,.45)"></div>
<div class="a" style="left:120px;top:850px;width:230px;height:376px;transform:rotate(6deg);background:url({F("papelaria", P + "-tag-produto-frente.jpg")}) center/cover;box-shadow:20px 30px 40px rgba(43,33,24,.45)"></div>
<div class="a" style="right:90px;top:960px;width:440px"><div class="hl" style="font-size:54px;color:{CAFE}">Cartão, tag e <i style="color:{CHOC}">agradecimento</i></div><div class="lb" style="color:{CHOC};margin-top:16px;font-size:14px">PDF pronto para a gráfica</div></div>''', CHOC)
# 15 coleção dezembro (mosaico)
mos = sorted(f for f in os.listdir(f"{R}/colecao-dezembro") if f.endswith(".jpg"))[::-1][:9]
slide(15, "coleção dezembro", PAPEL, f'''<div class="a" style="left:190px;right:190px;top:140px;display:grid;grid-template-columns:repeat(3,1fr);gap:6px">{"".join(f'<div style="aspect-ratio:3/4;background:url({F("colecao-dezembro", m)}) center/cover"></div>' for m in mos)}</div>
{cap("Pôsteres pensados para o <i style='color:" + CARA + "'>mosaico</i>", "12 peças em série · logo diferente em cada uma", CAFE, CARA)}''', CARA)
# 16 humor
hu = ["01-pai-eu-quero", "05-sonho-de-menina", "06-lista-de-natal", "09-notificacao-papai-noel"]
slide(16, "humor", CAFE, f'''<div class="a" style="left:150px;right:150px;top:140px;display:grid;grid-template-columns:1fr 1fr;gap:12px">{"".join(f'<div style="aspect-ratio:4/5;background:url({F("humor", P + "-humor-" + h + ".jpg")}) center/cover"></div>' for h in hu)}</div>
{cap("Humor com a <i style='color:" + BEGE + "'>cara da marca</i>", "pai, eu quero uma penteadeira 😂", CREME, BEGE)}''', BEGE)
# 17 estilo revista
ed = ["01-lisa-polaroid", "05-qual-prefere", "09-direct", "15-colagem"]
slide(17, "conteúdo", CREME, f'''<div class="a" style="left:150px;right:150px;top:140px;display:grid;grid-template-columns:1fr 1fr;gap:12px">{"".join(f'<div style="aspect-ratio:4/5;background:url({F("conteudo", P + "-editorial-" + e + ".jpg")}) center/cover"></div>' for e in ed)}</div>
{cap("Com as penteadeiras <i style='color:" + CARA + "'>da loja</i>", "posts em estilo revista com fotos reais", CAFE, CARA)}''', CARA)
# 18 pôsteres de fim de ano (Canva)
pc = ["natal-bolinhas", "natal-presente", "ano-novo-fogos", "metas-2027"]
slide(18, "natal e ano novo", CAFE, f'''<div class="a" style="left:180px;right:180px;top:140px;display:grid;grid-template-columns:1fr 1fr;gap:12px">{"".join(f'<div style="aspect-ratio:3/4;background:url({F("posteres", P + "-poster-" + p + ".png")}) center/cover"></div>' for p in pc)}</div>
{cap("Fim de ano <i style='color:" + BEGE + "'>completo</i>", "natal · réveillon · presentes", CREME, BEGE)}''', BEGE)
# 19 app de marca
slide(19, "app da marca", BEGE, f'''{"".join(f'<div class="a" style="left:{x}px;top:{y}px;width:380px;height:822px;border-radius:58px;background:#120c08;padding:14px;transform:rotate({r}deg);box-shadow:30px 50px 70px rgba(43,33,24,.45)"><div style="width:100%;height:100%;border-radius:46px;background:url(file://{FOT}/{s}) top/cover"></div></div>' for x, y, r, s in [(120, 150, -5, "app_posts2x.png"), (560, 190, 4, "app_agenda2x.png")])}
{cap("Agenda de postagens <i style='color:" + CHOC + "'>no celular</i>", "o que postar hoje · posts com legenda · todos os arquivos", CAFE, CHOC)}''', CHOC)
# 20 CTA NYDE
slide(20, "", "#1C1C1D", f'''<img class="a" src="{M("monograma-metalico-claro")}" style="left:50%;transform:translateX(-50%);top:200px;width:300px;opacity:.9">
<div class="a" style="left:0;right:0;top:470px;text-align:center"><div class="hl" style="font-size:110px;color:#F7F7F5">Quer uma marca <i style="color:{BEGE}">assim</i>?</div>
<p class="tx" style="color:#9A9994;margin-top:34px">Logo, posts, mockups, papelaria<br>e agenda de postagens prontos para usar.</p></div>
<img class="a" src="file://{NYDE}/nyde-logo-branco.svg" style="left:50%;transform:translateX(-50%);bottom:190px;width:240px">
<div class="a lb" style="left:0;right:0;bottom:110px;text-align:center;color:#9A9994">@nyde.creative · chama no direct</div>''', "#9A9994")
json.dump(jobs, open(f"{H}/jobs_nc.json", "w")); json.dump({str(k): v for k, v in VIDEO.items()}, open(f"{H}/nc_videos.json", "w")); print(len(jobs), "imagens +", len(VIDEO), "vídeos")
