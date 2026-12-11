"""Novo calendário 14/12 a 11/01: carrosséis completos no padrão Ensina Banco."""
import sys
from pathlib import Path
import base64, re
from render import page, shoot, strip, kw, ASSETS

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

ANTON = base64.b64encode((ASSETS / 'fonts/Anton-Regular.ttf').read_bytes()).decode()
RCSS = ("@font-face{font-family:'Anton';src:url(data:font/ttf;base64,%s) format('truetype')}" % ANTON) + """
body.rb{background:radial-gradient(120% 80% at 50% 0%,#0B3A2C 0%,#072A20 45%,#03150F 100%)!important;color:#fff}
body.rbw{background:#FFFFFF!important;color:#0F1419}
.R{position:absolute;left:84px;right:84px;top:200px;bottom:190px;display:flex;flex-direction:column;justify-content:center}
.A{font-family:'Anton',sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:-.005em;line-height:.98}
.A.xl{font-size:150px}.A.l{font-size:118px}.A.m{font-size:92px}.A.s{font-size:72px}
.hl{color:#35E08F}.rbw .hl{color:#13A85A}
.red{color:#FF5A5F}
.lab{font-family:'Poppins';font-weight:700;font-size:26px;letter-spacing:.16em;text-transform:uppercase;color:#35E08F;margin-bottom:26px}
.rbw .lab{color:#13A85A}
.p{font-family:'Poppins';font-weight:500;font-size:40px;line-height:1.4;margin-top:34px;color:#CDE8DC}
.rbw .p{color:#3C4A46}.p b{color:#fff;font-weight:700}.rbw .p b{color:#0F1419}
.box{margin-top:36px;border-radius:26px;padding:28px 34px;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.12)}
.box .lab{margin-bottom:8px;font-size:22px}.box .p{margin-top:0;font-size:36px}
.box.ok{background:#35E08F;border-color:#35E08F}.box.ok .lab{color:#06392A}.box.ok .A{color:#06170F}
.foot{position:absolute;left:0;right:0;bottom:84px;text-align:center;font-family:'Poppins';font-weight:700;font-size:24px;letter-spacing:.22em;color:#35E08F}
.rbw .foot{color:#13A85A}
.src2{position:absolute;left:84px;right:84px;bottom:130px;text-align:center;font-family:'Poppins';font-weight:500;font-size:21px;opacity:.55}
.xb{width:58px;height:58px;border-radius:50%;background:#FF5A5F;color:#fff;font-family:'Poppins';font-weight:800;font-size:30px;display:flex;align-items:center;justify-content:center;margin-bottom:26px}
.pill{display:inline-block;align-self:flex-start;background:#35E08F;color:#06170F;font-family:'Poppins';font-weight:800;font-size:28px;letter-spacing:.06em;text-transform:uppercase;padding:12px 30px;border-radius:999px;margin-top:44px}
"""
def hl(t):
    return re.sub(r"\*\*(.+?)\*\*", r'<span class="hl">\1</span>', t)
def R(inner, white=False, last=False, fonte=None):
    th = 'offwhite' if white else 'profundo'
    foot = '' if last else '<div class="foot">ARRASTA PRO LADO ›››</div>'
    src = f'<div class="src2">Fonte: {fonte}</div>' if fonte else ''
    fit = ('<script>document.fonts.ready.then(function(){document.querySelectorAll(".fit2").forEach(function(e){'
           'var f=parseFloat(getComputedStyle(e).fontSize);while(e.getBoundingClientRect().height>f*0.98*2+4&&f>40){f-=2;e.style.fontSize=f+"px";}});});</script>')
    h = page(th, f'<div class="R">{inner}</div>{src}{foot}{fit}', extra_css=RCSS)
    return h.replace('<body>', '<body class="%s">' % ('rbw' if white else 'rb'), 1)

POSTS = {}
def post(slug):
    def deco(fn): POSTS[slug] = fn; return fn
    return deco

@post('01-14-12-frases-que-matam')
def p1():
    def fr(n, ruim, why, troca):
        return R(f'<div class="xb">✕</div><div class="A l fit2">“{ruim}”</div>'
                 f'<div class="box"><div class="lab">Por que mata a venda</div><div class="p">{why}</div></div>'
                 f'<div class="box ok"><div class="lab">Troque por</div><div class="A s fit2">“{troca}”</div></div>')
    return [R('<div class="A xl">3 frases que <span class="hl">matam uma venda</span> na hora</div><div class="p">Arrasta e veja se você fala alguma delas.</div>'),
            fr(1, 'Você já conhece nossos produtos?', 'Você fala de produto antes de entender o que o cliente precisa.', 'O que você quer resolver hoje?'),
            fr(2, 'É uma ótima oportunidade, aproveita!', 'Soa como empurrão, e o cliente se fecha.', 'Faz sentido para o que você me contou?'),
            fr(3, 'Qualquer coisa, me procura.', 'Você entrega o fechamento na mão do cliente.', 'Vamos fechar assim, pode ser?'),
            R('<div class="lab">Resumo</div><div class="A xl">Venda não é falar mais. É <span class="hl">perguntar melhor.</span></div>'),
            R('<div class="A l">Quer o <span class="hl">roteiro completo?</span></div><div class="p">Abordagem, perguntas e fechamento, do jeito que funciona na agência e na cooperativa.</div><div class="pill">Me chama na DM: ESCOLA</div>', last=True)]

@post('n2-selic')
def pselic():
    f = 'Banco Central do Brasil, comunicado do Copom de 09/12/2026'
    return [R('<div class="lab">Notícia · 09/12/2026</div><div class="A l">Selic parada em</div><div class="A" style="font-size:250px;line-height:.9" ><span class="hl">13,75%</span></div><div class="p">Última reunião de 2026. O que muda para o cliente? Arrasta e entenda.</div>', white=True),
            R('<div class="lab">O que aconteceu</div><div class="A m">O Copom <span class="hl">manteve</span> a Selic em 13,75% ao ano</div><div class="p">Decisão <b>unânime</b>. É a <b>segunda manutenção seguida</b> e a última reunião do ano.</div>', white=True, fonte=f),
            R('<div class="lab">O que é a Selic</div><div class="A m">A taxa básica de <span class="hl">juros</span> do Brasil</div><div class="p">Ela influencia o <b>custo do crédito</b> e quanto o dinheiro <b>rende</b> aplicado.</div>', white=True, fonte=f),
            R('<div class="lab">E para o cliente?</div><div class="A m">Juros altos, <span class="hl">parcela mais pesada</span></div><div class="p">O cliente chega reclamando da parcela, e você precisa saber <b>explicar o porquê</b>.</div>', white=True, fonte=f),
            R('<div class="lab">E agora?</div><div class="A m">Próxima reunião: <span class="hl">26 e 27 de janeiro</span></div><div class="p">O Copom não sinalizou quando os cortes voltam. <b>Salva este post</b> para explicar ao próximo cliente.</div>', white=True, last=True, fonte=f)]

if __name__ == '__main__':
    want = sys.argv[1:] or list(POSTS)
    allp = []
    for slug in want:
        d = OUT / slug; d.mkdir(parents=True, exist_ok=True)
        for k, h in enumerate(POSTS[slug](), 1):
            p = d / f'slide-{k:02d}.png'; shoot(h, p); allp.append(p)
        print(slug)
    strip(allp, OUT / '_conferencia.png')
