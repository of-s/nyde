"""Carrossel 'Procure o seu nome': 20 slides com nomes populares e recados de dezembro."""
from pathlib import Path
from render import page, shoot, strip
OUT = Path(__file__).resolve().parents[1] / 'reserva/nomes'; OUT.mkdir(parents=True, exist_ok=True)
NOMES = [('Maria', 'a'), ('João', 'o'), ('Ana', 'a'), ('José', 'o'), ('Amanda', 'a'), ('Lucas', 'o'), ('Juliana', 'a'), ('Carlos', 'o'), ('Fernanda', 'a'),
         ('Pedro', 'o'), ('Patrícia', 'a'), ('Rafael', 'o'), ('Camila', 'a'), ('Marcos', 'o'), ('Aline', 'a'), ('Gabriel', 'o'), ('Bruna', 'a'), ('Paulo', 'o')]
MSG = ['dezembro vai ser o seu mês: metas batidas e o ano fechado com <b>chave de ouro</b>.',
       'cada atendimento deste mês vai valer a pena. 2026 termina com você <b>no topo</b>.',
       'tudo o que você plantou em 2026 começa a <b>dar fruto</b> agora.',
       'esse é o mês de bater a meta e entrar de férias com a sensação de <b>dever cumprido</b>.',
       'dezembro de clientes satisfeitos, bons negócios e muito <b>orgulho do caminho</b>.',
       'o seu esforço não passou despercebido. Esse mês vai ser <b>incrível</b>.']
VERS = [('Tudo vale a pena se a alma não é pequena.', 'Fernando Pessoa'),
        ('A sorte é o que acontece quando a preparação encontra a oportunidade.', 'Sêneca'),
        ('O que a vida quer da gente é coragem.', 'Guimarães Rosa'),
        ('Comece onde você está. Use o que você tem. Faça o que você pode.', 'Arthur Ashe'),
        ('O otimismo é a fé que leva à realização.', 'Helen Keller'),
        ('O sucesso é a soma de pequenos esforços repetidos dia após dia.', 'Robert Collier'),
        ('Feliz aquele que transfere o que sabe e aprende o que ensina.', 'Cora Coralina'),
        ('Se você pensa que pode ou se pensa que não pode, de qualquer forma você está certo.', 'Henry Ford'),
        ('Ainda assim, eu me levanto.', 'Maya Angelou'),
        ('Eu falhei muitas e muitas vezes na vida. E é por isso que eu tenho sucesso.', 'Michael Jordan'),
        ('Bom mesmo é ser um realista esperançoso.', 'Ariano Suassuna'),
        ('A única maneira de fazer um ótimo trabalho é amar o que você faz.', 'Steve Jobs'),
        ('Chore no começo para sorrir no fim.', 'Marta'),
        ('Quem tem um porquê enfrenta quase qualquer como.', 'Friedrich Nietzsche'),
        ('Faça o teu melhor, na condição que você tem, enquanto você não tem condições melhores.', 'Mario Sergio Cortella'),
        ('A vida é como andar de bicicleta. Para manter o equilíbrio, é preciso continuar se movendo.', 'Albert Einstein'),
        ('A vida só é possível reinventada.', 'Cecília Meireles'),
        ('Tudo o que um sonho precisa para ser realizado é alguém que acredite nele.', 'Roberto Shinyashiki')]
TH = ['profundo', 'menta', 'petroleo', 'offwhite', 'intenso', 'neon']
CSS = """.nm{position:absolute;left:90px;right:90px;top:250px;bottom:190px;display:flex;flex-direction:column;justify-content:center}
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
        i = k + 2; p = OUT / f'slide-{i:02d}.png'; shoot(name_slide(i, T, nome, art, TH[k % 6], MSG[k % 6], VERS[k]), p); ps.append(p)
    fim = page('intenso', '<div class="nm"><div class="chip">Dezembro 2026</div><div class="big" style="font-size:104px">Não achou o seu <span class="kw-grad">nome?</span></div>'
               '<div class="msg">Comenta aqui o seu nome. O recado é o mesmo: dezembro vai ser <b style="color:#35E08F">o seu mês</b>. 💚</div></div>', 20, T, extra_css=CSS)
    shoot(fim, OUT / 'slide-20.png'); ps.append(OUT / 'slide-20.png')
    strip(ps[:7], OUT / '_conf-1.png'); strip(ps[7:14], OUT / '_conf-2.png'); strip(ps[14:], OUT / '_conf-3.png'); print(len(ps))
