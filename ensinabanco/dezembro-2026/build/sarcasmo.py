"""Série sarcástica "Bancário, dezembro de 2026" (estilo tweet)."""
from render import LOGO, ROOT, VERIFIED, page, shoot, strip

OUT = ROOT / "serie-sarcasmo"

STYLES = {
    "branco": dict(bg="#FFFFFF", text="#0F1419", sub="#5B6B70"),
    "intenso": dict(bg="radial-gradient(120% 90% at 15% 0%,#07603F 0%,#04432C 45%,#022A1B 100%)", text="#FFFFFF", sub="#A9D3C0"),
    "profundo": dict(bg="radial-gradient(120% 90% at 85% 0%,#0F3D30 0%,#0A2E24 45%,#061C16 100%)", text="#FFFFFF", sub="#A9C9BC"),
    "petroleo": dict(bg="radial-gradient(120% 90% at 85% 0%,#145062 0%,#0E3A47 45%,#082630 100%)", text="#FFFFFF", sub="#A6C4CC"),
}

POSTS = [
    ("09-investimento-sem-risco", "intenso",
     ["Cliente: “Quero um investimento sem risco, com liquidez diária e que renda muito.”",
      "Eu também, amigo. Eu também."]),
    ("16-amigo-secreto", "branco",
     ["Meu amigo secreto pediu um presente de até R$ 50.",
      "Mandei uma simulação em 12x e uma proposta de capitalização."]),
    ("23-ferias-de-janeiro", "profundo",
     ["Férias de janeiro aprovadas.",
      "Agora só falta sobreviver a dezembro."]),
    ("28-retrospectiva", "petroleo",
     ["Retrospectiva 2026:",
      "11 meses dizendo “o sistema está lento” e 1 mês dizendo “falta pouco pra meta”."]),
    ("30-meta-nova", "branco",
     ["Ano novo, meta nova.",
      "A antiga a gente nem chegou a conhecer direito."]),
]

CSS = """
body{background:%(bg)s;color:%(text)s}
.tw{position:absolute;left:110px;right:110px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.head{display:flex;align-items:center;gap:26px;margin-bottom:56px}
.av{width:150px;height:150px;border-radius:50%%;padding:6px;background:linear-gradient(135deg,#2FC6D6,#35E08F);flex:none}
.av div{width:100%%;height:100%%;border-radius:50%%;background:#0B0C0F;display:flex;align-items:center;justify-content:center}
.av img{width:70%%;display:block}
.nm{font-weight:700;font-size:46px;line-height:1.1;display:flex;align-items:center;gap:12px}
.nm svg{width:44px;height:44px}
.hd{font-weight:400;font-size:36px;color:%(sub)s;margin-top:4px}
.tx p{font-weight:400;font-size:58px;line-height:1.32;letter-spacing:-.005em}
.tx p + p{margin-top:44px}
.sig{font-weight:400;font-size:34px;white-space:nowrap;color:%(sub)s;margin-top:60px}
"""

if __name__ == "__main__":
    pngs = []
    for slug, style, lines in POSTS:
        st = STYLES[style]
        body = "".join(f"<p>{l}</p>" for l in lines)
        inner = (f'<div class="tw"><div class="head"><div class="av"><div><img src="data:image/png;base64,{LOGO}"></div></div>'
                 f'<div><div class="nm">Ensina Banco{VERIFIED}</div><div class="hd">@ensinabanco</div></div></div>'
                 f'<div class="tx">{body}</div><div class="sig">Bancos e cooperativas · dezembro de 2026</div></div>')
        html = page("offwhite", inner, top=False, extra_css=CSS % st)
        p = OUT / f"{slug}.png"
        shoot(html, p)
        pngs.append(p)
        print(slug)
    strip(pngs, OUT / "_conferencia.png")
