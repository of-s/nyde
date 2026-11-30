"""Frases no estilo 'orgânico': fundo claro, texto grande, sem enfeite."""
from pathlib import Path
from render import LOGO, page, shoot, strip

OUT = Path(__file__).resolve().parents[1] / 'reserva/frases'
FR = [
    ('fr-01-como-atendeu', 'Ninguém lembra do produto que você vendeu. Lembra de como você atendeu.', 'Atenda bem.'),
    ('fr-02-entende', 'O cliente não compra o que você explica. Compra o que ele entende.', 'Simplifique.'),
    ('fr-03-rotina', 'Meta batida é consequência. A causa é a rotina bem feita.', 'Cuide da rotina.'),
    ('fr-04-escute', 'Antes de oferecer, pergunte. Antes de responder, escute.', 'Escute mais.'),
    ('fr-05-estude', 'Quem estuda o produto vende com calma. Quem não estuda vende com pressa.', 'Estude.'),
    ('fr-06-ainda-nao', 'O “não” de hoje pode ser só um “ainda não”.', 'Volte com uma proposta melhor.'),
    ('fr-07-cliente-dificil', 'Cliente difícil ensina mais do que cliente fácil.', 'Aprenda com ele.'),
    ('fr-08-confianca', 'Venda é consequência. O que você constrói todo dia é confiança.', 'Seja confiável.'),
]
CSS = """
body{background:#FFFFFF!important}
.q{position:absolute;left:100px;right:110px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;color:#2E2E2E}
.q p{font-weight:500;font-size:%dpx;line-height:1.06;letter-spacing:-.05em}
.q p.end{margin-top:70px}
.av{position:absolute;left:62px;bottom:62px;width:104px;height:104px;border-radius:50%%;padding:4px;background:linear-gradient(135deg,#2FC6D6,#35E08F)}
.av div{width:100%%;height:100%%;border-radius:50%%;background:#0B0C0F;display:flex;align-items:center;justify-content:center}
.av img{width:70%%}
"""
if __name__ == '__main__':
    ps = []
    for slug, a, b in FR:
        fs = 92 if len(a) < 60 else 84
        inner = (f'<div class="q"><p>{a}</p><p class="end">{b}</p></div>'
                 f'<div class="av"><div><img src="data:image/png;base64,{LOGO}"></div></div>')
        p = OUT / f'{slug}.png'; shoot(page('offwhite', inner, top=False, extra_css=CSS % fs), p); ps.append(p)
    strip(ps, OUT / '_conferencia.png'); print(len(ps))
