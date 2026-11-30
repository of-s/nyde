"""Carrossel 'Procure o seu nome': 20 slides com nomes populares e recados de dezembro."""
from pathlib import Path
from render import page as _page, shoot, strip
CHIPC = {'profundo': '#35E08F', 'intenso': '#35E08F', 'petroleo': '#35E08F', 'menta': '#0E9F57', 'offwhite': '#13A85A', 'neon': '#0A1F17'}
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def page(th, inner, *a, extra_css='', **k):
    h = _page(th, inner, *a, extra_css=extra_css + '.nm .chip{color:%s!important}' % CHIPC[th], **k)
    return h.replace('<span>&rarr;</span>', f'<span>{ARROW}</span>')
OUT = Path(__file__).resolve().parents[1] / 'reserva/nomes'; OUT.mkdir(parents=True, exist_ok=True)
NOMES = [('Maria', 'a'), ('João', 'o'), ('Ana', 'a'), ('José', 'o'), ('Amanda', 'a'), ('Lucas', 'o'), ('Juliana', 'a'), ('Carlos', 'o'), ('Fernanda', 'a'),
         ('Pedro', 'o'), ('Patrícia', 'a'), ('Rafael', 'o'), ('Camila', 'a'), ('Marcos', 'o'), ('Aline', 'a'), ('Gabriel', 'o'), ('Bruna', 'a'), ('Paulo', 'o')]
MSG = ['o ano teve dias difíceis, mas dezembro chegou pra você <b>sorrir no fim</b>.',
       'cada atendimento deste mês vai valer a pena. 2026 termina com você <b>no topo</b>.',
       'você se preparou o ano inteiro. Dezembro vai trazer as <b>oportunidades</b> que você merece.',
       'ainda dá tempo de realizar o que você sonhou pra 2026. A gente <b>acredita em você</b>.',
       'você teve coragem até quando ninguém viu. Que dezembro te devolva tudo em <b>conquistas</b>.',
       'cada “não” que você ouviu este ano te preparou pro <b>sim</b> que vem agora.',
       'acredite em você do jeito que a gente acredita: dezembro vai ser <b>o seu mês</b>.',
       'o que você ensinou aos seus clientes este ano voltou em <b>confiança</b>.',
       'mesmo nos dias difíceis, você deu o seu melhor. Você merece um dezembro <b>leve e feliz</b>.',
       'esse é o mês de bater a meta e terminar 2026 com a sensação de <b>dever cumprido</b>.',
       'você não parou nem quando ficou difícil. Que dezembro seja a <b>recompensa</b> de cada passo.',
       'teve dia pesado, e você <b>se levantou</b> todas as vezes. Que orgulho de você!',
       'o seu otimismo contagiou a equipe o ano inteiro. Dezembro vai ser <b>de realização</b>.',
       'o seu cuidado com cada cliente fez diferença em 2026. Você é <b>inspiração</b>.',
       'tudo o que você plantou em 2026 começa a <b>dar fruto</b> agora.',
       'lembre do seu porquê: foi ele que te trouxe até aqui e vai te levar <b>mais longe</b>.',
       'você se reinventou em 2026 e termina o ano <b>mais forte</b> do que começou.',
       'o seu esforço não passou despercebido. Esse mês vai ser <b>incrível</b>.']
VERS = [('Chore no começo para sorrir no fim.', 'Marta'),
        ('Tudo vale a pena se a alma não é pequena.', 'Fernando Pessoa'),
        ('A sorte é o que acontece quando a preparação encontra a oportunidade.', 'Sêneca'),
        ('Tudo o que um sonho precisa para ser realizado é alguém que acredite nele.', 'Roberto Shinyashiki'),
        ('O que a vida quer da gente é coragem.', 'Guimarães Rosa'),
        ('Eu falhei muitas e muitas vezes na vida. E é por isso que eu tenho sucesso.', 'Michael Jordan'),
        ('Se você pensa que pode ou se pensa que não pode, de qualquer forma você está certo.', 'Henry Ford'),
        ('Feliz aquele que transfere o que sabe e aprende o que ensina.', 'Cora Coralina'),
        ('Faça o teu melhor, na condição que você tem, enquanto você não tem condições melhores.', 'Mario Sergio Cortella'),
        ('Comece onde você está. Use o que você tem. Faça o que você pode.', 'Arthur Ashe'),
        ('A vida é como andar de bicicleta. Para manter o equilíbrio, é preciso continuar se movendo.', 'Albert Einstein'),
        ('Ainda assim, eu me levanto.', 'Maya Angelou'),
        ('O otimismo é a fé que leva à realização.', 'Helen Keller'),
        ('A única maneira de fazer um ótimo trabalho é amar o que você faz.', 'Steve Jobs'),
        ('O sucesso é a soma de pequenos esforços repetidos dia após dia.', 'Robert Collier'),
        ('Quem tem um porquê enfrenta quase qualquer como.', 'Friedrich Nietzsche'),
        ('A vida só é possível reinventada.', 'Cecília Meireles'),
        ('Bom mesmo é ser um realista esperançoso.', 'Ariano Suassuna')]
TH = ['profundo', 'menta', 'petroleo', 'offwhite', 'intenso', 'neon']
CSS = """.nm{position:absolute;left:90px;right:90px;top:250px;bottom:190px;display:flex;flex-direction:column;justify-content:center}
.nm .chip{background:none!important;padding:0!important;border-radius:0!important;font-size:26px;letter-spacing:.16em}
.swipe span svg{width:26px;height:26px;display:block}
.nm .big{font-weight:800;font-size:170px;line-height:1;letter-spacing:-.035em}
.nm .msg{font-weight:500;font-size:46px;line-height:1.32;margin-top:34px}.nm .msg b{font-weight:800}
.nm .cite{margin-top:40px;font-weight:500;font-size:27px;line-height:1.45;opacity:.62;max-width:820px}.nm .cite span{font-weight:700;white-space:nowrap}
.share{position:absolute;left:90px;bottom:113px;font-weight:700;font-size:26px;padding:13px 24px;border-radius:999px;z-index:3}"""
STY = {'profundo': ('grad', '#35E08F', 'rgba(255,255,255,.1)', '#fff'), 'intenso': ('grad', '#35E08F', 'rgba(255,255,255,.1)', '#fff'),
       'petroleo': ('grad', '#35E08F', 'rgba(255,255,255,.1)', '#fff'), 'menta': ('#0E9F57', '#0E9F57', '#0F2A20', '#35E08F'),
       'offwhite': ('#16C46A', '#16C46A', '#0F1419', '#35E08F'), 'neon': ('#0A1F17', '#FFFFFF', '#0A1F17', '#35E08F')}
def name_slide(i, T, nome, art, th, msg, ver=None):
    big, b, sbg, sfg = STY[th]
    bigcss = ('background:linear-gradient(90deg,#2FC6D6,#35E08F);-webkit-background-clip:text;background-clip:text;color:transparent' if big == 'grad' else f'color:{big}')
    inner = (f'<div class="nm"><div class="chip">Dezembro 2026</div><div class="big" style="{bigcss}">{nome},</div>'
             f'<div class="msg">{msg.replace("<b>", f"<b style=\'color:{b}\'>")}</div>' +
             (f'<div class="cite">“{ver[0]}” · <span>{ver[1]}</span></div>' if ver else '') + '</div>'
             f'<div class="share" style="background:{sbg};color:{sfg}">Manda pra {"uma" if art == "a" else "um"} {nome} que você conhece 💚</div>')
    return page(th, inner, i, T, swipe=i < T, extra_css=CSS)
if __name__ == '__main__':
    T = 20; ps = []
    ns = [n for n, _ in NOMES]
    rows = ''.join('<div class="r">' + ' · '.join(ns[(j * 5) % 18:] + ns[:(j * 5) % 18]) + '</div>' for j in range(14))
    BGN = (f'<div class="bgn">{rows}</div>')
    CSS_C = CSS + """.bgn{position:absolute;inset:-200px -300px;transform:rotate(-12deg);display:flex;flex-direction:column;justify-content:center;gap:6px;
pointer-events:none;-webkit-mask:radial-gradient(70% 60% at 50% 50%,rgba(0,0,0,.35) 0%,#000 75%);mask:radial-gradient(70% 60% at 50% 50%,rgba(0,0,0,.35) 0%,#000 75%)}
.bgn .r{white-space:nowrap;font-weight:800;font-size:84px;line-height:1.12;letter-spacing:-.02em;color:#fff;opacity:.075}
.bgn .r:nth-child(even){margin-left:-260px;font-weight:600;opacity:.055}
.nm{z-index:2}"""
    cover = page('profundo', BGN + '<div class="nm"><div class="chip">Dezembro 2026</div><div class="big" style="font-size:118px">Procure o seu <span class="kw-grad">nome</span> 👀</div>'
                 '<div class="msg" style="color:#B5D3C7">Arrasta pro lado: dezembro tem um recado pra você.</div></div>', 1, T, swipe=True, extra_css=CSS_C)
    shoot(cover, OUT / 'slide-01.png'); ps.append(OUT / 'slide-01.png')
    for k, (nome, art) in enumerate(NOMES):
        i = k + 2; p = OUT / f'slide-{i:02d}.png'; shoot(name_slide(i, T, nome, art, TH[k % 6], MSG[k], VERS[k]), p); ps.append(p)
    fim = page('intenso', '<div class="nm"><div class="chip">Dezembro 2026</div><div class="big" style="font-size:104px">Não achou o seu <span class="kw-grad">nome?</span></div>'
               '<div class="msg">Comenta aqui o seu nome. O recado é o mesmo: dezembro vai ser <b style="color:#35E08F">o seu mês</b>. 💚</div></div>', 20, T, extra_css=CSS)
    shoot(fim, OUT / 'slide-20.png'); ps.append(OUT / 'slide-20.png')
    strip(ps[:7], OUT / '_conf-1.png'); strip(ps[7:14], OUT / '_conf-2.png'); strip(ps[14:], OUT / '_conf-3.png'); print(len(ps))
