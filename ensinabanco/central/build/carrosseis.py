"""Carrosséis da Central do Gerente com as telas reais do app (1080x1350)."""
import base64
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "dezembro-2026" / "build"))
from render import kw, page, shoot, strip  # noqa: E402

TELAS = ROOT / "telas"
OUT = ROOT / "carrosseis"
TH = "profundo"


def tela(n):
    return base64.b64encode((TELAS / f"{n}.png").read_bytes()).decode()


CSS = """
.lay1 .chip,.lay2 .chip{display:inline-block}
.ph{border-radius:44px;padding:9px;background:#0B0C0F;box-shadow:0 0 0 3px #35E08F,0 30px 60px rgba(0,0,0,.45)}
.ph img{display:block;width:100%;border-radius:36px}
.lay1{position:absolute;left:90px;right:90px;top:200px;bottom:170px;display:flex;gap:44px;align-items:center}
.lay1 .t{flex:1;min-width:0}
.lay1 .ph{flex:none;width:400px}
.lay2{position:absolute;left:90px;right:90px;top:225px;bottom:170px;display:flex;flex-direction:column;gap:34px}
.lay2 .row{display:flex;gap:28px;justify-content:center;flex:1;align-items:flex-start}
.lay2 .ph{width:340px}
.lab{font-weight:700;font-size:24px;color:#A9C9BC;text-align:center;margin-top:16px}
h2{font-size:58px}
.d{font-weight:500;font-size:34px;line-height:1.42;color:#C9E6DA;margin-top:24px}
.bl{margin-top:26px;display:flex;flex-direction:column;gap:14px}
.bl div{font-weight:600;font-size:29px;line-height:1.3;display:flex;gap:14px}
.bl div:before{content:"✓";color:#35E08F;font-weight:800}
"""


def eyebrow(t):
    return f'<div class="chip">{t}</div>'


def one(chip, title, desc, img, i, T, bullets=None):
    bl = ('<div class="bl">' + "".join(f"<div>{b}</div>" for b in bullets) + "</div>") if bullets else ""
    inner = (f'<div class="lay1"><div class="t">{eyebrow(chip)}<h2>{kw(title, TH)}</h2><div class="d">{desc}</div>{bl}</div>'
             f'<div class="ph"><img src="data:image/png;base64,{tela(img)}"></div></div>')
    return page(TH, inner, i, T, swipe=i < T, extra_css=CSS)


def two(chip, title, a, b, i, T):
    ph = "".join(f'<div><div class="ph"><img src="data:image/png;base64,{tela(n)}"></div><div class="lab">{l}</div></div>' for n, l in (a, b))
    inner = f'<div class="lay2"><div>{eyebrow(chip)}<h2 style="font-size:54px">{kw(title, TH)}</h2></div><div class="row">{ph}</div></div>'
    return page(TH, inner, i, T, swipe=i < T, extra_css=CSS + ".lay2 .ph{width:310px}")


def cta(i, T, title):
    inner = f"""<div class="safe"><div class="chip">Central do Gerente</div>
      <h1 style="font-size:80px">{kw(title, TH)}</h1>
      <div class="sub">Abordagens, simuladores e carreira num lugar só.</div>
      <div style="margin-top:56px;align-self:flex-start;background:linear-gradient(90deg,#2FC6D6,#35E08F);color:#06170F;
        font-weight:800;font-size:40px;padding:26px 48px;border-radius:999px">Link na bio &rarr;</div>
      <div style="margin-top:26px;font-weight:600;font-size:32px;color:#C9E6DA">ou comenta <b style="color:#35E08F">CENTRAL</b> que a gente te manda</div></div>"""
    return page(TH, inner, i, T, extra_css=CSS)


def tour():
    T = 6
    return [
        one("Novidade", "Conheça a **Central do Gerente**", "O app de quem atende em banco e cooperativa, com as ferramentas do dia a dia num lugar só.", "hub", 1, T),
        one("Abordagens", "Mensagem pronta de **WhatsApp**", "Por produto e por banco, já com o nome do cliente. É só copiar e enviar.", "ab-msg", 2, T),
        two("Simuladores", "Simule na frente do **cliente**", ("consorcio", "Consórcio"), ("credito", "Crédito e amortização"), 3, T),
        one("Seguro de Vida", "A **proteção ideal** em minutos", "Estudo completo das necessidades da família, pronto para enviar.", "seguro", 4, T,
            ["Reposição de renda", "Educação dos filhos", "Quitação de dívidas"]),
        two("Carreira e metas", "Cuide da sua **carreira** também", ("carreira", "Currículo e LinkedIn"), ("metas", "Planejamento de metas"), 5, T),
        cta(6, T, "Atenda melhor com a **Central**"),
    ]


def abordagens():
    T = 5
    return [
        one("Tutorial", "Mensagem pronta de WhatsApp em **30 segundos**", "Passo a passo da Central de Abordagens.", "ab-msg", 1, T),
        one("Passo 1", "Preencha os **dados**", "Nome do cliente, o seu nome, o cargo e o banco. Eles entram sozinhos em todas as mensagens.", "ab-dados", 2, T),
        one("Passo 2", "Escolha o **produto**", "Filtre pelo banco e abra a categoria. Cada produto tem várias abordagens prontas, com técnicas como SPIN e AIDA.", "ab-lista", 3, T),
        one("Passo 3", "Toque em **copiar**", "A mensagem sai com o nome do cliente e a sua assinatura. Cole no WhatsApp e envie.", "ab-msg", 4, T),
        cta(5, T, "Pare de começar do **zero**"),
    ]


if __name__ == "__main__":
    for slug, fn in (("carrossel-tour", tour), ("carrossel-abordagens", abordagens)):
        pngs = []
        for k, html in enumerate(fn(), 1):
            p = OUT / slug / f"slide-{k:02d}.png"
            shoot(html, p)
            pngs.append(p)
        strip(pngs, OUT / "_conferencia" / f"{slug}.png")
        print(slug, len(pngs))
