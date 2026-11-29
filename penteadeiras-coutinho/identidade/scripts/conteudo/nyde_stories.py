"""Stories 9:16 para a NYDE divulgar o case Penteadeiras Coutinho. Topo (250px) e rodapé (320px) livres para a interface do Instagram."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../..")
FONTS = os.path.abspath(f"{H}/../fonts"); MAR = f"{R}/marca"; OUT = f"{H}/html_st"; os.makedirs(OUT, exist_ok=True)
NK = "/home/user/nydeprojetos/nyde/acervo/a/kit"
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL, GRAF = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE", "#1C1C1D"
P = "penteadeiras-coutinho"; M = lambda n: f"file://{MAR}/{P}-{n}.svg"; U = lambda p: f"file://{R}/{p}"
FM = lambda n: U(f"mockups-foto/{P}-foto-{n}.jpg"); ES = lambda n: U(f"mockups-estudio/slides/{n}.jpg")
CSS = f"""@font-face{{font-family:J;src:url(file://{FONTS}/Jost.ttf);font-weight:100 900}}@font-face{{font-family:C;src:url(file://{FONTS}/Cormorant-Italic.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:J}}.a{{position:absolute}}
.k{{font:500 20px J;letter-spacing:.32em;text-transform:uppercase}}.t{{font:300 64px/1.08 J}}.t i{{font:400 74px/1 C}}
.n{{position:absolute;right:64px;bottom:340px;width:40px}}"""
jobs = []
def story(name, body, bg, n="branco"):
    sig = f'<img class="n" src="file://{NK}/nyde-monograma-{n}.svg">' if n else ""
    open(f"{OUT}/{name}.html", "w").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body style="background:{bg}">{body}{sig}</body>')
    jobs.append({"html": f"{OUT}/{name}.html", "out": f"{name}.jpg", "w": 1080, "h": 1920})
def foto(src, pos="center"): return f'<div class="a" style="inset:0;background:url({src}) {pos}/cover"></div>'
# 02 novo projeto: foto grande + chamada para o feed (espaço do adesivo de link)
story("story-02-novo-projeto", f'''<div class="a" style="left:64px;top:270px" ><div class="k" style="color:{BEGE}">Novo projeto</div>
<div class="t" style="color:{CREME};margin-top:26px">Penteadeiras<br><i style="color:{BEGE}">Coutinho</i></div></div>
<div class="a" style="left:64px;right:64px;top:640px;height:820px;background:url({ES("e2-cartoes-leque")}) center 52%/cover;border-radius:6px"></div>
<div class="a k" style="left:64px;top:1500px;color:#9A9994;font-size:17px">Identidade visual completa · no feed</div>''', CAFE)
# 03 fachada em tela cheia
story("story-03-fachada", f'''<div class="a k" style="left:64px;top:270px;color:{BEGE}">A fachada</div>
<div class="a" style="left:0;right:0;top:340px;height:1350px;background:url({FM("fachada-real")}) center/cover"></div>''', CAFE)
# 04 variações da logo (grade 2x3)
cells = [("logo-metalica", CREME, 330), ("logo-creme", CAFE, 330), ("logo-cafe", BEGE, 330), ("logo-metalica-clara", CHOC, 330), ("selo-circular-cafe", PAPEL, 330), ("monograma-creme", BRONZE, 220)]
grid = "".join(f'<div style="background:{bg};display:flex;align-items:center;justify-content:center"><img src="{M(n)}" style="width:{w}px"></div>' for n, bg, w in cells)
story("story-04-variacoes", f'''<div class="a k" style="left:64px;top:250px;color:{CAFE}">As variações</div>
<div class="a" style="left:0;right:0;top:330px;height:1230px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr)">{grid}</div>''', PAPEL, "preto")
# 05 paleta
pal = "".join(f'<div style="flex:1;background:{c};display:flex;align-items:flex-end;padding:0 0 40px 40px;font:400 19px J;letter-spacing:.2em;color:{t}">{c}</div>' for c, t in [(CREME, CARA), (BEGE, CHOC), (BRONZE, CREME), (CARA, CREME), (CHOC, BEGE), (CAFE, BRONZE)])
story("story-05-paleta", f'<div class="a" style="inset:0;display:flex;flex-direction:column">{pal}</div><div class="a k" style="right:64px;top:270px;color:{CHOC}">A paleta</div>', CREME, None)
# 06 enquete: dois mockups, espaço do adesivo de enquete no meio
story("story-06-enquete", f'''<div class="a k" style="left:64px;top:250px;color:{CREME}">Qual você usaria?</div>
<div class="a" style="left:64px;right:64px;top:330px;height:600px;background:url({FM("caneca")}) center 45%/cover;border-radius:6px"></div>
<div class="a" style="left:64px;right:64px;top:1080px;height:600px;background:url({ES("e5-copo")}) center/cover;border-radius:6px"></div>
<div class="a" style="left:0;right:0;top:945px;text-align:center;font:400 15px J;letter-spacing:.3em;color:#6f6458">COLE A ENQUETE AQUI</div>''', CAFE)
# 07 bastidores: cartão na mão
story("story-07-detalhe", foto(FM("cartao-mao-creme")) + f'''<div class="a" style="left:0;right:0;top:0;height:520px;background:linear-gradient(rgba(20,15,10,.55),transparent)"></div>
<div class="a" style="left:64px;top:260px"><div class="k" style="color:{CREME}">Detalhe que vende</div>
<div style="font:300 34px/1.4 J;color:{CREME};margin-top:18px;max-width:700px">Cada peça pensada para a marca<br>parecer o que ela é: elegante.</div></div>''', CAFE)
# 08 convite NYDE (espaço para a caixa de perguntas)
story("story-08-convite", f'''<div class="a" style="left:72px;right:72px;top:430px"><div style="font:300 92px/1.04 J;color:#F7F7F5">quer uma marca<br><b style="font-weight:500">assim?</b></div>
<p style="font:300 30px/1.6 J;color:#9A9994;margin-top:44px">Logo, posts, mockups, papelaria<br>e agenda de postagens.</p></div>
<div class="a" style="left:72px;right:72px;top:1060px;height:300px;border:1.5px dashed #3a3a3d;border-radius:28px;display:flex;align-items:center;justify-content:center;font:400 15px J;letter-spacing:.3em;color:#5c5c60">CAIXA DE PERGUNTAS AQUI</div>
<img class="a" src="file://{NK}/nyde-logo-branco.svg" style="left:72px;bottom:400px;width:190px"><div class="a k" style="left:72px;bottom:350px;font-size:15px;color:#9A9994">@nyde.creative</div>''', GRAF, None)
json.dump(jobs, open(f"{H}/jobs_st.json", "w")); print(len(jobs))
