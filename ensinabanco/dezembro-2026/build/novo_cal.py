"""Novo calendário 14/12 a 11/01: carrosséis completos no padrão Ensina Banco."""
import sys
from pathlib import Path
from render import page, shoot, strip, kw

OUT = Path(__file__).resolve().parents[2] / 'novo-calendario'
CSS = """
.q{font-weight:800;font-size:64px;line-height:1.12;letter-spacing:-.015em}
.x{display:inline-flex;align-items:center;justify-content:center;width:64px;height:64px;border-radius:50%;background:#FF5A5F;color:#fff;font-weight:800;font-size:38px;margin-bottom:28px}
.blk{margin-top:34px;border-radius:28px;padding:30px 36px}
.blk .lb{font-weight:800;font-size:24px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px}
.blk .tx{font-weight:600;font-size:38px;line-height:1.35}
.why{background:rgba(255,255,255,.55);border:2px solid rgba(14,159,87,.18)}
.why .lb{color:#47695C}.why .tx{color:#0F2A20;font-weight:500}
.fix{background:#0E9F57;color:#fff}.fix .lb{color:#C9F7DF}
.cta{display:inline-block;margin-top:46px;background:linear-gradient(90deg,#2FC6D6,#35E08F);color:#06170F;font-weight:800;font-size:40px;padding:24px 44px;border-radius:999px}
.src{position:absolute;left:90px;right:330px;bottom:126px;font-weight:500;font-size:21px;line-height:1.35;opacity:.6}
.num{font-weight:800;font-size:220px;line-height:.9;letter-spacing:-.05em}
.facts{margin-top:30px;display:grid;gap:18px}
.facts div{font-weight:500;font-size:40px;line-height:1.4}
.facts b{font-weight:800}
"""

def cover(theme, chip, title, sub, T):
    return page(theme, f'<div class="safe"><div class="chip">{chip}</div><h1>{kw(title, theme)}</h1><div class="sub">{sub}</div></div>', 1, T, swipe=True, extra_css=CSS)

def frase(theme, i, T, n, total, ruim, why, troca):
    return page(theme, f'<div class="safe"><div class="chip">Frase {n} de {total}</div><div class="x">✕</div><div class="q">“{ruim}”</div>'
                f'<div class="blk why"><div class="lb">Por que mata a venda</div><div class="tx">{why}</div></div>'
                f'<div class="blk fix"><div class="lb">Troque por</div><div class="tx">“{troca}”</div></div></div>', i, T, swipe=True, extra_css=CSS)

def statement(theme, i, T, chip, text, sub=''):
    return page(theme, f'<div class="safe"><div class="chip">{chip}</div><h1>{kw(text, theme)}</h1>' + (f'<div class="sub">{sub}</div>' if sub else '') + '</div>', i, T, swipe=i < T, extra_css=CSS)

def fecho(theme, i, T, text, sub):
    return page(theme, f'<div class="safe"><h2>{kw(text, theme)}</h2><div class="sub">{sub}</div><div class="cta">Me chama na DM: ESCOLA</div></div>', i, T, extra_css=CSS)

def news(theme, i, T, chip, title, facts, fonte, swipe=True):
    f = ''.join(f'<div>{x}</div>' for x in facts)
    return page(theme, f'<div class="safe"><div class="chip">{chip}</div><h2>{kw(title, theme)}</h2><div class="facts">{f}</div></div><div class="src">Fonte: {fonte}</div>', i, T, swipe=swipe, extra_css=CSS)

POSTS = {}
def post(slug):
    def deco(fn): POSTS[slug] = fn; return fn
    return deco

@post('01-14-12-frases-que-matam')
def p1():
    th, T = 'menta', 6
    return [cover(th, 'Vendas', '3 frases que **matam uma venda** na hora', 'Arraste e veja se você fala alguma delas.', T),
            frase(th, 2, T, 1, 3, 'Você já conhece nossos produtos?', 'Você fala de produto antes de entender o que o cliente precisa.', 'O que você quer resolver hoje?'),
            frase(th, 3, T, 2, 3, 'É uma ótima oportunidade, aproveita!', 'Soa como empurrão, e o cliente se fecha.', 'Faz sentido para o que você me contou?'),
            frase(th, 4, T, 3, 3, 'Qualquer coisa, me procura.', 'Você entrega o fechamento na mão do cliente.', 'Vamos fechar assim, pode ser?'),
            statement(th, 5, T, 'Resumo', 'Venda não é falar mais. É **perguntar melhor**.'),
            fecho('intenso', 6, T, 'Quer aprender o **roteiro completo**?', 'Abordagem, perguntas e fechamento, do jeito que funciona na agência e na cooperativa.')]

@post('n2-selic')
def pselic():
    th, T = 'offwhite', 5
    fonte = 'Banco Central do Brasil, comunicado do Copom de 09/12/2026'
    return [page(th, '<div class="safe"><div class="chip">Notícia · 09/12/2026</div><div class="num kw-grad">13,75%</div><h2 style="margin-top:20px">Selic parada na última reunião de 2026</h2><div class="sub">O que isso muda para o cliente? Arrasta e entenda.</div></div>', 1, T, swipe=True, extra_css=CSS),
            news(th, 2, T, 'O que aconteceu', 'O Copom **manteve** a Selic em 13,75% ao ano', ['A decisão foi <b>unânime</b>.', 'É a <b>segunda manutenção seguida</b> e a última reunião do ano.'], fonte),
            news(th, 3, T, 'O que é a Selic', 'A taxa básica de **juros** do Brasil', ['Ela influencia o <b>custo do crédito</b>.', 'E também quanto o dinheiro <b>rende</b> aplicado.'], fonte),
            news(th, 4, T, 'E para o cliente?', 'Juros altos, **parcela mais pesada**', ['Crédito e financiamento ficam mais caros.', 'O cliente chega reclamando da parcela, e você precisa saber <b>explicar o porquê</b>.'], fonte),
            news(th, 5, T, 'E agora?', 'Próxima reunião: **26 e 27 de janeiro**', ['O Copom não sinalizou quando os cortes voltam.', 'Salva este post para explicar ao próximo cliente.'], fonte, swipe=False)]

if __name__ == '__main__':
    want = sys.argv[1:] or list(POSTS)
    allp = []
    for slug in want:
        d = OUT / slug; d.mkdir(parents=True, exist_ok=True)
        for k, h in enumerate(POSTS[slug](), 1):
            p = d / f'slide-{k:02d}.png'; shoot(h, p); allp.append(p)
        print(slug)
    strip(allp, OUT / '_conferencia.png')
