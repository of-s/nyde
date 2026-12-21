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
.sig{margin-top:30px;padding:18px 26px;border-radius:18px;background:#EEF4F1;font-family:'Poppins';font-weight:500;font-size:26px;line-height:1.45;color:#3C4A46}
.sig div+div{margin-top:6px}.sig b{color:#13A85A;font-weight:800}
.rb .sig{background:rgba(255,255,255,.08);color:#CDE8DC}.rb .sig b{color:#35E08F}
.pill{display:inline-block;align-self:flex-start;background:#35E08F;color:#06170F;font-family:'Poppins';font-weight:800;font-size:28px;letter-spacing:.06em;text-transform:uppercase;padding:12px 30px;border-radius:999px;margin-top:44px}
"""
def hl(t):
    return re.sub(r"\*\*(.+?)\*\*", r'<span class="hl">\1</span>', t)
def R(inner, white=False, last=False, fonte=None):
    th = 'offwhite' if white else 'profundo'
    foot = '' if last else '<div class="foot">ARRASTA PRO LADO ›››</div>'
    src = f'<div class="src2">Fonte: {fonte}</div>' if fonte else ''
    fit = ('<script>document.fonts.ready.then(function(){[[".fit2",2],[".fit3",3],[".fit4",4]].forEach(function(c){document.querySelectorAll(c[0]).forEach(function(e){'
           'var f=parseFloat(getComputedStyle(e).fontSize);while(e.getBoundingClientRect().height>f*0.98*c[1]+4&&f>40){f-=2;e.style.fontSize=f+"px";}});});});</script>')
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
            fr(2, 'É uma ótima oportunidade, aproveita!', 'Soa como empurrão, e o cliente se fecha.', 'Quer que eu te mostre como fica no seu caso?'),
            fr(3, 'Qualquer coisa, me procura.', 'Você entrega o fechamento na mão do cliente.', 'Vamos fechar assim, pode ser?'),
            R('<div class="lab">Resumo</div><div class="A xl">Venda não é falar mais. É <span class="hl">perguntar melhor.</span></div>'),
            R('<div class="A l">Quer o <span class="hl">roteiro completo?</span></div><div class="p">Abordagem, perguntas e fechamento, do jeito que funciona na agência e na cooperativa.</div><div class="pill">Me chama na DM: ESCOLA</div>', last=True)]

@post('03-18-12-selic')
def pselic():
    f = 'Banco Central do Brasil, comunicado do Copom de 09/12/2026'
    return [capa_foto('banco-central.jpg', 'Notícia · 09/12/2026', 'Selic parada em **13,75%**', 'A taxa básica de juros ficou igual na última reunião de 2026. O que muda para o cliente? Arrasta.', h=540, credito='Foto: Marcello Casal Jr/Agência Brasil'),
            R('<div class="lab">O que aconteceu</div><div class="A m">O Copom <span class="hl">manteve</span> a Selic em 13,75% ao ano</div><div class="p">Decisão <b>unânime</b>. É a <b>segunda manutenção seguida</b> e a última reunião do ano.</div>' + SIG([('Copom', 'comitê do Banco Central que se reúne a cada 45 dias para decidir a Selic')]), white=True, fonte=f),
            R('<div class="lab">O que é a Selic</div><div class="A m">A taxa básica de <span class="hl">juros</span> do Brasil</div><div class="p">Ela influencia o <b>custo do crédito</b> e quanto o dinheiro <b>rende</b> aplicado.</div>', white=True, fonte=f),
            R('<div class="lab">E para o cliente?</div><div class="A m">Juros altos, <span class="hl">parcela mais pesada</span></div><div class="p">O cliente chega reclamando da parcela, e você precisa saber <b>explicar o porquê</b>.</div>', white=True, fonte=f),
            R('<div class="lab">E agora?</div><div class="A m">Próxima reunião: <span class="hl">26 e 27 de janeiro</span></div><div class="p">O Copom não sinalizou quando os cortes voltam. <b>Salva este post</b> para explicar ao próximo cliente.</div>', white=True, last=True, fonte=f)]

# ---------------- helpers do estilo robusto
FOTOS = Path(__file__).resolve().parents[2] / 'novo-calendario/fotos'
FCSS = '''.ft{position:absolute;left:0;right:0;top:0;height:640px;overflow:hidden}.ft img{width:100%;height:100%;object-fit:cover;display:block}
.ft::after{content:"";position:absolute;left:0;right:0;bottom:0;height:10px;background:#35E08F}
.FB{position:absolute;left:84px;right:84px;top:690px;bottom:150px;display:flex;flex-direction:column;justify-content:center}
.FB .pill{margin-top:0;margin-bottom:22px;font-size:24px;padding:10px 24px}
.FB .p{margin-top:22px;font-size:34px}
.hd2{position:absolute;left:0;right:0;top:26px;text-align:center;font-family:Poppins;font-weight:600;font-size:22px;color:#fff;text-shadow:0 2px 8px rgba(0,0,0,.5);z-index:2}'''
def SIG(sig):
    return ('<div class="sig">' + ''.join(f'<div><b>{a}:</b> {b}</div>' for a, b in sig) + '</div>') if sig else ''
def capa_foto(foto, lab, t, sub, h=640, credito='', sig=None):
    b = base64.b64encode((FOTOS / foto).read_bytes()).decode()
    fit = ('<script>document.fonts.ready.then(function(){var e=document.querySelector(".fit3");if(!e)return;'
           'var f=parseFloat(getComputedStyle(e).fontSize);while(e.getBoundingClientRect().height>f*0.98*3+4&&f>40){f-=2;e.style.fontSize=f+"px";}});</script>')
    cr = f'<div style="position:absolute;right:20px;top:{h-44}px;z-index:2;font-family:Poppins;font-weight:500;font-size:18px;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.7)">{credito}</div>' if credito else ''
    adj = f'<style>.ft{{height:{h}px}}.FB{{top:{h+50}px}}</style>'
    h = page('offwhite', f'{adj}<div class="hd2">Ensina Banco · @ensinabanco</div><div class="ft"><img src="data:image/jpeg;base64,{b}"></div>{cr}'
             f'<div class="FB"><div class="pill">{lab}</div><div class="A l fit3">{hl(t)}</div><div class="p">{sub}</div>{SIG(sig)}</div><div class="foot">ARRASTA PRO LADO ›››</div>{fit}',
             top=False, extra_css=RCSS + FCSS)
    return h.replace('<body>', '<body class="rbw">', 1)
def capa(t, sub='', white=False, lab=''):
    return R((f'<div class="lab">{lab}</div>' if lab else '') + f'<div class="A xl fit4">{hl(t)}</div>' + (f'<div class="p">{sub}</div>' if sub else ''), white)
def item(lab, t, txt='', white=False, fonte=None, sig=None):
    return R(f'<div class="lab">{lab}</div><div class="A l fit3">{hl(t)}</div>' + (f'<div class="p">{txt}</div>' if txt else '') + SIG(sig), white, fonte=fonte)
def num(n, t, txt='', white=False):
    return R(f'<div class="A" style="font-size:180px;line-height:.85;margin-bottom:24px"><span class="hl">{n:02d}</span></div><div class="A l fit3">{hl(t)}</div>' + (f'<div class="p">{txt}</div>' if txt else ''), white)
def fim(t, txt='', white=False, dm=True, fonte=None, sig=None):
    return R(f'<div class="A l fit3">{hl(t)}</div>' + (f'<div class="p">{txt}</div>' if txt else '') + SIG(sig) + ('<div class="pill">Me chama na DM: ESCOLA</div>' if dm else ''), white, last=True, fonte=fonte)
def unico(t, txt='', white=False):
    return R(f'<div class="A xl fit4">{hl(t)}</div>' + (f'<div class="p">{txt}</div>' if txt else ''), white, last=True)

@post('02-16-12-dezembro-no-banco')
def p2():
    w = True
    return [capa('Coisas que só quem trabalha em **banco e cooperativa** vive em dezembro', 'Arrasta e conta qual você já viveu.', w),
            num(1, 'O cliente que **sumiu o ano inteiro**', 'aparece na última semana com três pendências.', w),
            num(2, 'Todo mundo quer resolver **antes do Natal**', 'no dia 23.', w),
            num(3, 'A meta do ano vira assunto **até no café**', '', w),
            fim('Marca o colega que **vive isso com você**', 'E segue a @ensinabanco para não perder o próximo.', w, dm=False)]

@post('04-21-12-tipos-de-cliente')
def p4():
    w = True
    return [capa('Tipos de cliente **no fim do ano**', 'Qual deles mais aparece na sua agência?', w),
            item('Tipo 1', 'O **apressado**', 'Quer resolver tudo hoje, agora, antes do Natal.', w),
            item('Tipo 2', 'O **sumido**', 'Some o ano inteiro e volta na última semana com três pendências.', w),
            item('Tipo 3', 'O curioso **do 13º**', 'Chegou o 13º e ele quer saber onde investir. Em 5 minutos.', w),
            item('Tipo 4', 'O **de sempre**', 'Chega, cumprimenta, agradece e salva o seu dia. 💚', w),
            fim('Faltou **algum tipo?**', 'Comenta qual. E marca o colega que atende esses clientes com você.', w, dm=False)]

@post('05-23-12-vou-pensar')
def p5():
    return [capa('O cliente disse **“vou pensar”?**', 'Como responder sem empurrar produto. Arrasta.', lab='Vendas'),
            item('Passo 1', 'Não discuta. **Pergunte.**', '“O que ainda está te deixando em dúvida?”'),
            item('Passo 2', 'Ouça a resposta **de verdade**', 'A objeção real quase nunca é a primeira frase.'),
            item('Passo 3', 'Responda **só a dúvida dele**', 'Com um exemplo. Depois pergunte: “Fica claro assim?”'),
            fim('Fechar não é empurrar. É **tirar a dúvida** do caminho.', 'Salva para rever antes da próxima venda.')]

@post('06-25-12-natal')
def p6():
    return [unico('Feliz Natal a quem faz o **mercado financeiro** acontecer', 'Obrigado por cada atendimento, cada meta e cada cliente bem cuidado em 2026. 🎄💚')]

@post('07-28-12-plano-de-carreira')
def p7():
    return [capa('Seu plano de carreira para **2027 em 5 passos**', 'Salva e começa hoje.', lab='Carreira'),
            num(1, 'Escreva o **cargo** que você quer', 'em dezembro de 2027. Cargo, não só “crescer”.'),
            num(2, 'Liste **3 habilidades**', 'que esse cargo exige e que você ainda não tem.'),
            num(3, 'Uma habilidade **por trimestre**', 'para desenvolver ao longo do ano.'),
            num(4, 'Conte para o **seu gestor**', 'Promoção também se constrói com visibilidade.'),
            num(5, 'Revise o plano **todo mês**', 'Plano guardado na gaveta não promove ninguém.'),
            fim('2027 começa **no que você faz agora**', 'Salva este post e começa hoje.')]

@post('08-30-12-mercado-2027')
def p8():
    w = True
    return [capa('O que observar no **mercado** em 2027', 'Bancos e cooperativas: 3 movimentos para ficar de olho.', w, lab='Mercado'),
            num(1, 'O digital **não para**', 'Quem não aprende a vender no digital fica para trás.', w),
            num(2, 'Cooperativas **crescendo**', 'Mais espaço, mais vagas e mais concorrência por talento.', w),
            num(3, 'O cliente **mais informado**', 'Ele chega sabendo o que quer, e compara tudo.', w),
            fim('Quem se prepara antes **sai na frente**', 'Salva este post.', w)]

@post('09-01-01-ano-da-promocao')
def p9():
    return [R('<div class="A" style="font-size:300px;line-height:.85"><span class="hl">2027</span></div><div class="A l">O ano da sua promoção</div><div class="p">O plano começa agora. Comenta: qual é a sua meta de carreira para 2027?</div>', last=True)]

@post('10-04-01-roteiro-30-segundos')
def p10():
    return [capa('Roteiro de abordagem em **30 segundos**', 'Salva para usar hoje na agência.', lab='Vendas'),
            item('Segundos 0 a 10', 'Cumprimente **pelo nome**', 'E pergunte: “O que você veio resolver hoje?”'),
            item('Segundos 10 a 20', 'Ouça **sem interromper**', 'Anote a palavra que ele repetir: é a necessidade dele.'),
            item('Segundos 20 a 30', 'Devolva **em forma de solução**', '“Então o que você precisa é…”'),
            item('Depois dos 30 segundos', 'Só agora fale **de produto**', 'E só do que resolve o que ele disse.'),
            fim('Abordagem boa é **ouvir primeiro**', 'Salva este roteiro.')]

@post('11-06-01-janeiro-no-banco')
def p11():
    w = True
    return [capa('Coisas que só quem trabalha em banco e cooperativa entende em **janeiro**', 'Meta nova, sistema novo e o cliente que voltou depois das festas. 💚', w),
            num(1, 'Todo mundo volta **das férias** ao mesmo tempo', 'Cliente e colega.', w),
            num(2, 'Meta nova, sistema novo e **“esse ano vai ser diferente”**', '', w),
            num(3, 'O cliente que voltava **“depois das festas”**', 'Voltou. Todos de uma vez.', w),
            fim('Marca o colega que **voltou com você**', 'E segue a @ensinabanco: janeiro tem muito conteúdo vindo aí.', w, dm=False)]

@post('12-08-01-erro-de-venda-2')
def p12():
    return [capa('Erro de venda **#2**: falar de produto antes de perguntar', 'Você apresenta, o cliente agradece e vai embora.', lab='Vendas'),
            item('O erro', 'Apresentar antes de **entender**', 'O cliente ouve, agradece e vai embora.'),
            item('Por que acontece', 'A pressa **da meta**', 'Faz a gente falar antes de entender o que o cliente precisa.'),
            item('O acerto', 'Pergunte **primeiro**', '“O que você quer resolver?” E deixe ele falar.'),
            fim('Na segunda tem o **erro #3**', 'Segue a @ensinabanco para não perder.')]

@post('13-11-01-frases-que-ja-ouviu')
def p13():
    w = True
    fr = [('“Só vim sacar.”', ''), ('“É só uma dúvida rapidinha.”', ''), ('“Vou pensar e volto depois.”', ''), ('“Esqueci a senha. De novo.”', ''), ('“Você é a melhor atendente daqui!”', 'E não fecha nada. 😂')]
    return [capa('5 frases que todo mundo **que atende já ouviu**', 'Qual você mais ouve na agência?', w)] + \
           [num(k, f, t, w) for k, (f, t) in enumerate(fr, 1)] + \
           [fim('Qual dessas você **mais ouve?**', 'Comenta o número e marca o colega que ouve junto com você.', w, dm=False)]

@post('02b-17-12-cade-nubank')
def pcade():
    w, f = True, 'Cade, nota da Superintendência-Geral de 02/12/2026'
    return [capa_cheia('nt-cade-nubank.jpg', 'Notícia · 02/12/2026', 'Cade quer condenar 4 bancões por **travar o Nubank**', 'BB, Bradesco, Santander e Caixa na mira. Arrasta e entenda.', shift=-150, tsize=100),
            item('O que aconteceu', 'A Superintendência do Cade **recomendou a condenação**', 'De Banco do Brasil, Bradesco, Santander e Caixa.', w, f, sig=[('Cade', 'órgão do governo que defende a concorrência entre as empresas'), ('Superintendência-Geral', 'área do Cade que investiga e recomenda. Quem decide é o Tribunal')]),
            item('O motivo', 'Débito automático **da fatura**', 'Eles teriam dificultado o acesso do Nubank ao débito automático para pagar a fatura do cartão. Foram 7 condutas entre 2015 e 2017.', w, f),
            item('Atenção', 'Ainda **não é** condenação definitiva', 'O caso vai para o Tribunal do Cade, que decide. Ainda não há data nem multa definida.', w, f),
            fim('Entender o caso é **entender o mercado**', 'Concorrência afeta o cliente, e o cliente bem informado cobra mais de quem atende.', w, fonte=f)]

@post('08b-31-12-quem-lucrou')
def pretro():
    w, f = True, 'Balanços do 3º trimestre de 2026 de Itaú, Bradesco, Santander e Banco do Brasil'
    return [capa_foto('nt-retro.jpg', 'Retrospectiva 2026', 'Quem lucrou mais em 2026? **Itaú**', 'R$ 12,6 bilhões no 3º trimestre. E os outros? Arrasta.'),
            item('Itaú', '**R$ 12,6 bi** · alta de 6,7%', 'ROE de 23,6% e inadimplência de 2,0%.', w, f, sig=[('ROE', 'quanto o banco lucrou em relação ao próprio patrimônio'), ('Inadimplência', 'parte do crédito com parcelas atrasadas há mais de 90 dias')]),
            item('Bradesco', '**R$ 7,1 bi** · alta de 14,6%', 'ROE de 16,1% e inadimplência de 4,6%.', w, f),
            item('Santander', '**R$ 2,9 bi** · queda de 28%', 'ROE de 11,9% e inadimplência de 3,4%.', w, f),
            item('Banco do Brasil', '**R$ 1,3 bi** · queda de 66,5%', 'ROE de 2,8% e inadimplência de 6,08%, a maior dos quatro.', w, f),
            fim('Lucro alto não é só número', 'É meta, PLR e pressão na agência. Salva este post.', w, fonte=f, sig=[('PLR', 'participação nos lucros e resultados, o bônus pago a quem trabalha no banco')])]

def capa_cheia(foto, lab, t, sub, pos='center', sig=None, shift=None, tsize=None):
    b = base64.b64encode((FOTOS / foto).read_bytes()).decode()
    css = f'''.full{{position:absolute;inset:0}}.full img{{width:100%;height:100%;object-fit:cover;object-position:{pos};display:block}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,21,15,.55) 0%,rgba(3,21,15,0) 22%,rgba(3,21,15,0) 42%,rgba(3,21,15,.88) 70%,#03150F 100%)}}
.FC{{position:absolute;left:84px;right:84px;bottom:150px;color:#fff}}
.FC .pill{{margin-top:0;margin-bottom:22px;font-size:24px;padding:10px 24px}}.FC .p{{margin-top:20px;font-size:34px;color:#DDEFE7}}'''
    fit = ('<script>document.fonts.ready.then(function(){var e=document.querySelector(".fit3");if(!e)return;'
           'var f=parseFloat(getComputedStyle(e).fontSize);while(e.getBoundingClientRect().height>f*0.98*3+4&&f>40){f-=2;e.style.fontSize=f+"px";}});</script>')
    if shift is not None:
        css += f'.full{{inset:auto;left:0;right:0;top:{shift}px;height:auto}}.full img{{height:auto}}'
        css += 'body.rb{background:#03150F!important}.shade{background:linear-gradient(180deg,rgba(3,21,15,.5) 0%,rgba(3,21,15,0) 16%,rgba(3,21,15,0) 46%,rgba(3,21,15,.92) 64%,#03150F 75%,#03150F 100%)}'
    if tsize:
        css += f'.FC .A{{font-size:{tsize}px}}'
    h = page('profundo', f'<div class="full"><img src="data:image/jpeg;base64,{b}"></div><div class="shade"></div><div class="hd2">Ensina Banco · @ensinabanco</div>'
             f'<div class="FC"><div class="pill">{lab}</div><div class="A l fit3">{hl(t)}</div><div class="p">{sub}</div>{SIG(sig)}</div><div class="foot">ARRASTA PRO LADO ›››</div>{fit}',
             top=False, extra_css=RCSS + FCSS + css)
    return h.replace('<body>', '<body class="rb">', 1)

@post('00-12-12-itau-eua')
def pitau():
    w, f = True, 'Itaú Unibanco e FDIC; Money Times, Forbes Brasil e Seu Dinheiro (10/12/2026)'
    return [capa_cheia('nt-retro.jpg', 'Notícia · 10/12/2026', 'Só falta um sim para o Itaú ter **banco nos Estados Unidos**', 'O fundo garantidor americano já aprovou. Agora falta o banco central dos EUA. Arrasta.', pos='96% center'),
            item('O que aconteceu', 'O FDIC **aprovou** o Itaú Bank', 'O aval saiu em 10/12/2026.', w, f, sig=[('FDIC', 'fundo que garante os depósitos nos Estados Unidos, parecido com o FGC no Brasil')]),
            item('O caminho até aqui', 'OCC em agosto, **FDIC agora**', 'Em agosto, o OCC deu o aval preliminar para um banco com licença nacional. Agora veio o segundo sinal verde.', w, f, sig=[('OCC', 'órgão do governo americano que dá a licença para um banco funcionar')]),
            item('O que falta', 'O aval do **Federal Reserve**', 'Depois disso, a previsão é começar a operar em 2027.', w, f, sig=[('Federal Reserve (Fed)', 'o banco central dos Estados Unidos')]),
            item('Para quem', 'Brasileiros que **moram nos EUA**', 'Conta-corrente, cartões e transferências, com sede em Miami e sem comprar um banco local.', w, f),
            fim('Banco brasileiro **indo atrás do cliente**', 'Onde o cliente estiver, o banco quer estar. Entender esse movimento também faz parte da sua carreira.', w, fonte=f)]

def capa_preta(foto, lab, t_html, sub, pos='center'):
    b = base64.b64encode((FOTOS / foto).read_bytes()).decode()
    css = f'''body.rb{{background:#000!important}}.ft{{height:560px}}.ft img{{object-position:{pos}}}
.FB{{top:600px;bottom:150px}}.FB .p{{color:#CDE8DC;font-size:32px}}
.FB .A{{font-size:84px;line-height:1.02}}
.big{{font-size:178px;line-height:.9;color:#35E08F;display:inline-block;vertical-align:baseline}}'''
    fit = ('<script>document.fonts.ready.then(function(){var e=document.querySelector(".fit3");if(!e)return;'
           'var f=parseFloat(getComputedStyle(e).fontSize);while(e.getBoundingClientRect().height>f*0.98*4.2+4&&f>40){f-=2;e.style.fontSize=f+"px";}});</script>')
    h = page('profundo', f'<div class="hd2">Ensina Banco · @ensinabanco</div><div class="ft"><img src="data:image/jpeg;base64,{b}"></div>'
             f'<div class="FB"><div class="pill">{lab}</div><div class="A l">{t_html}</div><div class="p">{sub}</div></div><div class="foot">ARRASTA PRO LADO ›››</div>',
             top=False, extra_css=RCSS + FCSS + css)
    return h.replace('<body>', '<body class="rb">', 1)

def img_cheia(nome):
    b = base64.b64encode((FOTOS / nome).read_bytes()).decode()
    return page('offwhite', f'<img src="data:image/png;base64,{b}" style="position:absolute;inset:0;width:1080px;height:1350px;display:block">', top=False)

def img_topo_eb(nome, lab, t_html, sub):
    b = base64.b64encode((FOTOS / nome).read_bytes()).decode()
    css = '''body.rb{background:#03150F!important}
.bg{position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover}
.pn{position:absolute;left:0;right:0;bottom:0;height:640px;background:linear-gradient(180deg,rgba(3,21,15,0) 0%,rgba(3,21,15,.92) 9%,#03150F 17%,#041C14 100%)}
.pn::before{content:"";position:absolute;left:84px;right:84px;top:118px;height:3px;background:linear-gradient(90deg,#2FC6D6,#35E08F);border-radius:3px}
.TX{position:absolute;left:84px;right:84px;top:858px;display:flex;flex-direction:column;align-items:flex-start;gap:18px}
.TX .pill{margin:0;font-size:22px;padding:9px 22px}
.TX .A{font-size:70px;line-height:1.0;color:#fff}
.TX .p{margin:0;font-size:27px;color:#CDE8DC}
.ft2{position:absolute;left:84px;right:84px;bottom:56px;display:flex;align-items:center;justify-content:space-between}
.eb{display:flex;align-items:center;gap:14px}
.eb .lg{width:62px;height:62px;border-radius:50%;padding:3px;background:linear-gradient(135deg,#2FC6D6,#35E08F)}
.eb .lg div{width:100%;height:100%;border-radius:50%;background:#0B0C0F;display:flex;align-items:center;justify-content:center}
.eb .lg img{width:70%}
.eb .nm{font-family:Poppins;font-weight:700;font-size:24px;color:#fff;display:flex;align-items:center;gap:6px}.eb .nm svg{width:22px;height:22px}
.eb .hd{font-family:Poppins;font-weight:500;font-size:18px;color:#9FB3AA}
.sw2{font-family:Poppins;font-weight:700;font-size:20px;letter-spacing:.2em;color:#35E08F}'''
    from render import LOGO, VERIFIED
    h = page('profundo', f'<img class="bg" src="data:image/png;base64,{b}"><div class="pn"></div>'
             f'<div class="TX"><div class="pill">{lab}</div><div class="A">{t_html}</div><div class="p">{sub}</div></div>'
             f'<div class="ft2"><div class="eb"><div class="lg"><div><img src="data:image/png;base64,{LOGO}"></div></div><div><div class="nm">Ensina Banco{VERIFIED}</div><div class="hd">@ensinabanco</div></div></div><div class="sw2">ARRASTA PRO LADO ›››</div></div>',
             top=False, extra_css=RCSS + css)
    return h.replace('<body>', '<body class="rb">', 1)

@post('00b-15-12-nubank-ias')
def pnuia():
    w, f = True, 'Nubank, página oficial do Nubank para IAs e Comunidade Nubank (14/12/2026)'
    return [capa_cheia('nubank-celular.jpg', 'Notícia · 14/12/2026', 'O **Nubank** abriu a conta para o **ChatGPT** e outras IAs', 'Chega primeiro para parte dos clientes Croma e Ultravioleta. Arrasta.', shift=0, tsize=96),
            item('O que aconteceu', 'O **Nubank para IAs**', 'Lançado em 14/12: o cliente conecta assistentes de IA, como ChatGPT e Claude, direto na conta.', w, f,
                 sig=[('MCP', 'padrão aberto que deixa a IA conversar com outros sistemas, como a conta do banco')]),
            item('O que a IA faz', 'Lê a conta e **resume tudo**', 'Consulta saldo, movimentações, faturas e limites, só o que o cliente liberar. Resume gastos por categoria, compara faturas e confirma se um Pix caiu.', w, f),
            item('E o pagamento?', 'A IA prepara, **o cliente aprova**', 'Ela pode preparar o Pix de uma compra em loja online compatível. Quem aprova é o cliente, com senha no app. A IA nunca paga sozinha.', w, f),
            item('Quem pode usar', 'Liberação **aos poucos**', 'Começa por parte dos clientes Croma e Ultravioleta. Os demais entram em lista de espera. A conexão é gratuita.', w, f,
                 sig=[('Croma e Ultravioleta', 'segmentos de clientes de maior renda do Nubank')]),
            item('E para quem atende?', 'Tarefa a máquina faz. **Conselho é com gente.**', 'O atendimento está indo para a conversa com a IA. Quem aconselha, interpreta e gera confiança ganha espaço.', w, f),
            fim('Você conectaria uma IA **na sua conta?**', 'Comenta aqui. Quer se preparar para esse novo atendimento?', w, fonte=f)]

@post('03b-22-12-pix-fraude')
def ppix():
    w, f = True, 'Banco Central, Resolução BCB nº 587 (18/09/2026)'
    return [capa_cheia('pix-foto.jpg', 'Notícia · Pix', 'Banco terá que avisar quem for marcado por **suspeita de fraude no Pix**', 'A regra vale a partir de 1º de fevereiro de 2027. Arrasta e entenda.', shift=-250, tsize=92),
            item('O que é a marcação', 'O banco pode marcar o cliente por **suspeita de fraude**', 'Desde setembro de 2026, a instituição pode marcar o CPF, o CNPJ ou a chave Pix do cliente com "fundada suspeita de fraude" no DICT. A marca dura 5 anos.', w, f,
                 sig=[('DICT', 'base do Banco Central onde ficam registradas as chaves Pix')]),
            item('O que acontece com quem é marcado', 'Pix **recusado** e chave nova **negada**', 'Com a marca ativa, os Pix ligados a esse cliente são recusados e o pedido de chave Pix nova é negado.', w, f),
            item('A novidade', 'O cliente vai ter que **ser avisado**', 'A partir de 1º de fevereiro de 2027, quem marcar terá que comunicar o cliente: data da marcação, possibilidade de revisão e o canal para pedir. Hoje, muita gente só descobre quando o Pix é recusado.', w, f),
            item('O direito de revisão já vale', 'O cliente pode **pedir para retirar**', 'A instituição tem até 7 dias para decidir. Se a suspeita não se sustentar, a marca deve ser retirada. Quem marca é a instituição, não o Banco Central.', w, f),
            item('O que muda para o bancário', 'Quem domina a regra **sai na frente**', 'Esse pedido de revisão vai chegar no atendimento. Explicar a regra, acolher o cliente e conduzir o processo evita reclamação e processo.', w, f),
            fim('Já atendeu um cliente com **Pix bloqueado** sem saber o motivo?', 'Comenta aqui. Quer atender com segurança e conhecimento?', w, fonte=f)]

@post('07b-29-12-previdencia-tabela')
def pprev():
    f = 'Lei nº 14.803/2024 (Planalto)'
    return [capa('Você não precisa escolher a **tabela da previdência** na hora de contratar', 'Progressiva ou regressiva? A decisão pode esperar.', lab='Previdência'),
            item('Antes era assim', 'A escolha vinha **na adesão**', 'Logo no início do plano, o cliente já tinha que escolher entre tabela progressiva e regressiva. Muita gente escolhia sem saber como ia usar o dinheiro no futuro.', fonte=f),
            item('Agora mudou', 'Dá para decidir **lá na frente**', 'Pela Lei 14.803/2024, a escolha pode ser feita no primeiro resgate ou quando começar a receber o benefício. Ou seja: com a vida real na frente, não no chute.', fonte=f),
            item('Mas atenção à pegadinha', 'Adiar não é **trocar quando quiser**', 'Depois que escolhe, no primeiro resgate ou no início do benefício, a decisão é definitiva.', fonte=f),
            item('Na prática, com o seu cliente', 'Não force a escolha **logo de cara**', 'Explique as duas tabelas, registre que a decisão ficou para depois e retome o tema antes do primeiro resgate.', fonte=f),
            fim('Salva esse post para **revisar antes de atender**', 'Quer aprender a explicar previdência sem economês?', fonte=f)]

if __name__ == '__main__':
    want = sys.argv[1:] or list(POSTS)
    allp = []
    for slug in want:
        d = OUT / slug; d.mkdir(parents=True, exist_ok=True)
        for k, h in enumerate(POSTS[slug](), 1):
            p = d / f'slide-{k:02d}.png'; shoot(h, p); allp.append(p)
        print(slug)
    strip(allp, OUT / '_conferencia.png')
