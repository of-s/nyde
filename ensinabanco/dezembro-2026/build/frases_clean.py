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
    ('fr-09-lembrou-dele', 'Cliente não some. Ele vai para quem lembrou dele.', 'Lembre.'),
    ('fr-10-seu-concorrente', 'Seu concorrente não é o outro banco. É o gerente que atende melhor que você.', 'Seja esse gerente.'),
    ('fr-11-empurrando', 'Quem vende empurrando vende uma vez. Quem vende ajudando vende sempre.', 'Ajude.'),
    ('fr-12-desculpa', 'Desculpa não bate meta.', 'Atitude bate.'),
    ('fr-13-promessa', 'Promessa que você não cumpre vira reclamação com o seu nome.', 'Seja honesto.'),
    ('fr-14-resolve-a-vida', 'Você não vende um produto. Você resolve a vida de alguém.', 'Faça bem feito.'),
    ('fr-15-ignora-hoje', 'O cliente que você ignora hoje indica o seu concorrente amanhã.', 'Atenda bem.'),
    ('fr-16-constancia', 'Talento abre a porta. Constância mantém você lá dentro.', 'Seja constante.'),
    ('fr-17-fim-do-mes', 'Ninguém indica o gerente que só aparece no fim do mês.', 'Esteja presente.'),
    ('fr-18-rotina', 'A sua carteira é o reflexo da sua rotina.', 'Cuide das duas.'),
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
    import sys
    want = sys.argv[1:]
    for slug, a, b in FR:
        if want and slug not in want: continue
        fs = 124 if len(a) < 30 else 104 if len(a) < 45 else 92 if len(a) < 60 else 84
        inner = (f'<div class="q"><p>{a}</p><p class="end">{b}</p></div>'
                 f'<div class="av"><div><img src="data:image/png;base64,{LOGO}"></div></div>')
        p = OUT / f'{slug}.png'; shoot(page('offwhite', inner, top=False, extra_css=CSS % fs), p); ps.append(p)
    strip(ps, OUT / '_conferencia.png'); print(len(ps))
