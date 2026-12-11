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
    ('fr-09-volta-e-indica', 'Cliente bem atendido volta. Cliente bem orientado indica.', 'Oriente.'),
    ('fr-10-primeiro-dia', 'Meta não se bate no último dia do mês. Se bate no primeiro.', 'Comece cedo.'),
    ('fr-11-pergunte', 'Quem pergunta mais erra menos na hora de oferecer.', 'Pergunte.'),
    ('fr-12-diferenca', 'Produto, todo banco e cooperativa tem. O atendimento é o que diferencia.', 'Faça a diferença.'),
    ('fr-13-promessa', 'Prometer o que não pode cumprir custa mais caro do que perder a venda.', 'Seja honesto.'),
    ('fr-14-cliente-que-volta', 'Uma venda paga o mês. Um cliente que volta paga a carreira.', 'Fidelize.'),
    ('fr-15-nao-e-pessoal', 'O “não” do cliente é para a proposta, não para você.', 'Siga em frente.'),
    ('fr-16-so-na-meta', 'Ligar para o cliente só quando falta meta é lembrar dele só quando você precisa.', 'Esteja presente.'),
    ('fr-17-organizacao', 'Organização não é ter a agenda bonita. É não esquecer nenhum cliente.', 'Anote tudo.'),
    ('fr-18-dominar', 'Quem domina o produto não precisa decorar o discurso.', 'Domine o básico.'),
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
        fs = 92 if len(a) < 60 else 84
        inner = (f'<div class="q"><p>{a}</p><p class="end">{b}</p></div>'
                 f'<div class="av"><div><img src="data:image/png;base64,{LOGO}"></div></div>')
        p = OUT / f'{slug}.png'; shoot(page('offwhite', inner, top=False, extra_css=CSS % fs), p); ps.append(p)
    strip(ps, OUT / '_conferencia.png'); print(len(ps))
