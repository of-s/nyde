"""Monta o app de marca (Agenda, Posts, Vídeos, Marca) a partir do modelo da Nathalia Matos."""
import json, os, re, shutil, sys, datetime as dt
from PIL import Image
sys.path.insert(0, f"{os.path.dirname(os.path.abspath(__file__))}/conteudo")
from textos import *
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../.."); P = "penteadeiras-coutinho"
D = sys.argv[1]; DL = f"{D}/dl"; os.makedirs(DL, exist_ok=True)
TPL = sys.argv[2]
def cp(src):
    shutil.copy(src, DL); return os.path.basename(src)
for sub in ("marca", "conteudo", "colecao-dezembro", "humor", "mockups", "videos", "papelaria", "posteres", "movimento", "site"):
    for f in os.listdir(f"{R}/{sub}"):
        if f != "head.html": cp(f"{R}/{sub}/{f}")
for f in sorted(os.listdir(f"{R}/feed")):
    Image.open(f"{R}/feed/{f}").convert("RGB").save(f"{DL}/{f.replace('.png','.jpg')}", quality=92)
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
def plain(h): return re.sub(r"<[^>]+>", "", h)
# ---------- posts ----------
posts = []
cont = [dict(f=f"{P}-conteudo-{c['id']}.jpg", t="img", r="4/5", c="conteudo", n=plain(c["tit"]), cap=c["cap"]) for c in CONTEUDO]
POSTERS = [("peca-de-destaque", "A peça que transforma o quarto", "A peça que transforma o seu quarto ✨\n\nEm 2026, a penteadeira deixa de ser só um móvel e vira o ponto de destaque do ambiente: madeira natural, tons quentes e o seu momento diante do espelho.\n\n" + CTA),
           ("luz-certa", "Luz certa, maquiagem perfeita", "Luz certa, maquiagem perfeita 💡\n\n✔️ Luz que imita o dia\n✔️ Cor real da pele\n✔️ LED que não esquenta\n\n" + CTA),
           ("tudo-no-lugar", "Tudo no seu lugar", "Tudo no seu lugar 🗂️\n\nGavetas com divisórias deixam a bancada livre e os seus itens sempre à mão. Menos bagunça, mais tempo para você.\n\n" + CTA),
           ("cabe-no-seu-espaco", "Cabe no seu espaço", "Cabe no seu espaço. E no seu estilo 🤍\n\nModelos suspensos e compactos, com espelho e gavetas, que deixam o piso livre e o ambiente mais leve. Ideais para apartamentos.\n\n" + CTA)]
for k, n, c in POSTERS: cont.append(dict(f=f"{P}-poster-{k}.png", t="img", r="4/5", c="conteudo", n=n, cap=c + "\n\n" + TAGS))
NOVOS = [("natal-bolinhas", "Feliz Natal · bolinhas", "datas", "24/12", "Feliz Natal 🎄\n\nQue a sua noite seja leve, bonita e cheia de afeto.\n\nCom carinho, Penteadeiras Coutinho 🤎"),
         ("natal-presente", "O presente que ela vai usar todos os dias", "datas", "08/12", "O presente que ela vai usar todos os dias 🎁\n\nEncomende a sua penteadeira para o Natal. Fale com a gente no direct para ver modelos e prazos 💬"),
         ("ano-novo-fogos", "Feliz 2027 · fogos", "datas", "31/12", "Feliz 2027 ✨🎆\n\nQue o novo ano traga muitos começos bonitos diante do espelho.\n\nObrigada por estar com a gente!"),
         ("natal-presente-amor", "Presente para quem você ama", "datas", "12/12", "Presente para quem você ama 🎁\n\nPara a mãe que merece um canto só dela.\nPara a filha que sonha com um quarto de princesa.\nPara você, que merece começar o dia diante de um espelho bonito.\n\nFale com a gente no direct 💬"),
         ("natal-chegando", "O Natal está chegando", "datas", "15/12", "O Natal está chegando 🎄\n\nGaranta a sua penteadeira a tempo das festas. Fale com a gente no direct e confira modelos e prazos para a sua região 💬"),
         ("make-de-festa", "A make de festa começa aqui", "datas", "19/12", "A make de festa começa aqui ✨\n\nEspelho com luz de LED para acertar a base, o contorno e o brilho das noites de dezembro.\n\nQual vai ser a sua make de Natal? Conta aqui 👇"),
         ("ano-novo-quarto-novo", "Ano novo, quarto novo", "datas", "27/12", "Ano novo, quarto novo 🥂\n\nComece 2027 com um canto só seu, bonito e organizado.\n\nFale com a gente no direct 💬"),
         ("metas-2027", "Metas para 2027", "datas", "29/12", "Metas para 2027 ✅\n\n✔️ Ter um canto só meu\n✔️ Organizar a maquiagem de vez\n✔️ Começar o dia com mais calma\n✔️ Me arrumar com a luz certa\n\nQual dessas é a sua? Conta aqui 👇"),
         ("brilhe-na-virada", "Brilhe na virada", "datas", "30/12", "Brilhe na virada ✨🎆\n\nDo primeiro pincel ao último brinde: a sua make de Réveillon começa diante do espelho.\n\nBoas festas, com carinho, Penteadeiras Coutinho 🤎"),
         ("entre-em-contato", "Entre em contato", "conteudo", None, "Entre em contato 💬\n\nQuer uma penteadeira assim no seu quarto? Chama a gente no direct e tire todas as dúvidas sobre modelos, medidas e entrega.")]
novos = [dict(f=f"{P}-poster-{k}.png", t="img", r="4/5", c=c, n=n, cap=cp + "\n\n" + TAGS, **({"d": d} if d else {})) for k, n, c, d, cp in NOVOS if os.path.exists(f"{R}/posteres/{P}-poster-{k}.png")]
cont += [x for x in novos if x["c"] == "conteudo"]
datas = [dict(f=f"{P}-data-{x['id']}.jpg", t="img", r="4/5", c="datas", n=plain(x["tit"]), cap=x["cap"], d=x["d"]) for x in DATAS]
est = [dict(f=f"{P}-estilo-{i:02d}-{e['id']}.jpg", t="img", r="4/5", c="estilos", n="Estilo " + e["n"], cap=e["cap"]) for i, e in enumerate(ESTILOS, 1)]
car = [dict(f=f"{P}-carrossel-{i:02d}.jpg", t="img", r="4/5", c="carrossel", n=f"Slide {i} de {len(CARROSSEL)}", cap=CAP_CARROSSEL) for i in range(1, len(CARROSSEL) + 1)]
COL = json.load(open(f"{H}/conteudo/colecao.json"))
col = [dict(f=c["f"], t="img", r="3/4", c="colecao", n=f"Nº {c['nr']:02d} · {c['n']}", cap=c["cap"], d=c["d"]) for c in COL]
MK = json.load(open(f"{H}/conteudo/mockups.json"))
mok = [dict(f=x["f"], t="img", r="4/5", c="mockups", n=x["n"], cap=x["cap"]) for x in MK]
HU = json.load(open(f"{H}/conteudo/humor.json"))
hum = [dict(f=x["f"], t="img", r="4/5", c="humor", n=x["n"], cap=x["cap"]) for x in HU]
ED = json.load(open(f"{H}/conteudo/editorial.json"))
edi = [dict(f=e["f"], t="img", r="4/5", c="editorial", n=e["n"], cap=e["cap"]) for e in ED]
sto = [dict(f=f"{P}-story-{s['id']}.jpg", t="img", r="9/16", c="stories", n=plain(s["tit"]), tip=s["tip"]) for s in STORIES]
FEEDN = {"01-padrao": "Padrão da marca", "02-simbolo": "O símbolo", "03-logo": "A nova marca", "04-cartoes": "Cartões de visita", "05-sacola": "Sacola e etiqueta", "06-fachada": "Fachada", "07-gravacao": "Gravado na madeira", "08-frase": "O seu momento", "09-embalagem": "Embalagem", "10-paleta": "Paleta", "11-tipografia": "Tipografia", "12-papelaria": "Papelaria"}
FEEDC = {"03-logo": "Nova marca, o mesmo cuidado ✨\n\nApresentamos a nova identidade da Penteadeiras Coutinho: o P e o C unidos num infinito, em bronze, como um reflexo no espelho.", "08-frase": "O seu momento diante do espelho merece elegância ✨", "07-gravacao": "Gravado na madeira 🤎\n\nO nosso símbolo também vai nas peças: um detalhe discreto que mostra o cuidado em cada penteadeira."}
feed = [dict(f=f"{P}-post-{k}.jpg", t="img", r="4/5", c="feed", n=n, cap=FEEDC.get(k, n + " ✨\n\nUm detalhe da nova identidade da Penteadeiras Coutinho.") + "\n\n" + TAGS) for k, n in FEEDN.items()]
# ---------- vídeos ----------
MOVN = {"desenho": "Desenho", "mascara": "Máscara", "brilho": "Brilho", "cores": "Cores", "selo": "Selo", "cortina": "Cortina"}
vids = [dict(f=f"{P}-reels-acelera-escuro.mp4", t="vid", poster=f"dl/{P}-reels-acelera-escuro.jpg", r="9/16", c="som", n="Acelera escuro", tip="Logo fixa, fundos e fotos cada vez mais rápidos · 8 s · com som próprio"),
        dict(f=f"{P}-reels-acelera-claro.mp4", t="vid", poster=f"dl/{P}-reels-acelera-claro.jpg", r="9/16", c="som", n="Acelera claro", tip="A mesma ideia em fundos claros · 8 s · com som próprio")]
vids += [dict(f=f"{P}-movimento-{k}.mp4", t="vid", poster=f"dl/{P}-movimento-{k}.jpg", r="9/16", c="logo", n=n + " · 9:16", tip="Reels e Stories · sem som") for k, n in MOVN.items()]
vids += [dict(f=f"{P}-movimento-{k}-4x5.mp4", t="vid", poster=f"dl/{P}-movimento-{k}-4x5.jpg", r="4/5", c="logo", n=n + " · 4:5", tip="Feed · sem som") for k, n in MOVN.items()]
vids += [dict(f=f"{P}-antes-depois-logo.mp4", t="vid", poster=f"dl/{P}-antes-depois-logo.jpg", r="9/16", c="antes", n="A logo antes e depois", tip="Da imagem com brilho ao vetor · 6 s · com som próprio"),
         dict(f=f"{P}-etiqueta-antes.png", t="img", r="9/16", c="antes", n="Etiqueta ANTES", tip="Coloque por cima do vídeo da penteadeira antes da montagem, no CapCut.", dark=1),
         dict(f=f"{P}-etiqueta-depois.png", t="img", r="9/16", c="antes", n="Etiqueta DEPOIS", tip="Coloque por cima do vídeo com a penteadeira pronta no quarto.", dark=1),
         dict(f=f"{P}-encerramento.jpg", t="img", r="9/16", c="antes", n="Encerramento", tip="Últimos 2 segundos do vídeo, com a logo e o @.")]
# ---------- agenda ----------
start = dt.date(2026, 11, 28); end = dt.date(2026, 12, 31)
datas += [x for x in novos if x["c"] == "datas"]
fixed = {}
for x in datas: fixed.setdefault(x["d"], x)
for x in novos:  # os pôsteres novos têm prioridade no dia
    if x.get("d"): fixed[x["d"]] = x
for x in col:  # a coleção de dezembro manda no feed dos dias dela (mosaico do perfil)
    fixed[x["d"]] = x
brand_order = ["03-logo", "02-simbolo", "04-cartoes", "05-sacola", "07-gravacao", "06-fachada", "09-embalagem", "12-papelaria", "08-frase", "10-paleta"]
qb = [next(f for f in feed if k in f["f"]) for k in brand_order]; qa = list(cont)
sto_cycle = [s for s in sto if not any(k in s["f"] for k in ("contagem-natal", "feliz-2027"))]
extras0 = [car[0]] + est[:3] + [vids[0]] + vids[2:5] + est[3:] + [vids[1]] + vids[5:8] + [vids[14], car[0]] + vids[8:14]
extras = [x for pair in zip(edi, extras0) for x in pair] + extras0[len(edi):]
# humor a cada 3 dias no Extra, começando em 29/11
for i, x in enumerate(hum): extras.insert(1 + i * 3, x)
PLAN = []; d = start; i = 0; si = 0; ei = 0
while d <= end:
    k = d.strftime("%d/%m")
    if k in fixed: fd = fixed[k]
    elif k == "28/11" or (i % 3 == 1 and qb): fd = qb.pop(0) if qb else qa.pop(0)
    else: fd = qa.pop(0) if qa else qb.pop(0)
    fd.setdefault("d", k)
    if k == "31/12": st = next(s for s in sto if "feliz-2027" in s["f"])
    elif k == "22/12": st = next(s for s in sto if "contagem-natal" in s["f"])
    else: st = sto_cycle[si % len(sto_cycle)]; si += 1
    ex = extras[ei % len(extras)]; ei += 1
    def item(x, lab, sec, v=0):
        o = {kk: x[kk] for kk in ("t", "f", "cap", "tip", "poster") if kk in x}; o.update(lab=lab, sec=sec)
        if v: o["v"] = 1
        return o
    exl = "Humor" if ex.get("c") == "humor" else "Revista" if ex.get("c") == "editorial" else "Carrossel" if ex.get("c") == "carrossel" else "Reels" if ex.get("t") == "vid" else "Estilo"
    PLAN.append(dict(k=k, y=d.year, m=d.month - 1, d=d.day, wd=(d.weekday() + 1) % 7, items=[item(fd, "Feed", fd["c"]), item(st, "Stories", "stories", 1), item(ex, exl, ex.get("c", "som"))]))
    d += dt.timedelta(days=1); i += 1
posts = col + hum + mok + cont + edi + datas + est + car + sto + feed
# ---------- marca ----------
def k(f, n, bg="#fff", full=0, png=None, pv=None):
    o = dict(f=png or f"{P}-{f}.png", svg=f"{P}-{f}.svg", pv=pv or f"{P}-{f}.svg", t="img", r="1/1", n=n, bg=bg)
    if full: o["full"] = 1
    return o
M = [dict(id="logo", n="Logo", d="A metálica é a principal. As versões em uma cor servem para gravar, bordar, carimbar e imprimir.", it=[
        k("logo-metalica", "Metálica", CREME), k("logo-metalica-clara", "Metálica clara", CAFE), k("logo-duas-cores", "Duas cores"), k("logo-cafe", "Café"), k("logo-chocolate", "Chocolate"),
        k("logo-caramelo", "Caramelo"), k("logo-bronze", "Bronze"), k("logo-bege-dourado", "Bege dourado", CHOC), k("logo-creme", "Creme", CAFE), k("logo-metalica", "Fundo transparente", "chk")]),
     dict(id="pequeno", n="Para tamanhos pequenos", d="Traço mais grosso para etiqueta, carimbo, menu do site e favicon.", it=[
        k("logo-reforcado-cafe", "Logo reforçada café", "chk"), k("logo-reforcado-creme", "Logo reforçada creme", CAFE), k("monograma-reforcado-cafe", "Símbolo reforçado café", "chk"), k("monograma-reforcado-creme", "Símbolo reforçado creme", CAFE)]),
     dict(id="monograma", n="Monograma", d="O P e o C formam um infinito. Use sozinho onde o nome não cabe.", it=[
        k("monograma-metalico", "Metálico", CREME), k("monograma-metalico-claro", "Metálico claro", CAFE), k("monograma-cafe", "Café"), k("monograma-chocolate", "Chocolate"), k("monograma-bronze", "Bronze"), k("monograma-bege-dourado", "Bege dourado", CHOC), k("monograma-creme", "Creme", CARA)]),
     dict(id="fundos", n="Fundos e foto", d="Artes prontas em 2400 × 1800 e a logo sobre foto, sempre na parte de baixo ou no centro com véu claro.", it=[
        k(f"logo-{x}", n, full=1, pv=f"{P}-logo-{x}.png") for x, n in [("metalica-fundo-papel", "Metálica no papel"), ("metalica-fundo-creme", "Metálica no creme"), ("chocolate-fundo-creme", "Chocolate no creme"), ("cafe-fundo-bege", "Café no bege"), ("creme-fundo-bronze", "Creme no bronze"), ("creme-fundo-caramelo", "Creme no caramelo"), ("bege-fundo-chocolate", "Bege no chocolate"), ("creme-fundo-cafe", "Creme no café"), ("metalica-clara-fundo-cafe", "Metálica no café")]]
        + [dict(f=f"{P}-logo-sobre-foto-escura.jpg", pv=f"{P}-logo-sobre-foto-escura.jpg", t="img", r="1/1", n="Sobre foto escura", bg="#fff", full=1), dict(f=f"{P}-logo-sobre-foto-clara.jpg", pv=f"{P}-logo-sobre-foto-clara.jpg", t="img", r="1/1", n="Sobre foto clara", bg="#fff", full=1)]),
     dict(id="aplicacoes", n="Aplicações", d="Foto de perfil, selos para embalagem, etiqueta e fachada, ícones para os destaques e favicon.", it=[
        k(x, n, "#ECEBE8" if "vazado" not in x and x not in ("selo-cafe", "selo-bronze", "selo-creme", "selo-circular-vazado-cafe") else (CAFE if x == "selo-creme" else "#fff")) for x, n in [
        ("logo-redonda-cafe", "Logo redonda café"), ("logo-redonda-creme", "Logo redonda creme"), ("logo-redonda-bronze", "Logo redonda bronze"), ("logo-redonda-chocolate", "Logo redonda chocolate"),
        ("avatar-cafe", "Avatar café"), ("avatar-creme", "Avatar creme"), ("avatar-chocolate", "Avatar chocolate"), ("avatar-bronze", "Avatar bronze"),
        ("selo-circular-creme", "Selo circular creme"), ("selo-circular-cafe", "Selo circular café"), ("selo-circular-chocolate", "Selo circular chocolate"), ("selo-circular-vazado-cafe", "Selo circular vazado"),
        ("selo-premium-creme", "Selo premium"), ("selo-bronze-no-cafe", "Selo bronze no café"), ("selo-bronze-e-cafe", "Selo café e bronze"), ("selo-creme-no-chocolate", "Selo no chocolate"),
        ("selo-cafe", "Selo café"), ("selo-bronze", "Selo bronze"), ("selo-creme", "Selo creme"),
        ("icone-cafe", "Ícone café"), ("icone-creme", "Ícone creme"), ("icone-bronze", "Ícone bronze"), ("icone-quadrado-cafe", "Favicon café"), ("icone-quadrado-creme", "Favicon creme")]]),
     dict(id="mockups", n="Mockups", d="A marca aplicada em objetos do dia a dia: copo, caneca, caderno, fachada, caixa de entrega, tag, avental, perfil e embrulho.", it=[
        dict(f=x["f"], pv=x["f"], t="img", r="1/1", n=x["n"], bg="#fff", full=1) for x in MK]),
     dict(id="padroes", n="Padrões", d="Para papel de seda, fundo de post, adesivo e forro de caixa.", it=[
        k(f"padrao-{x}", n, full=1, pv=f"{P}-padrao-{x}.png") for x, n in [("bronze-no-cafe", "Bronze no café"), ("caramelo-no-creme", "Caramelo no creme"), ("bege-no-chocolate", "Bege no chocolate")]]),
     dict(id="site", n="Site e link", d="Favicon de 32 px só com o símbolo reforçado, ícones do celular e a prévia que aparece no WhatsApp.", it=[
        dict(f="favicon.png", svg="favicon.svg", pv="favicon.svg", t="img", r="1/1", n="Favicon 32 px", bg="#fff"), dict(f="apple-touch-icon.png", svg="apple-touch-icon.svg", pv="apple-touch-icon.svg", t="img", r="1/1", n="Ícone iPhone 180 px", bg="#fff"),
        dict(f="icone-512.png", svg="icone-512.svg", pv="icone-512.svg", t="img", r="1/1", n="Ícone 512 px", bg="#fff"), dict(f="previa-link.jpg", svg="previa-link.svg", pv="previa-link.jpg", t="img", r="1/1", n="Prévia de link 1200 × 630", bg="#fff", full=1)])]
cores = [["Café profundo", CAFE, "Fundo escuro principal, textos"], ["Marrom chocolate", CHOC, "Fundos e PENTEADEIRAS"], ["Caramelo", CARA, "COUTINHO e rótulos"], ["Bronze", BRONZE, "O metal da marca, detalhes"], ["Bege dourado", BEGE, "Símbolo sobre fundo escuro"], ["Creme", CREME, "Fundo claro e papel"]]
papel = [dict(n="Cartão de visita", s="90 × 50 mm", d="Papel couché 300 g com laminação fosca. Se possível, hot stamping bronze na logo.", pdf=f"{P}-cartao-visita-grafica.pdf", fr=f"{P}-cartao-visita-frente.jpg", vs=f"{P}-cartao-visita-verso.jpg"),
         dict(n="Tag de produto", s="55 × 90 mm", d="Vai pendurada na penteadeira com fita. Papel 300 g, furo de 5 mm no alto.", pdf=f"{P}-tag-produto-grafica.pdf", fr=f"{P}-tag-produto-frente.jpg", vs=f"{P}-tag-produto-verso.jpg"),
         dict(n="Cartão de agradecimento", s="100 × 150 mm", d="Vai na entrega, com os cuidados com a madeira. Papel 250 g, verso sem laminação.", pdf=f"{P}-cartao-agradecimento-grafica.pdf", fr=f"{P}-cartao-agradecimento-frente.jpg", vs=f"{P}-cartao-agradecimento-verso.jpg")]
ALL = sorted(os.listdir(DL))
DATA = dict(posts=posts, vids=vids, M=M, papel=papel, cores=cores, PLAN=PLAN, ALL=ALL)
# ---------- página ----------
s = open(TPL).read()
i = s.index("const DATA=") + len("const DATA="); j = s.index("\n", i)
s = s[:i] + json.dumps(DATA, ensure_ascii=False).replace("<", "\\u003c") + ";" + s[j:]
U = "https://of-s.github.io/nydeprojetos/penteadeiras-coutinho/"
rep = [
 ("<title>Nathalia Matos Lash Design · Manual da marca", "<title>Penteadeiras Coutinho · Manual da marca"),
 ('content="Identidade visual da Nathalia Matos Lash Design: logo, versões, papelaria, feed, carrossel, vídeos e conteúdo."', 'content="Identidade visual e agenda de postagens da Penteadeiras Coutinho: logo, posts, vídeos e papelaria."'),
 ('content="Nathalia Matos · Lash Design"', 'content="Penteadeiras Coutinho"'),
 ('content="Manual da marca com logos, papelaria, feed, carrossel, vídeos e posts."', 'content="App da marca: o que postar hoje, posts prontos, vídeos e todos os arquivos da marca."'),
 ("https://of-s.github.io/nydeprojetos/nathalia-matos/dl/nathalia-matos-previa-link-1200x630.jpg?v=1", U + "dl/previa-link.jpg?v=2"),
 ("https://of-s.github.io/nydeprojetos/nathalia-matos/", U),
 ('content="#232325"', 'content="#2B2118"'),
 ('href="dl/nathalia-matos-favicon-32.png"', 'href="dl/favicon.png"'), ('href="dl/nathalia-matos-apple-touch-icon-180.png"', 'href="dl/apple-touch-icon.png"'),
 ("--gold:#B39250", "--gold:#B58B56"),
 ('<img src="dl/nathalia-matos-monograma-premium.svg" alt="" class="tlogo"><div class="tname"><b>Nathalia Matos</b><span>Lash Design · manual</span></div>', f'<img src="dl/{P}-monograma-metalico.svg" alt="" class="tlogo"><div class="tname"><b>Penteadeiras Coutinho</b><span>manual</span></div>'),
 ("const CATN={conteudo:'Conteúdo',natal:'Natal em prata',anonovo:'Ano Novo',estilos:'Estilos',carrossel:'Carrossel',feed:'Feed da marca',stories:'Stories'};", "const CATN={colecao:'Coleção Dezembro',humor:'Humor',mockups:'Mockups',conteudo:'Conteúdo',editorial:'Estilo revista',datas:'Datas comemorativas',estilos:'Estilos',carrossel:'Carrossel',stories:'Stories',feed:'Feed da marca',som:'Reels',logo:'Logo em movimento',antes:'Antes e depois'};"),
 ("const cats=['conteudo','natal','anonovo','estilos','carrossel','stories','feed'];", "const cats=['colecao','humor','mockups','conteudo','editorial','datas','estilos','carrossel','stories','feed'];"),
 ("${PF==='conteudo'?' · uma por dia, de 29/11 a 31/12':''}", "${PF==='conteudo'?' · a data sugerida aparece na arte':''}"),
 ("['antes','Antes e depois','Modelo, transição, encerramento e etiquetas para montar com os vídeos da Nathalia no CapCut.']", "['antes','Antes e depois','A logo antes e depois, etiquetas e encerramento para montar com os vídeos das penteadeiras no CapCut.']"),
 ('<img src="dl/nathalia-matos-logo-principal-premium.svg" alt="Nathalia Matos Lash Design">', f'<img src="dl/{P}-logo-metalica.svg" alt="Penteadeiras Coutinho">'),
 ("Grafite e prata são a base. O dourado aparece pouco, só nos detalhes. Toque para copiar o código.", "Café e creme são a base. O bronze aparece nos detalhes, como um reflexo de metal. Toque para copiar o código."),
 ("n==='Prata'?'linear-gradient(110deg,#8E8E93,#E4E4E7 50%,#8E8E93)':h", "n==='Bronze'?'linear-gradient(110deg,#89613A,#D8B98A 50%,#89613A)':h"),
 ("""<div class="ty"><div style="font:400 54px/1.1 var(--sig)">Nathalia Matos</div><small>Mrs Saint Delafield · só para o nome</small></div>""", """<div class="ty"><div style="font:400 15px var(--body);letter-spacing:.42em;text-transform:uppercase;color:#89613A">Penteadeiras · Coutinho</div><small>Jost em caixa alta espaçada · rótulos, como no COUTINHO da logo</small></div>"""),
 ("Extensão de cílios, volume brasileiro e lash lifting.", "Penteadeiras com elegância para o seu momento diante do espelho."),
 ("""<li><b>Respiro:</b> deixe espaço livre em volta do logo, do tamanho de um quarto da altura do N.</li><li><b>Tamanho mínimo:</b> 3 cm no impresso e 180 px na tela. Abaixo disso, use o traço reforçado ou o monograma.</li><li><b>Não faça:</b> esticar, girar, mudar as cores, colocar sombra ou usar a versão escura em fundo escuro.</li><li><b>Sobre foto:</b> o logo fica sempre embaixo, nunca sobre o rosto.</li>""",
  """<li><b>Respiro:</b> deixe espaço livre em volta da logo, do tamanho da letra P de PENTEADEIRAS.</li><li><b>Tamanho mínimo:</b> 3 cm no impresso e 120 px na tela. Abaixo disso, use a versão reforçada ou só o símbolo.</li><li><b>Não faça:</b> esticar, girar, trocar as cores, colocar sombra ou usar a versão escura em fundo escuro.</li><li><b>Sobre foto:</b> a logo fica na parte de baixo ou no centro com véu claro, nunca sobre a peça principal.</li>"""),
 ("nathalia-matos-identidade.zip", "penteadeiras-coutinho-identidade.zip"),
]
for a, b in rep:
    if a not in s: print("NÃO ACHEI:", a[:70]); continue
    s = s.replace(a, b)
s = re.sub(r"const CATN=\{[^}]*\};", "const CATN={colecao:'Coleção Dezembro',humor:'Humor',mockups:'Mockups',conteudo:'Conteúdo',editorial:'Estilo revista',datas:'Datas comemorativas',estilos:'Estilos',carrossel:'Carrossel',stories:'Stories',feed:'Feed da marca',som:'Reels',logo:'Logo em movimento',antes:'Antes e depois'};", s)
s = re.sub(r"const cats=\[[^\]]*\];", "const cats=['colecao','humor','mockups','conteudo','editorial','datas','estilos','carrossel','stories','feed'];", s)
s = re.sub(r"PF==='conteudo'\?'[^']*':''", "PF==='conteudo'?' · a data sugerida aparece na arte':PF==='colecao'?' · poste do Nº 01 ao 12, na ordem, para formar o mosaico':''", s)
# filtro "Todos": todos os posts num lugar só, e a aba abre nele
s = s.replace("let PF='conteudo';", "let PF='todos';")
s = s.replace("const list=DATA.posts.filter(x=>x.c===PF)", "const list=DATA.posts.filter(x=>PF==='todos'||x.c===PF)")
s = s.replace("${DATA.posts.filter(x=>x.c===c).length}", "${c==='todos'?DATA.posts.length:DATA.posts.filter(x=>x.c===c).length}")
s = s.replace("const CATN={", "const CATN={todos:'Todos',", 1)
s = s.replace("const cats=['", "const cats=['todos','", 1)
s = re.sub(r"const SPECIAL=\{[^}]*\};", "const SPECIAL={" + ",".join(f"'{x['d']}':1" for x in sorted(fixed.values(), key=lambda v: v['d'][3:]+v['d'][:2])) + "};", s)
open(f"{D}/index.html", "w").write(s)
print(len(posts), "posts", len(vids), "vídeos", len(PLAN), "dias", len(ALL), "arquivos")
