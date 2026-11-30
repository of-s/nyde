"""Série 'Abordagem pronta' com mensagens reais da Central do Gerente (proposta)."""
import re
from pathlib import Path
from render import page, shoot, strip, kw

OUT = Path(__file__).resolve().parents[1] / 'reserva/abordagens'

CHAT_CSS = """
.wa{margin-top:10px;border-radius:34px;overflow:hidden;background:#EFEAE2;box-shadow:0 30px 60px rgba(0,0,0,.18)}
.wa-top{background:#0B5C4B;color:#fff;display:flex;align-items:center;gap:18px;padding:22px 30px}
.wa-av{width:64px;height:64px;border-radius:50%;background:#C9D6D2;color:#0B5C4B;font-weight:800;font-size:30px;display:flex;align-items:center;justify-content:center}
.wa-n{font-weight:700;font-size:30px;line-height:1.1}.wa-s{font-weight:500;font-size:22px;opacity:.8}
.wa-body{padding:34px 30px 38px}
.bub{margin-left:auto;max-width:92%;background:#D9FDD3;color:#111B21;border-radius:26px 6px 26px 26px;padding:24px 28px 16px;font-weight:500;font-size:29px;line-height:1.42}
.bub p+p{margin-top:16px}.bub b{font-weight:700}
.bub .x{background:#FFE08A;border-radius:6px;padding:0 6px;font-weight:700}
.bub .tm{text-align:right;font-size:20px;color:#667781;margin-top:8px}
.tip{margin-top:30px;font-weight:600;font-size:27px;color:var(--sub)}
.why{margin-top:36px;display:grid;gap:26px}
.why div{display:flex;gap:26px;align-items:flex-start;font-weight:500;font-size:38px;line-height:1.38}
.why i{font-style:normal;flex:none;width:68px;height:68px;border-radius:50%;background:var(--chip-bg);color:var(--chip-fg);font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center}
.why b{font-weight:800}
"""

def wa_text(raw):
    t = re.sub(r'\*(.+?)\*', r'<b>\1</b>', raw)
    t = re.sub(r'(R\$ ?XX(?: mil)?|XX ?%(?: ao mês)?|XX)', r'<span class="x">\1</span>', t)
    return ''.join(f'<p>{p}</p>' for p in t.split('\n\n'))

def carrossel(slug, capa, msg, tip, why, cta_word):
    T = 4; ps = []
    s1 = page('profundo', f'<div class="safe"><div class="chip">Abordagem pronta</div><h1>{kw(capa[0], "profundo")}</h1>'
              f'<div class="sub">{capa[1]}</div></div>', 1, T, swipe=True)
    s2 = page('offwhite', '<div class="safe" style="top:170px;bottom:170px"><div class="eyebrow">Copia e manda no WhatsApp</div>'
              '<div class="wa"><div class="wa-top"><div class="wa-av">M</div><div><div class="wa-n">Maria · cliente</div><div class="wa-s">online</div></div></div>'
              f'<div class="wa-body"><div class="bub">{wa_text(msg)}<div class="tm">09:12 ✓✓</div></div></div></div>'
              f'<div class="tip">{tip}</div></div>', 2, T, swipe=True, extra_css=CHAT_CSS)
    s3 = page('menta', '<div class="safe"><div class="chip">Por que funciona</div><div class="why">' +
              ''.join(f'<div><i>{k}</i><span>{w}</span></div>' for k, w in enumerate(why, 1)) + '</div></div>', 3, T, swipe=True, extra_css=CHAT_CSS)
    s4 = page('intenso', '<div class="safe"><div class="chip">Central do Gerente</div>'
              f'<h1>{kw("Essa e outras **centenas** de abordagens prontas", "intenso")}</h1>'
              '<div class="sub">Por produto, para banco e cooperativa, prontas pra copiar e colar no WhatsApp.</div>'
              '<div class="sub" style="color:#fff;font-weight:700;margin-top:50px">Link na bio 💚</div></div>', 4, T)
    for k, h in enumerate((s1, s2, s3, s4), 1):
        p = OUT / slug / f'slide-{k:02d}.png'; shoot(h, p); ps.append(p)
    return ps

POSTS = [
    ('seguro-pergunta', ('Como puxar o assunto de **seguro** sem parecer venda', 'Uma pergunta faz o cliente pensar sozinho no que importa.'),
     'Deixa eu te fazer uma reflexão: se a sua renda parasse de repente, por quanto tempo a casa se manteria? 💭\n\nÉ justamente pra isso que existe um *seguro*, a partir de *R$ XX* por mês, cuidando de você e da sua família.\n\nVou deixar tudo encaminhado para você aproveitar essa condição. Podemos seguir?',
     'Troque o <b>XX</b> pelo valor da simulação no seu banco ou cooperativa.',
     ['Começa com uma <b>pergunta</b>, não com o produto.', 'O cliente <b>imagina o cenário</b> e sente a necessidade.', 'O valor por mês fica <b>pequeno</b> perto do risco.'], 'SEGURO'),
]

if __name__ == '__main__':
    import sys
    allp = []
    for slug, capa, msg, tip, why, w in POSTS:
        if len(sys.argv) > 1 and slug not in sys.argv[1:]: continue
        allp += carrossel(slug, capa, msg, tip, why, w); print(slug)
    strip(allp, OUT / '_conferencia.png')
