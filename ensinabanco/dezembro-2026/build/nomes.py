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
VERS = [('Tudo posso naquele que me fortalece.', 'Filipenses 4:13'), ('Entrega o teu caminho ao Senhor, confia nele, e o mais ele fará.', 'Salmos 37:5'),
        ('Tudo tem o seu tempo determinado.', 'Eclesiastes 3:1'), ('Sê forte e corajoso.', 'Josué 1:9'),
        ('O choro pode durar uma noite, mas a alegria vem pela manhã.', 'Salmos 30:5'), ('Consagre ao Senhor tudo o que você faz, e os seus planos serão bem-sucedidos.', 'Provérbios 16:3'),
        ('Os planos do diligente tendem à abundância.', 'Provérbios 21:5'), ('Não nos cansemos de fazer o bem.', 'Gálatas 6:9'),
        ('Até aqui nos ajudou o Senhor.', '1 Samuel 7:12'), ('O Senhor é o meu pastor; nada me faltará.', 'Salmos 23:1'),
        ('Deleita-te no Senhor, e ele satisfará os desejos do teu coração.', 'Salmos 37:4'), ('Em todo trabalho há proveito.', 'Provérbios 14:23'),
        ('Esforçai-vos, e ele fortalecerá o vosso coração.', 'Salmos 31:24'), ('Tudo o que fizerem, façam de todo o coração.', 'Colossenses 3:23'),
        ('Eu sei os planos que tenho para vocês.', 'Jeremias 29:11'), ('O Senhor te guardará de todo mal.', 'Salmos 121:7'),
        ('Os que esperam no Senhor renovam as suas forças.', 'Isaías 40:31'), ('Combati o bom combate, terminei a carreira, guardei a fé.', '2 Timóteo 4:7')]
TH = ['profundo', 'menta', 'petroleo', 'offwhite', 'intenso', 'neon']
CSS = """.nm{position:absolute;left:90px;right:90px;top:250px;bottom:190px;display:flex;flex-direction:column;justify-content:center}
.nm .big{font-weight:800;font-size:170px;line-height:1;letter-spacing:-.035em}
.nm .msg{font-weight:500;font-size:46px;line-height:1.32;margin-top:34px}.nm .msg b{font-weight:800}
.nm .cite{margin-top:40px;font-weight:500;font-size:27px;line-height:1.45;opacity:.62;max-width:820px}.nm .cite span{font-weight:700;white-space:nowrap}
.nm .share{margin-top:44px;align-self:flex-start;font-weight:700;font-size:28px;padding:14px 26px;border-radius:999px}"""
STY = {'profundo': ('grad', '#35E08F', 'rgba(255,255,255,.1)', '#fff'), 'intenso': ('grad', '#35E08F', 'rgba(255,255,255,.1)', '#fff'),
       'petroleo': ('grad', '#35E08F', 'rgba(255,255,255,.1)', '#fff'), 'menta': ('#0E9F57', '#0E9F57', '#0F2A20', '#35E08F'),
       'offwhite': ('#16C46A', '#16C46A', '#0F1419', '#35E08F'), 'neon': ('#0A1F17', '#FFFFFF', '#0A1F17', '#35E08F')}
def name_slide(i, T, nome, art, th, msg, ver=None):
    big, b, sbg, sfg = STY[th]
    bigcss = ('background:linear-gradient(90deg,#2FC6D6,#35E08F);-webkit-background-clip:text;background-clip:text;color:transparent' if big == 'grad' else f'color:{big}')
    inner = (f'<div class="nm"><div class="chip">Dezembro 2026</div><div class="big" style="{bigcss}">{nome},</div>'
             f'<div class="msg">{msg.replace("<b>", f"<b style=\'color:{b}\'>")}</div>'
             f'<div class="share" style="background:{sbg};color:{sfg}">Manda pra {"uma" if art == "a" else "um"} {nome} que você conhece 💚</div>' + (f'<div class="cite">“{ver[0]}” · <span>{ver[1]}</span></div>' if ver else '') + '</div>')
    return page(th, inner, i, T, swipe=i < T, extra_css=CSS)
if __name__ == '__main__':
    T = 20; ps = []
    cover = page('profundo', '<div class="nm"><div class="chip">Dezembro 2026</div><div class="big" style="font-size:118px">Procure o seu <span class="kw-grad">nome</span> 👀</div>'
                 '<div class="msg" style="color:#B5D3C7">Arrasta pro lado: dezembro tem um recado pra você.</div></div>', 1, T, swipe=True, extra_css=CSS)
    shoot(cover, OUT / 'slide-01.png'); ps.append(OUT / 'slide-01.png')
    for k, (nome, art) in enumerate(NOMES):
        i = k + 2; p = OUT / f'slide-{i:02d}.png'; shoot(name_slide(i, T, nome, art, TH[k % 6], MSG[k % 6], VERS[k]), p); ps.append(p)
    fim = page('intenso', '<div class="nm"><div class="chip">Dezembro 2026</div><div class="big" style="font-size:104px">Não achou o seu <span class="kw-grad">nome?</span></div>'
               '<div class="msg">Comenta aqui o seu nome. O recado é o mesmo: dezembro vai ser <b style="color:#35E08F">o seu mês</b>. 💚</div></div>', 20, T, extra_css=CSS)
    shoot(fim, OUT / 'slide-20.png'); ps.append(OUT / 'slide-20.png')
    strip(ps[:7], OUT / '_conf-1.png'); strip(ps[7:14], OUT / '_conf-2.png'); strip(ps[14:], OUT / '_conf-3.png'); print(len(ps))
