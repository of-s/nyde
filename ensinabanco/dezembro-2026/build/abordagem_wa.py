"""Posts únicos 'Abordagem pronta': conversa de WhatsApp com mensagens da Central do Gerente."""
import json, re
from pathlib import Path
from render import page, shoot, strip, kw

OUT = Path(__file__).resolve().parents[1] / 'reserva/abordagens'
CK = '<svg viewBox="0 0 18 11" width="22" height="14"><path d="M1 6l3 3 6-7M7 9l1 1 7-8" fill="none" stroke="#53BDEB" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CSS = """
body::before{content:"";position:absolute;width:900px;height:900px;left:90px;top:420px;border-radius:50%;
  background:radial-gradient(closest-side,rgba(53,224,143,.28),rgba(47,198,214,.10) 55%,transparent 72%);filter:blur(10px)}
.ttl{position:absolute;left:90px;right:90px;top:206px;z-index:2}
.pill{display:inline-flex;align-items:center;gap:12px;background:rgba(53,224,143,.14);border:2px solid rgba(53,224,143,.45);color:#7CF2BC;
  font-weight:700;font-size:23px;letter-spacing:.14em;text-transform:uppercase;padding:10px 22px;border-radius:999px}
.pill i{width:12px;height:12px;border-radius:50%;background:#35E08F;box-shadow:0 0 0 6px rgba(53,224,143,.25)}
.ttl h2{font-size:74px;line-height:1.05;letter-spacing:-.025em;margin-top:22px;color:#fff}
.stage{position:absolute;left:70px;right:70px;top:400px;bottom:118px;display:flex;align-items:center;z-index:2}
.wcard{width:100%;border-radius:40px;overflow:hidden;background:#EFEAE2;
  box-shadow:0 2px 0 rgba(255,255,255,.35) inset,0 50px 100px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.12)}
.hd{background:#fff;display:flex;align-items:center;gap:18px;padding:22px 30px;border-bottom:1px solid #E9EDEF}
.hd .av{width:66px;height:66px;border-radius:50%;background:linear-gradient(135deg,#CFD8DC,#B0BEC5);display:flex;align-items:flex-end;justify-content:center;overflow:hidden}
.hd .nm{font-weight:700;font-size:30px;line-height:1.1;color:#111B21}.hd .st{font-weight:500;font-size:21px;color:#00A884;margin-top:2px}
.hd .ic{margin-left:auto;display:flex;gap:34px;opacity:.75}
.chat{padding:26px 30px 22px;display:flex;flex-direction:column;gap:12px;
  background-color:#EFEAE2;background-image:radial-gradient(rgba(84,101,111,.07) 2px,transparent 2.6px);background-size:30px 30px}
.day{align-self:center;background:#fff;color:#54656F;font-weight:600;font-size:18px;letter-spacing:.06em;padding:6px 16px;border-radius:10px;box-shadow:0 1px 1px rgba(11,20,26,.08);margin-bottom:6px}
.b{max-width:84%;padding:14px 22px 8px;font-weight:400;font-size:24.5px;line-height:1.38;color:#111B21;box-shadow:0 1px 1.5px rgba(11,20,26,.13);position:relative}
.b p+p{margin-top:12px}.b b{font-weight:600}
.out{align-self:flex-end;background:#D9FDD3;border-radius:18px 4px 18px 18px}
.out.t::after{content:"";position:absolute;right:-12px;top:0;border:0 solid transparent;border-top:16px solid #D9FDD3;border-right:14px solid transparent}
.in{align-self:flex-start;background:#FFF;border-radius:4px 18px 18px 18px}
.in::before{content:"";position:absolute;left:-12px;top:0;border-top:16px solid #fff;border-left:14px solid transparent}
.x{background:#FFE58F;border-radius:5px;padding:0 4px;font-weight:600}
.tm{display:flex;justify-content:flex-end;align-items:center;gap:5px;font-size:17px;color:#667781;margin-top:4px}
.bar{display:flex;align-items:center;gap:12px;padding:0 22px 22px;background:#EFEAE2}
.inp{flex:1;background:#fff;border-radius:999px;padding:15px 24px;font-size:23px;color:#8696A0;display:flex;align-items:center;gap:14px;box-shadow:0 1px 1px rgba(11,20,26,.08)}
.mic{width:62px;height:62px;border-radius:50%;background:#00A884;display:flex;align-items:center;justify-content:center}
.ft{position:absolute;left:0;right:0;bottom:62px;text-align:center;font-weight:600;font-size:25px;color:rgba(255,255,255,.72);z-index:2}
.ft b{color:#35E08F;font-weight:700}
"""
AV = '<svg viewBox="0 0 24 24" width="54" height="54"><circle cx="12" cy="9" r="4.2" fill="#fff"/><path d="M3.5 22c.8-4.6 4.2-7 8.5-7s7.7 2.4 8.5 7z" fill="#fff"/></svg>'
ICV = '<svg viewBox="0 0 24 24" width="34" height="34" fill="#54656F"><path d="M3 7h11a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H3a1 1 0 0 1-1-1V8a1 1 0 0 1 1-1zm14 3.5 5-3v9l-5-3z"/></svg>'
ICP = '<svg viewBox="0 0 24 24" width="30" height="30" fill="#54656F"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>'
BACK = '<svg viewBox="0 0 24 24" width="30" height="30"><path d="M15 5l-7 7 7 7" fill="none" stroke="#54656F" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
MIC = '<svg viewBox="0 0 24 24" width="32" height="32" fill="#fff"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M6 11a6 6 0 0 0 12 0M12 17v4" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'

def fmt(raw):
    t = re.sub(r'\*(.+?)\*', r'<b>\1</b>', raw)
    t = re.sub(r'(R\$ ?XX(?: mil)?|XX ?%|XX)', r'<span class="x">\1</span>', t)
    return ''.join(f'<p>{p}</p>' for p in t.split('\n\n'))

def post(slug, theme, prod, oi, msg, rep, i=None, T=None, out=None):
    chat = (f'<div class="day">HOJE</div>'
            f'<div class="b out t"><p>{oi}</p><div class="tm">09:10 {CK}</div></div>'
            f'<div class="b out">{fmt(msg)}<div class="tm">09:10 {CK}</div></div>'
            f'<div class="b in"><p>{rep}</p><div class="tm">09:14</div></div>')
    inner = (f'<div class="ttl"><div class="pill"><i></i>Abordagem pronta · {prod}</div><h2>Copiou, colou, <span class="kw-grad">vendeu</span>.</h2></div>'
             '<div class="stage"><div class="wcard">'
             f'<div class="hd">{BACK}<div class="av">{AV}</div><div><div class="nm">Cliente</div><div class="st">online</div></div><div class="ic">{ICV}{ICP}</div></div>'
             f'<div class="chat">{chat}</div>'
             f'<div class="bar"><div class="inp">🙂 <span>Mensagem</span></div><div class="mic">{MIC}</div></div></div></div>'
             + ('' if T else '<div class="ft">Mensagem pronta na <b>Central do Gerente</b> · link na bio</div>'))
    p = out or OUT / f'{slug}.png'
    shoot(page(theme, inner, i, T, extra_css=CSS + ('.stage{bottom:104px}' if T else '')), p); return p

CTA_CSS = """
.cta{position:absolute;left:90px;right:90px;top:200px;bottom:150px;display:flex;flex-direction:column;justify-content:center;z-index:2}
.cta .pill{align-self:flex-start}
.cta h2{font-size:82px;line-height:1.04;letter-spacing:-.025em;margin-top:26px;color:#fff}
.cta .sub{font-weight:500;font-size:36px;line-height:1.4;color:#BFE3D2;margin-top:28px;max-width:860px}
.chips{display:flex;flex-wrap:wrap;gap:12px;margin-top:40px}
.chips span{font-weight:600;font-size:25px;color:#E8FFF3;background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.18);padding:10px 20px;border-radius:999px}
.go{margin-top:54px;display:flex;align-items:center;gap:26px;flex-wrap:wrap}
.btn{background:linear-gradient(90deg,#2FC6D6,#35E08F);color:#06170F;font-weight:800;font-size:40px;padding:24px 46px;border-radius:999px}
.or{font-weight:600;font-size:30px;color:#C9E6DA}.or b{color:#35E08F}
"""
def cta(theme, out, i, T):
    prods = ['Crédito', 'Consórcio', 'Seguros', 'Capitalização', 'Investimentos', 'Consignado', 'Cartão', 'Previdência', 'Empresas']
    inner = ('<div class="cta"><div class="pill"><i></i>Central do Gerente</div>'
             '<h2>Gostou? Tem <span class="kw-grad">mais de 600</span> abordagens prontas.</h2>'
             '<div class="sub">Por produto, para banco e cooperativa. Você escolhe, copia e manda no WhatsApp do cliente.</div>'
             '<div class="chips">' + ''.join(f'<span>{x}</span>' for x in prods) + '</div>'
             '<div class="go"><div class="btn">Conheça a Central: link na bio</div></div>'
             '<div class="or" style="margin-top:22px">ou comenta <b>CENTRAL</b> que a gente te manda 💚</div></div>')
    shoot(page(theme, inner, i, T, extra_css=CSS + CTA_CSS), out); return out

CARR = [('carrossel-1-credito', 'profundo', ['ab-credito', 'ab-portabilidade', 'ab-fatura']),
        ('carrossel-2-protecao', 'petroleo', ['ab-seguro', 'ab-seguro-auto', 'ab-previdencia']),
        ('carrossel-3-guardar', 'intenso', ['ab-capitalizacao', 'ab-investimentos', 'ab-debito']),
        ('carrossel-4-planos', 'profundo', ['ab-consorcio', 'ab-fgts', 'ab-antecipacao'])]

POSTS = [
    ('ab-credito', 'profundo', 'Crédito', 'Bom dia! Tudo bem? 😊',
     'Se a ideia é *organizar as contas*, tenho uma boa opção pra você. 💸\n\nO *crédito pessoal* ajuda a juntar tudo numa parcela só, mais leve, com *taxa a partir de XX% ao mês*.\n\nVou cuidar de todo o resto para você. Podemos seguir com isso?',
     'Nossa, tava precisando mesmo! Me manda a simulação?'),
    ('ab-consorcio', 'petroleo', 'Consórcio', 'Oi, tudo bem? 😊',
     'Uma dúvida: você pretende continuar com seu carro atual por mais alguns anos ou já pensa em trocar?\n\nPergunto porque, dependendo do seu planejamento, pode valer a pena começar a organizar essa próxima troca com antecedência, sem precisar tomar uma decisão às pressas.\n\nVocê já tem algum modelo ou faixa de valor em mente?',
     'Penso em trocar sim! Algo até uns R$ 80 mil.'),
    ('ab-capitalizacao', 'intenso', 'Capitalização', 'Boa tarde! Tudo certo por aí? 😊',
     'Já pensou em juntar aos poucos, de forma programada, e ainda concorrer a *prêmios*? 🎟️\n\nCom a *capitalização* você guarda a partir de *R$ 120,00* por mês e participa dos sorteios.\n\nMe confirme por aqui e eu cuido de todo o resto para você. Vamos em frente?',
     'Não conhecia! Como funcionam os sorteios?'),
    ('ab-seguro', 'profundo', 'Seguro', 'Oi! Tudo bem com você? 😊',
     'Deixa eu te fazer uma reflexão: se a sua renda parasse de repente, por quanto tempo a casa se manteria? 💭\n\nÉ justamente pra isso que existe um *seguro*, a partir de *R$ XX* por mês, cuidando de você e da sua família.\n\nVou deixar tudo encaminhado para você aproveitar essa condição. Podemos seguir?',
     'Nunca tinha pensado nisso… me explica melhor?'),
    ('ab-investimentos', 'petroleo', 'Investimentos', 'Bom dia! Tudo certo? 😊',
     'Deixa eu te fazer uma pergunta: o seu dinheiro está trabalhando pra você? 💭\n\nParado na conta, ele perde pra inflação. Numa aplicação simples, com total segurança, ele rende mais e você mantém o acesso quando precisar.\n\nTe mostro as opções que combinam com o seu momento. Vamos dar sequência?',
     'Tá parado na conta mesmo… quanto renderia?'),
    ('ab-portabilidade', 'intenso', 'Consignado', 'Oi, boa tarde! 😊',
     'Vim te mostrar como sobrar mais dinheiro no fim do mês.\n\nPortando seu *consignado* pra cá, dá pra ficar com uma *parcela menor*, com *taxa a partir de XX% ao mês*.\n\nMe manda a sua parcela de hoje que eu te mostro quanto você economiza?',
     'Hoje pago R$ 650. Dá pra baixar?'),
    ('ab-seguro-auto', 'profundo', 'Seguro auto', 'Bom dia! Tudo bem? 😊',
     'Deixa eu te fazer uma pergunta: se acontecesse algo com o seu carro amanhã, quanto sairia do seu bolso? 💭\n\nCom o *seguro auto*, você não leva esse prejuízo, e ainda tem guincho, chaveiro e carro reserva quando precisar.\n\nFaço a cotação com as coberturas que você quiser. Vamos dar sequência?',
     'Nem quero imaginar… faz a cotação pra mim?'),
    ('ab-previdencia', 'petroleo', 'Previdência', 'Oi! Tudo bem com você? 😊',
     'Você já pensou em como vai querer viver quando decidir parar de trabalhar? 💭\n\nA *previdência privada* é uma forma tranquila de se planejar: você guarda um pouco por mês e constrói uma renda pra lá na frente.\n\nMonto um plano com *R$ XX* por mês no seu perfil. Podemos seguir?',
     'Nunca tinha parado pra pensar. Quanto eu precisaria guardar?'),
    ('ab-fatura', 'intenso', 'Cartão', 'Oi, tudo bem? 😊',
     'Deixa eu te ajudar a não cair nos juros altos do rotativo. 📉\n\nEm vez de pagar o mínimo, o *parcelamento da fatura* deixa o valor em parcelas fixas, com *taxa a partir de XX% ao mês*. Você ganha previsibilidade e paga bem menos.\n\nÉ uma condição que vale a pena garantir. Vamos dar sequência?',
     'Ufa, esse mês apertou mesmo. Como eu faço?'),
    ('ab-fgts', 'profundo', 'Financiamento', 'Boa tarde! Tudo certo por aí? 😊',
     'Passando pra te lembrar de um dinheiro que muita gente esquece: o *FGTS*. 🏘️\n\nDá pra usar o seu saldo pra dar entrada, abater parcelas ou reduzir o valor do *financiamento do seu imóvel*.\n\nVocê confere o saldo no app FGTS e, com esse valor, a gente monta a simulação. Podemos seguir?',
     'Eu tenho saldo parado lá! Vou olhar e te mando.'),
    ('ab-debito', 'petroleo', 'Débito automático', 'Bom dia! 😊',
     'Sabe aquela conta que a gente esquece e acaba pagando juros? Com o *débito automático* isso não acontece mais: tudo é pago no prazo, sem multa e sem estresse.\n\nVou deixar configurado para você. Podemos seguir?',
     'Sim!! Sempre esqueço a conta de luz 😅'),
    ('ab-antecipacao', 'intenso', 'Empresas', 'Bom dia! Como estão as vendas? 😊',
     'Deixa eu te ajudar a manter o caixa sempre no azul. 💼\n\nEm vez de esperar 30 ou 60 dias pra receber, você *antecipa* e usa o recurso agora pra comprar melhor ou quitar compromissos.\n\nFaço a simulação com os seus recebíveis. Vamos dar sequência?',
     'Tô precisando pra comprar estoque de fim de ano!'),
]

if __name__ == '__main__':
    ps = [post(*x) for x in POSTS]
    strip(ps, OUT / '_conferencia-wa.png'); print(len(ps))
    by = {x[0]: x for x in POSTS}; allc = []
    for name, cth, slugs in CARR:
        d = OUT / name; d.mkdir(parents=True, exist_ok=True)
        for k, sl in enumerate(slugs, 1):
            allc.append(post(*by[sl], i=k, T=4, out=d / f'slide-{k:02d}.png'))
        allc.append(cta(cth, d / 'slide-04.png', 4, 4))
    strip(allc, OUT / '_conferencia-carrosseis.png'); print('carrosseis', len(allc))
