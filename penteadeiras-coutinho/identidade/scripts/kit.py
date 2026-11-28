"""Monta a página publicada (folha de variações + feed + kit do site) em scratchpad/kit."""
import os, shutil, sys, html as H_
from PIL import Image
from brand import *
R = os.path.abspath(f"{H}/../..")
K = sys.argv[1]; PAGES = len(sys.argv) > 2 and sys.argv[2] == 'pages'; DL = f"{K}/dl"
shutil.rmtree(K, ignore_errors=True); os.makedirs(DL)
for f in os.listdir(f"{R}/marca"): shutil.copy(f"{R}/marca/{f}", DL)
for sub in ("movimento", "posteres"):
    if os.path.isdir(f"{R}/{sub}"):
        for f in os.listdir(f"{R}/{sub}"): shutil.copy(f"{R}/{sub}/{f}", DL)
for f in os.listdir(f"{R}/site"):
    if f != "head.html": shutil.copy(f"{R}/site/{f}", DL)
FEED = []
for f in sorted(os.listdir(f"{R}/feed")):
    j = f.replace(".png", ".jpg"); Image.open(f"{R}/feed/{f}").convert("RGB").save(f"{DL}/{j}", quality=92); FEED.append(j)
shutil.copy("/root/.claude/skills/synced/869aadc7-ac78-4843-9a9e-cff775da3181_095b9031-0f7c-42da-8519-c51c9db12a79/criacao-de-logos/scripts/jszip.min.js", f"{K}/jszip.min.js")
P = "penteadeiras-coutinho-"
def btns(*files): return '<div class="dl">' + "".join(f'<button class="dlb" data-file="{f}">↓ {f.rsplit(".",1)[1].upper()}</button>' for f in files) + "</div>"
def tile(bg, img, label, sub, files, size="md", extra=""):
    return (f'<figure class="tile {extra}"><div class="stage" style="background:{bg}"><img class="{size}" src="dl/{img}" alt="{H_.escape(label)}">{btns(*files)}</div>'
            f'<figcaption><b>{label}</b><span>{sub}</span></figcaption></figure>')
def L(n): return (f"{P}logo-{n}.png", f"{P}logo-{n}.svg")
CHK = "repeating-conic-gradient(#efe6d6 0 25%,#f8f2e8 0 50%) 0 0/18px 18px"
sec = []
sec.append(f'''<section id="principal"><p class="eyebrow">logo principal</p><h2>a assinatura <b>completa</b></h2>
<p class="lead">A versão metálica é a principal: o PC em bronze com brilho suave, PENTEADEIRAS em chocolate e COUTINHO em caramelo. A versão clara vale para fundos escuros.</p>
<div class="grid g2">
{tile(CREME, f"{P}logo-metalica.svg", "Metálica", "Sobre creme · principal", L("metalica")+(f"{P}logo-metalica-fundo-creme.png",), "lg", "big")}
{tile(CAFE, f"{P}logo-metalica-clara.svg", "Metálica clara", "Sobre café profundo", L("metalica-clara")+(f"{P}logo-metalica-clara-fundo-cafe.png",), "lg", "big")}
</div></section>''')
chap = [("duas-cores", "Duas cores", "Caramelo, chocolate e bronze", PAPEL), ("cafe", "Café profundo", "#2B2118 · gravação e carimbo", PAPEL),
        ("chocolate", "Marrom chocolate", "#59402B", PAPEL), ("caramelo", "Caramelo", "#89613A", PAPEL), ("bronze", "Bronze", "#B58B56 · hot stamping", PAPEL),
        ("bege-dourado", "Bege dourado", "#D8B98A · sobre escuro", CHOC), ("creme", "Creme", "#F3E8D3 · sobre escuro", CAFE)]
sec.append(f'''<section id="chapadas"><p class="eyebrow">versões chapadas</p><h2>uma cor, <b>sem degradê</b></h2>
<p class="lead">Para gravar na madeira, bordar, carimbar, recortar em adesivo ou imprimir em uma cor só. Fundo transparente, 3000 px.</p>
<div class="grid g4">{"".join(tile(bg, f"{P}logo-{n}.svg", lb, sb, L(n)) for n, lb, sb, bg in chap)}
{tile(CHK, f"{P}logo-metalica.svg", "Fundo transparente", "Confira antes de aplicar", L("metalica"))}</div></section>''')
fundos = [("metalica-fundo-papel", "Metálica no papel", PAPEL), ("chocolate-fundo-creme", "Chocolate no creme", CREME), ("cafe-fundo-bege", "Café no bege dourado", BEGE),
          ("creme-fundo-bronze", "Creme no bronze", BRONZE), ("creme-fundo-caramelo", "Creme no caramelo", CARA), ("bege-fundo-chocolate", "Bege no chocolate", CHOC),
          ("creme-fundo-cafe", "Creme no café", CAFE), ("metalica-clara-fundo-cafe", "Metálica no café", CAFE)]
sec.append(f'''<section id="fundos"><p class="eyebrow">com fundo</p><h2>a paleta <b>inteira</b></h2>
<p class="lead">Artes prontas em 2400 × 1800 para posts, apresentações e capas.</p>
<div class="grid g4">{"".join(f'<figure class="tile"><div class="stage full"><img src="dl/{P}logo-{n}.png" alt="{lb}">{btns(f"{P}logo-{n}.png", f"{P}logo-{n}.svg")}</div><figcaption><b>{lb}</b><span>2400 × 1800</span></figcaption></figure>' for n, lb, bg in fundos)}</div></section>''')
mon = [("metalico", "Metálico", CREME), ("metalico-claro", "Metálico claro", CAFE), ("cafe", "Café", PAPEL), ("chocolate", "Chocolate", PAPEL),
       ("bronze", "Bronze", PAPEL), ("bege-dourado", "Bege dourado", CHOC), ("creme", "Creme", CARA)]
apl = [("avatar-cafe", "Perfil café", "Instagram e WhatsApp"), ("avatar-creme", "Perfil creme", "Foto de perfil clara"), ("avatar-chocolate", "Perfil chocolate", "Destaques"),
       ("selo-vazado-bronze", "Selo bronze", "Etiqueta e lacre"), ("selo-vazado-cafe", "Selo café", "Carimbo"), ("icone-quadrado-cafe", "Ícone café", "Aplicativo e site"),
       ("icone-quadrado-creme", "Ícone creme", "Sobre fundo escuro")]
sec.append(f'''<section id="monograma"><p class="eyebrow">monograma</p><h2>o símbolo <b>PC infinito</b></h2>
<p class="lead">O P e o C formam um infinito. Use sozinho onde o nome não cabe: perfil, etiqueta, gravação na peça, embalagem e ícone.</p>
<div class="grid g4">{"".join(tile(bg, f"{P}monograma-{n}.svg", lb, "2048 px", (f"{P}monograma-{n}.png", f"{P}monograma-{n}.svg"), "mono") for n, lb, bg in mon)}

<figure class="tile"><div class="stage" style="background:{CREME}"><div class="ig"><img src="dl/{P}avatar-cafe.png" alt=""><div><b>penteadeirascoutinho</b><span>Penteadeiras · atendimento personalizado</span></div></div></div><figcaption><b>Como fica no perfil</b><span>Simulação do Instagram</span></figcaption></figure>
</div></section>''')
APLIC = [("logo-redonda-cafe", "Logo redonda café"), ("logo-redonda-creme", "Logo redonda creme"), ("logo-redonda-bronze", "Logo redonda bronze"), ("logo-redonda-chocolate", "Logo redonda chocolate"),
         ("avatar-cafe", "Avatar café"), ("avatar-creme", "Avatar creme"), ("avatar-chocolate", "Avatar chocolate"), ("avatar-bronze", "Avatar bronze"),
         ("selo-premium-creme", "Selo premium"), ("selo-bronze-no-cafe", "Selo bronze no café"), ("selo-bronze-e-cafe", "Selo café e bronze"), ("selo-creme-no-chocolate", "Selo no chocolate"),
         ("selo-cafe", "Selo café"), ("selo-bronze", "Selo bronze"), ("selo-creme", "Selo creme"), ("selo-circular-creme", "Selo circular creme"),
         ("selo-circular-cafe", "Selo circular café"), ("selo-circular-chocolate", "Selo circular chocolate"), ("selo-circular-vazado-cafe", "Selo circular vazado"), ("icone-cafe", "Ícone café"),
         ("icone-creme", "Ícone creme"), ("icone-bronze", "Ícone bronze"), ("icone-quadrado-cafe", "Favicon café"), ("icone-quadrado-creme", "Favicon creme")]
def card(n, lb):
    dark = n in ("selo-creme",)
    return (f'<figure class="card"><div class="cimg"{" style=\"background:"+CAFE+"\"" if dark else ""}><img src="dl/{P}{n}.svg" alt="{lb}"></div>'
            f'<figcaption><span>{lb}</span><span class="cb"><button class="dlb" data-file="{P}{n}.png">↓ PNG</button><button class="dlb" data-file="{P}{n}.svg">↓ SVG</button></span></figcaption></figure>')
sec.append(f'''<section id="redondos"><p class="eyebrow">perfil, selos e ícones</p><h2>aplicações <b>redondas e quadradas</b></h2>
<p class="lead">Foto de perfil, selo para embalagem, etiqueta e fachada, ícones para os destaques do Instagram e favicon do site. Todas em 2048 px.</p>
<div class="cards">{"".join(card(n, lb) for n, lb in APLIC)}</div></section>''')
MOV = [("desenho", "Desenho", "O contorno do PC se desenha e ganha o bronze"), ("mascara", "Máscara", "As letras sobem uma a uma"), ("brilho", "Brilho", "Um reflexo atravessa o bronze, como num espelho"),
       ("cores", "Cores", "A paleta passa no ritmo"), ("selo", "Selo", "O anel se desenha e o texto gira"), ("cortina", "Cortina", "O painel café sobe e revela a logo")]
def vid(name, lb, sb, ratio):
    return (f'<figure class="tile"><div class="stage vid" style="aspect-ratio:{ratio}"><video src="dl/{name}.mp4" poster="dl/{name}.jpg" autoplay muted loop playsinline preload="metadata"></video>{btns(name+".mp4")}</div>'
            f'<figcaption><b>{lb}</b><span>{sb}</span></figcaption></figure>')
sec.append(f'''<section id="movimento"><p class="eyebrow">logo em movimento</p><h2>a marca <b>ganha vida</b></h2>
<p class="lead">Seis animações curtas, sem som, para abrir Reels e Stories (9:16) ou postar no feed (4:5). Use como abertura ou encerramento dos vídeos das penteadeiras.</p>
<div class="seg" role="tablist"><button class="on" data-r="916">Reels e Stories · 9:16</button><button data-r="45">Feed · 4:5</button></div>
<div class="grid g3 r916">{"".join(vid(f"{P}movimento-{k}", lb, sb, "9/16") for k, lb, sb in MOV)}</div>
<div class="grid g3 r45" hidden>{"".join(vid(f"{P}movimento-{k}-4x5", lb, sb, "4/5") for k, lb, sb in MOV)}</div></section>''')
PT = {"cabe-no-seu-espaco": "Cabe no seu espaço", "luz-certa": "Luz certa, maquiagem perfeita", "peca-de-destaque": "A peça que transforma o quarto", "tudo-no-lugar": "Tudo no seu lugar"}
POST = sorted(f for f in os.listdir(DL) if "poster" in f and f.endswith(".png"))
if POST:
    sec.append(f'''<section id="posteres"><p class="eyebrow">pôsteres · feitos no Canva</p><h2>conteúdo sobre <b>penteadeiras</b></h2>
<p class="lead">Pôsteres com temas que estão em alta: a penteadeira como peça de destaque do quarto, espelho com luz LED, organização com gavetas e modelos suspensos para espaços pequenos. Dá para editar os textos no Canva.</p>
<div class="grid g4">{"".join(f'<figure class="tile"><div class="stage full" style="aspect-ratio:auto"><img src="dl/{f}" alt="Pôster">{btns(f)}</div><figcaption><b>{PT.get(f.split("poster-")[1].rsplit(".",1)[0], "Pôster")}</b><span>Pôster vertical</span></figcaption></figure>' for f in POST)}</div></section>''')
sec.append(f'''<section id="feed"><p class="eyebrow">feed de apresentação · 4:5</p><h2>12 artes <b>prontas</b></h2>
<p class="lead">Toque numa arte para ver grande e salvar. No perfil, a última postada aparece primeiro: para ficar igual a esta grade, poste da 12 até a 1.</p>
<div class="feedbar"><button class="dlb big" id="saveAll">↓ Salvar as 12 artes</button><span id="saveMsg"></span></div>
<div class="feed">{"".join(f'<button class="post" data-i="{i}"><img src="dl/{f}" alt="Arte {i+1}"></button>' for i, f in enumerate(FEED))}</div></section>''')
sec.append(f'''<section id="site"><p class="eyebrow">kit para o site</p><h2>ícones e <b>prévia de link</b></h2>
<p class="lead">O favicon usa só o símbolo, com traço reforçado para continuar legível em 32 px. A prévia aparece quando o link do site é enviado no WhatsApp, no Instagram ou no Facebook.</p>
<div class="grid g2">
<figure class="tile"><div class="stage full"><img src="dl/previa-link.jpg" alt="Prévia de link">{btns("previa-link.jpg", "previa-link.svg")}</div><figcaption><b>Prévia de link</b><span>1200 × 630</span></figcaption></figure>
<figure class="tile"><div class="stage" style="background:{CREME}"><div class="tab"><div class="dots"><i></i><i></i><i></i></div><div class="chip"><img src="dl/favicon.png" alt="">Penteadeiras Coutinho</div></div>
<div class="favs"><img src="dl/icone-512.png" style="width:96px;border-radius:22px" alt=""><img src="dl/apple-touch-icon.png" style="width:64px;border-radius:14px" alt=""><img src="dl/favicon.png" style="width:32px" alt=""><img src="dl/favicon.png" style="width:16px" alt=""></div>
{btns("favicon.png", "favicon.svg", "apple-touch-icon.png", "icone-512.png")}</div><figcaption><b>Favicon e ícones</b><span>32 px na aba · 180 px iPhone · 512 px Android</span></figcaption></figure>
</div></section>''')
sec.append(f'''<section id="regras"><p class="eyebrow">regras de uso</p><h2>respiro e <b>tamanho mínimo</b></h2>
<div class="grid g2">
<figure class="tile"><div class="stage" style="background:{PAPEL}"><div class="clear"><img src="dl/{P}logo-metalica.svg" alt=""></div></div><figcaption><b>Área de proteção</b><span>Deixe livre ao redor a altura da letra P de PENTEADEIRAS</span></figcaption></figure>
<figure class="tile"><div class="stage" style="background:{PAPEL}"><div class="mins"><div><img src="dl/{P}logo-cafe.svg" style="width:120px" alt=""><span>logo · mín. 120 px</span></div><div><img src="dl/{P}monograma-cafe.svg" style="width:40px" alt=""><span>símbolo · mín. 24 px</span></div></div></div><figcaption><b>Tamanho mínimo</b><span>Abaixo disso, COUTINHO deixa de ser lido</span></figcaption></figure>
</div><p class="eyebrow mt">evite</p><div class="grid g4">
<figure class="tile no"><div class="stage" style="background:{PAPEL}"><img class="md" style="transform:scaleX(1.4) scaleY(.75)" src="dl/{P}logo-metalica.svg" alt=""></div><figcaption><b>Não distorcer</b><span>Mantenha a proporção</span></figcaption></figure>
<figure class="tile no"><div class="stage" style="background:{PAPEL}"><img class="md" style="transform:rotate(-14deg)" src="dl/{P}logo-metalica.svg" alt=""></div><figcaption><b>Não girar</b><span>Sempre na horizontal</span></figcaption></figure>
<figure class="tile no"><div class="stage" style="background:{PAPEL}"><img class="md" style="filter:hue-rotate(170deg) saturate(2)" src="dl/{P}logo-caramelo.svg" alt=""></div><figcaption><b>Não trocar as cores</b><span>Só tons da paleta</span></figcaption></figure>
<figure class="tile no"><div class="stage" style="background:{CARA}"><img class="md" src="dl/{P}logo-chocolate.svg" alt=""></div><figcaption><b>Sem contraste</b><span>Chocolate sobre caramelo some</span></figcaption></figure>
</div></section>''')
sw = [(CREME, CAFE), (BEGE, CAFE), (BRONZE, CAFE), (CARA, CREME), (CHOC, CREME), (CAFE, CREME)]
sec.append(f'''<section id="paleta"><p class="eyebrow">cores e tipografia</p><h2>a paleta <b>café e bronze</b></h2>
<div class="swatches">{"".join(f'<button class="sw" data-copy="{c}" style="background:{c};color:{t}"><b>{NOMES[c]}</b><span>{c}</span></button>' for c, t in sw)}</div>
<p class="hint">Toque numa cor para copiar o código.</p>
<div class="type"><div><p class="eyebrow">fonte · Jost</p><p class="t1">o seu momento diante do espelho <b>merece elegância.</b></p><p class="t2">Light (300) para textos · Medium (500) para destaques · caixa alta espaçada para rótulos, como no COUTINHO</p></div>
<div><p class="eyebrow">rótulos</p><p class="t3">PENTEADEIRAS · COUTINHO</p><p class="t2">Letras maiúsculas com espaçamento largo, sempre em caramelo ou chocolate</p></div></div></section>''')
CSS = f"""
:root{{--paper:{PAPEL};--creme:{CREME};--bege:{BEGE};--bronze:{BRONZE};--cara:{CARA};--choc:{CHOC};--cafe:{CAFE};--line:#eadfcc;color-scheme:light}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--paper);color:var(--cafe);font-family:Jost,'Helvetica Neue',Arial,sans-serif;font-weight:300;-webkit-font-smoothing:antialiased}}
b{{font-weight:500}} button{{font:inherit;color:inherit;border:0;background:none;cursor:pointer}}
.wrap{{max-width:1200px;margin:0 auto;padding-left:max(18px,env(safe-area-inset-left,0px));padding-right:max(18px,env(safe-area-inset-right,0px));padding-block:0 80px}}
.top{{display:flex;justify-content:space-between;align-items:center;padding-block:24px}}
.top img{{width:150px}}
.eyebrow{{font-size:11px;letter-spacing:.32em;text-transform:uppercase;color:var(--cara);font-weight:400}}
.hero{{background:var(--cafe);color:var(--creme);border-radius:28px;padding:52px 40px;display:grid;grid-template-columns:1.1fr 1fr;gap:28px;align-items:center}}
.hero h1{{font-weight:300;font-size:clamp(34px,5.6vw,60px);line-height:1.04;letter-spacing:-.02em;margin-top:14px;text-wrap:balance}}
.hero h1 b{{color:var(--bege)}}
.hero .lead{{color:rgba(243,232,211,.75);margin:18px 0 0}}
.hero .art img{{width:100%}}
.all{{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:24px}}
.all span{{font-size:12px;color:rgba(243,232,211,.6)}}
nav{{display:flex;gap:8px;flex-wrap:wrap;margin:22px 0 4px}}
nav a{{font-size:12px;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;color:var(--choc);border:1px solid var(--line);border-radius:999px;padding:8px 14px;background:#fff}}
section{{padding-block:56px 8px;border-top:1px solid var(--line);margin-top:40px}}
h2{{font-weight:300;font-size:clamp(28px,4vw,42px);line-height:1.08;letter-spacing:-.02em;margin:10px 0 10px;text-wrap:balance}}
h2 b{{color:var(--cara)}}
.lead{{max-width:620px;font-size:16px;line-height:1.6;color:var(--choc);margin-bottom:24px}}
.mt{{margin:34px 0 12px}}
.grid{{display:grid;gap:14px}}
.g2{{grid-template-columns:repeat(2,minmax(0,1fr))}} .g4{{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-width:900px){{.g4{{grid-template-columns:repeat(2,minmax(0,1fr))}}.hero{{grid-template-columns:1fr}}}}
@media(max-width:560px){{.g2{{grid-template-columns:1fr}}.hero{{padding:36px 22px}}}}
.g3{{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:700px){{.g3{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
.stage.vid{{background:#000}} .stage.vid video{{width:100%;height:100%;object-fit:cover;display:block}}
.stage img.round{{width:62%}}
.cards{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}}
@media(max-width:900px){{.cards{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
.card{{background:#fff;border:1px solid var(--line);border-radius:6px;overflow:hidden;min-width:0}}
.cimg{{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;border-bottom:1px solid var(--line)}}
.cimg img{{height:78%;width:auto}}
.card figcaption{{flex-direction:row;align-items:center;justify-content:space-between;gap:8px;padding:10px;flex-wrap:wrap;font-size:12px;color:var(--choc)}}
.cb{{display:flex;gap:6px}} .card .dlb{{box-shadow:none;border-radius:4px;padding:5px 9px;background:#fff}}
.grid[hidden]{{display:none!important}}
.seg{{display:inline-flex;gap:4px;background:var(--creme);border-radius:999px;padding:4px;margin-bottom:16px}}
.seg button{{padding:9px 16px;border-radius:999px;font-size:12px;letter-spacing:.08em;color:var(--choc)}}
.seg button.on{{background:var(--cafe);color:var(--creme)}}
.tile{{min-width:0}}
.stage{{position:relative;aspect-ratio:4/3;max-width:100%;border-radius:18px;display:flex;align-items:center;justify-content:center;overflow:hidden;border:1px solid rgba(43,33,24,.07)}}
.big .stage{{aspect-ratio:16/10}}
.stage.full img{{width:100%;height:100%;object-fit:cover}}
.stage img.lg{{width:min(66%,460px)}} .stage img.md{{width:66%}} .stage img.mono{{width:58%}} .stage img.badge{{width:50%}}
figcaption{{display:flex;flex-direction:column;gap:2px;padding:10px 4px 0;font-size:13px}}
figcaption span{{color:var(--cara)}}
.dl{{position:absolute;right:10px;bottom:10px;display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end;z-index:2}}
.dlb{{display:inline-flex;align-items:center;border-radius:999px;padding:7px 12px;font-size:11px;font-weight:500;letter-spacing:.06em;background:rgba(251,246,238,.94);color:var(--cafe);border:1px solid rgba(43,33,24,.14);box-shadow:0 6px 16px -8px rgba(0,0,0,.35)}}
.dlb:hover,.dlb:focus-visible{{background:var(--cafe);color:var(--creme);outline:none}}
.dlb.busy{{opacity:.5;pointer-events:none}}
.dlb.big{{padding:12px 20px;font-size:12px;letter-spacing:.14em;text-transform:uppercase}}
.hero .dlb.big{{background:var(--bege);color:var(--cafe);border:0}}
.ig{{display:flex;align-items:center;gap:14px;background:#fff;border-radius:16px;padding:14px 16px;width:88%}}
.ig img{{width:58px;flex:none}} .ig b{{display:block;font-size:14px}} .ig span{{font-size:11px;color:var(--cara)}}
.feedbar{{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-bottom:16px}}
.feedbar span{{font-size:13px;color:var(--cara)}}
.feedbar .dlb.big{{background:var(--cafe);color:var(--creme);border:0}}
.feed{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;max-width:720px}}
.post{{display:block;aspect-ratio:4/5;overflow:hidden}} .post img{{width:100%;height:100%;object-fit:cover;display:block;transition:transform .4s}}
.post:hover img{{transform:scale(1.03)}}
.tab{{position:absolute;top:14px;left:14px;right:14px;display:flex;align-items:center;gap:12px;background:#fff;border-radius:12px;padding:8px 10px}}
.dots{{display:flex;gap:5px}} .dots i{{width:8px;height:8px;border-radius:50%;background:var(--line)}}
.chip{{display:flex;align-items:center;gap:8px;font-size:12px;background:var(--paper);border-radius:8px;padding:5px 10px}} .chip img{{width:16px}}
.favs{{display:flex;align-items:flex-end;gap:18px;margin-top:30px}}
.clear{{width:70%;padding:6%;outline:1px dashed var(--bronze)}} .clear img{{width:100%;display:block}}
.mins{{display:flex;align-items:flex-end;gap:40px}} .mins div{{display:flex;flex-direction:column;align-items:center;gap:10px;font-size:11px;color:var(--cara)}}
.no .stage::after{{content:'✕';position:absolute;top:10px;right:12px;width:26px;height:26px;border-radius:50%;background:var(--cafe);color:var(--creme);display:flex;align-items:center;justify-content:center;font-size:12px}}
.swatches{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px;margin-top:20px}}
@media(max-width:700px){{.swatches{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
.sw{{aspect-ratio:1;border-radius:18px;padding:14px;display:flex;flex-direction:column;justify-content:flex-end;align-items:flex-start;text-align:left;border:1px solid rgba(43,33,24,.08)}}
.sw b{{font-size:14px}} .sw span{{font-size:12px;letter-spacing:.06em;opacity:.8}}
.hint{{font-size:12px;color:var(--cara);margin-top:8px}}
.type{{display:grid;grid-template-columns:1.4fr 1fr;gap:14px;margin-top:18px}}
@media(max-width:800px){{.type{{grid-template-columns:1fr}}}}
.type>div{{background:var(--creme);border-radius:20px;padding:26px;min-width:0}}
.t1{{font-size:clamp(26px,4vw,38px);line-height:1.1;letter-spacing:-.015em;margin:14px 0 10px}} .t1 b{{color:var(--cara)}}
.t2{{font-size:13px;color:var(--choc)}} .t3{{font-size:16px;letter-spacing:.42em;margin:20px 0 12px;color:var(--cara)}}
.viewer[hidden]{{display:none}}
.viewer{{position:fixed;inset:0;background:rgba(43,33,24,.94);z-index:60;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;padding:calc(20px + env(safe-area-inset-top,0px)) max(16px,env(safe-area-inset-right,0px)) calc(20px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px))}}
.viewer img{{max-height:74vh;max-width:100%;border-radius:6px}}
.vbar{{display:flex;gap:10px;align-items:center}}
.vbar button{{color:var(--creme);border:1px solid rgba(243,232,211,.35);border-radius:999px;padding:10px 16px;font-size:12px;letter-spacing:.12em;text-transform:uppercase}}
.vbar .save{{background:var(--bege);color:var(--cafe);border:0}}
.toast{{position:fixed;left:50%;bottom:calc(20px + env(safe-area-inset-bottom,0px));transform:translateX(-50%) translateY(20px);opacity:0;transition:.35s;background:var(--cafe);color:var(--creme);border-radius:999px;padding:11px 18px;font-size:13px;z-index:70;max-width:calc(100% - 32px);text-align:center}}
.toast.on{{opacity:1;transform:translateX(-50%) translateY(0)}}
footer{{margin-top:56px;padding-top:20px;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:12px;color:var(--cara)}}
@media (prefers-reduced-motion:reduce){{*{{transition:none!important}}}}
"""
ALL = sorted(os.listdir(DL))
import json
SCRIPT = """<div class="toast" id="toast" role="status" aria-live="polite"></div>
<div class="viewer" id="viewer" hidden><img id="vimg" alt=""><div class="vbar"><button id="vprev" aria-label="Anterior">‹</button><button class="save" id="vsave">↓ Salvar arte</button><button id="vnext" aria-label="Próxima">›</button><button id="vclose">Fechar</button></div></div>
<script src="jszip.min.js"></script>
<script>
(function(){
var FEED=__FEED__, ALL=__ALL__;
var tEl=document.getElementById('toast'),tt;
function toast(m){tEl.textContent=m;tEl.classList.add('on');clearTimeout(tt);tt=setTimeout(function(){tEl.classList.remove('on')},2800)}
var ready=(window.claude&&window.claude.use)?window.claude.use('downloads').catch(function(){return null}):Promise.resolve(null);
function err(e){var c=e&&e.code;if(c==='declined')return 'declined';
 if(c==='host_unavailable'||c==='unavailable')toast('Abra esta página no navegador ou no computador para salvar.');
 else if(c==='rate_limited')toast('Aguarde um instante e toque de novo.');else toast('Não foi possível salvar agora.');return 'err'}
function save(f,btn){return ready.then(function(dl){
 if(!dl){var a=document.createElement('a');a.href='dl/'+f;a.download=f;document.body.appendChild(a);a.click();a.remove();toast('Baixando: '+f);return 'ok'}
 if(btn)btn.classList.add('busy');
 return fetch('dl/'+f).then(function(r){return r.blob()}).then(function(b){return dl.save({filename:f,data:b})})
  .then(function(){toast('Pronto: '+f);return 'ok'}).catch(err).finally(function(){if(btn)btn.classList.remove('busy')})})}
document.querySelectorAll('button.dlb[data-file]').forEach(function(b){b.addEventListener('click',function(){save(b.getAttribute('data-file'),b)})});
// salvar as 12 artes, uma por uma
var msg=document.getElementById('saveMsg'),saving=false,next=0;
document.getElementById('saveAll').addEventListener('click',function(){
 if(saving)return;saving=true;
 (function step(){ if(next>=FEED.length){msg.textContent='As 12 artes foram salvas.';saving=false;next=0;return}
  msg.textContent='Salvando '+(next+1)+' de '+FEED.length+'…';
  save(FEED[next]).then(function(r){ if(r==='declined'||r==='err'){msg.textContent='Parou na arte '+(next+1)+'. Toque de novo para continuar.';saving=false;return}
   next++;step()})})()});
// zip com tudo (computador)
var zb=document.getElementById('zipAll');
zb.addEventListener('click',function(){ if(!window.JSZip){toast('Não foi possível montar o arquivo .zip.');return}
 zb.classList.add('busy');toast('Juntando '+ALL.length+' arquivos…');var z=new JSZip();
 Promise.all(ALL.map(function(f){return fetch('dl/'+f).then(function(r){return r.blob()}).then(function(b){z.file(f,b)})}))
 .then(function(){return z.generateAsync({type:'blob'})})
 .then(function(blob){return ready.then(function(dl){if(!dl){var u=URL.createObjectURL(blob),a=document.createElement('a');a.href=u;a.download='penteadeiras-coutinho-marca.zip';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},4000);return}
   return dl.save({filename:'penteadeiras-coutinho-marca.zip',data:blob}).then(function(){toast('Pronto: penteadeiras-coutinho-marca.zip')})})})
 .catch(err).finally(function(){zb.classList.remove('busy')})});
// visualizador do feed
var v=document.getElementById('viewer'),vi=document.getElementById('vimg'),cur=0;
function show(i){cur=(i+FEED.length)%FEED.length;vi.src='dl/'+FEED[cur];vi.alt='Arte '+(cur+1);v.hidden=false}
document.querySelectorAll('.post').forEach(function(p){p.addEventListener('click',function(){show(+p.getAttribute('data-i'))})});
document.getElementById('vprev').onclick=function(){show(cur-1)};document.getElementById('vnext').onclick=function(){show(cur+1)};
document.getElementById('vclose').onclick=function(){v.hidden=true};
document.getElementById('vsave').onclick=function(){save(FEED[cur],this)};
var sx=null;v.addEventListener('touchstart',function(e){sx=e.touches[0].clientX},{passive:true});
v.addEventListener('touchend',function(e){if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)show(cur+(dx<0?1:-1));sx=null});
document.addEventListener('keydown',function(e){if(v.hidden)return;if(e.key==='Escape')v.hidden=true;if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
// alternar 9:16 e 4:5
document.querySelectorAll('.seg button').forEach(function(b){b.addEventListener('click',function(){document.querySelectorAll('.seg button').forEach(function(x){x.classList.toggle('on',x===b)});
 var r=b.getAttribute('data-r');document.querySelector('.r916').hidden=r!=='916';document.querySelector('.r45').hidden=r!=='45'})});
// copiar cor
document.querySelectorAll('.sw').forEach(function(s){s.addEventListener('click',function(){var c=s.getAttribute('data-copy');
 try{navigator.clipboard.writeText(c).then(function(){toast('Cor '+c+' copiada')},function(){toast(c)})}catch(e){toast(c)}})});
})();
</script>""".replace("__FEED__", json.dumps(FEED)).replace("__ALL__", json.dumps(ALL))
page = f'''<title>Penteadeiras Coutinho</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&display=swap">
<style>{CSS}</style>
<div class="wrap">
<div class="top"><img src="dl/{P}logo-metalica.svg" alt="Penteadeiras Coutinho"><span class="eyebrow">identidade visual · 2026</span></div>
<div class="hero"><div><p class="eyebrow" style="color:var(--bege)">manual de marca</p><h1>uma marca, <b>muitas formas</b></h1>
<p class="lead">Todas as versões da Penteadeiras Coutinho nas cores da marca. Toque em <b>↓ PNG</b> (imagem em alta, até 3000 px) ou <b>↓ SVG</b> (vetor, qualidade infinita) para salvar. No celular, escolha “Salvar Imagem” ou “Salvar em Arquivos”.</p>
<div class="all"><button class="dlb big" id="zipAll">↓ Baixar tudo (.zip)</button><span>{len(ALL)} arquivos · melhor no computador</span></div></div>
<div class="art"><img src="dl/{P}logo-metalica-clara.svg" alt=""></div></div>
<nav><a href="#principal">Principal</a><a href="#chapadas">Uma cor</a><a href="#fundos">Com fundo</a><a href="#monograma">Monograma</a><a href="#redondos">Perfil e selos</a><a href="#movimento">Movimento</a><a href="#posteres">Pôsteres</a><a href="#feed">Feed</a><a href="#site">Site</a><a href="#regras">Regras</a><a href="#paleta">Paleta</a></nav>
{"".join(sec)}
<footer><span>Penteadeiras Coutinho · identidade visual</span><span>NYDE Creative</span></footer>
</div>{SCRIPT}'''
if PAGES:
    U = "https://of-s.github.io/nydeprojetos/penteadeiras-coutinho/"
    head = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Identidade visual da Penteadeiras Coutinho: logo, versões, monograma, feed e kit do site.">
<meta property="og:title" content="Penteadeiras Coutinho"><meta property="og:description" content="Manual da marca com logos, monograma, feed e kit do site para baixar.">
<meta property="og:image" content="{U}dl/previa-link.jpg?v=1"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:url" content="{U}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#2B2118">
<link rel="icon" type="image/png" sizes="32x32" href="dl/favicon.png"><link rel="apple-touch-icon" sizes="180x180" href="dl/apple-touch-icon.png">
<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
</head><body>'''
    page = head + page + "</body></html>"
open(f"{K}/index.html", "w").write(page)
print(len(ALL), "arquivos", round(sum(os.path.getsize(f"{DL}/{f}") for f in ALL)/1e6, 1), "MB")
