"""Banco de frases: motivacionais (vida e carreira) e humor, estilo tweet, cores variadas."""
from pathlib import Path
import semana3, sarcasmo
from render import shoot, LOGO, VERIFIED, page, strip
OUT = Path(__file__).resolve().parents[1] / 'reserva'
G = "grad"
semana3.TW.update({
 'intenso': dict(bg="radial-gradient(120% 90% at 15% 0%,#07603F 0%,#04432C 45%,#022A1B 100%)", text="#FFFFFF", sub="#A9D3C0", hl=G),
 'petroleo': dict(bg="radial-gradient(120% 90% at 85% 0%,#145062 0%,#0E3A47 45%,#082630 100%)", text="#FFFFFF", sub="#A6C4CC", hl=G),
 'menta': dict(bg="#DDF7EA", text="#0F2A20", sub="#47695C", hl="#0E9F57"),
 'offwhite': dict(bg="#F6F4EE", text="#0F1419", sub="#5B6B70", hl="#16C46A"),
 'neon': dict(bg="linear-gradient(160deg,#3BE69A,#2ED6A8)", text="#0A1F17", sub="#174A35", hl="#FFFFFF")})
sarcasmo.STYLES.update({'menta': dict(bg="#DDF7EA", text="#0F2A20", sub="#47695C"), 'offwhite': dict(bg="#F6F4EE", text="#0F1419", sub="#5B6B70")})
MOT = [
 ('mot-01-ninguem-nasce-sabendo', 'profundo', ["Ninguém nasce sabendo vender.", "Toda pessoa que hoje é <b>referência</b> já travou na primeira ligação."]),
 ('mot-02-nao-parar-de-aprender', 'branco', ["Crescer na carreira não é sobre saber tudo.", "É sobre <b>não parar de aprender</b>."]),
 ('mot-03-cargo-daqui-2-anos', 'petroleo', ["O cargo que você quer daqui a dois anos começa no <b>hábito</b> que você cria hoje."]),
 ('mot-04-capitulo-3', 'menta', ["Comparar a sua carreira com a dos outros é comparar o seu capítulo 3 com o capítulo 20 de alguém.", "Cada um tem o seu <b>tempo</b>."]),
 ('mot-05-dia-ruim', 'intenso', ["Dia ruim não é carreira ruim.", "Respira, descansa e <b>volta amanhã</b>."]),
 ('mot-06-quem-pergunta', 'offwhite', ["Quem pergunta parece que não sabe por cinco minutos.", "Quem não pergunta fica <b>sem saber</b> pra sempre."]),
 ('mot-07-meta-grande', 'profundo', ["Meta grande assusta.", "Divide em pedaços pequenos e faz o <b>primeiro hoje</b>."]),
 ('mot-08-curriculo-atitude', 'branco', ["Seu currículo mostra onde você esteve.", "Sua atitude mostra <b>até onde você pode ir</b>."]),
 ('mot-09-promocao', 'neon', ["Promoção não cai do céu.", "Ela chega pra quem já está fazendo o trabalho do <b>próximo nível</b>."]),
 ('mot-10-bateria', 'petroleo', ["Descansar também faz parte do resultado.", "Ninguém bate meta com a <b>bateria em 1%</b>."]),
 ('mot-11-daqui-um-ano', 'menta', ["Daqui a um ano, você vai <b>agradecer</b> por ter começado hoje."]),
 ('mot-12-nao-e-sorte', 'intenso', ["Quando der certo, vão chamar de sorte.", "Só você vai saber quantos <b>dias difíceis</b> vieram antes."])]
HUM = [
 ('hum-01-duvida-rapidinha', 'branco', ["Cliente: “Vim só tirar uma dúvida rapidinha.”", "47 minutos depois: “E aproveitando, queria ver meu cartão, meu seguro e o consórcio do meu cunhado.”"]),
 ('hum-02-senha-de-sempre', 'profundo', ["Cliente: “Esqueci a senha.”", "Eu: “Qual senha você acha que é?”", "Cliente: “A de sempre.”"]),
 ('hum-03-almoco-de-domingo', 'menta', ["Almoço de domingo. Tio: “Você que trabalha em banco ou cooperativa, qual o melhor investimento?”", "Eu: “Depende do seu objetivo.”", "Tio: “Nossa, nem isso você sabe?”"]),
 ('hum-04-limite-nao-e-dinheiro', 'petroleo', ["Cliente: “Dá pra transferir o limite do cartão pra minha conta?”", "Eu, pela quinta vez no dia, explicando que limite não é dinheiro guardado."]),
 ('hum-05-calma-com-cliente', 'offwhite', ["Eu: atendo 40 clientes no dia sem perder a calma.", "Também eu: perco a paciência na fila do mercado com 3 pessoas na frente."]),
 ('hum-06-so-vim-sacar', 'intenso', ["Cliente: “Só vim sacar o meu salário.”", "Saiu com conta digital, cartão, seguro e uma cota de consórcio."]),
 ('hum-07-contrato', 'branco', ["Cliente que lê o contrato inteiro antes de assinar: raro.", "Cliente que reclama da tarifa que estava escrita no contrato: todo dia."]),
 ('hum-08-salario-sumiu', 'profundo', ["Dia 5: “Caiu o salário!”", "Dia 10: “Banco, cadê o meu dinheiro?”", "O extrato: delivery, streaming e aquela blusinha."]),
 ('hum-09-pix-errado', 'menta', ["Cliente: “Mandei o Pix pra pessoa errada. Vocês não podiam ter percebido?”", "Nós: ainda não lemos pensamento."]),
 ('hum-10-15h59', 'petroleo', ["15h59: cliente entra correndo na agência.", "16h00: “Moço, é rapidinho, é só pra abrir uma conta, fazer um empréstimo e tirar umas dúvidas.”"]),
 ('hum-11-familia-acha', 'offwhite', ["O que a família acha que eu faço: conto dinheiro o dia inteiro.", "O que eu faço: explico, oriento, simulo, negocio e ainda bato meta."]),
 ('hum-13-so-vim-fechar-seguro', 'branco', ["Cliente: “Bom dia! Só vim fechar um seguro de vida.”", "Eu, por fora: “Claro, vamos ver a melhor opção pra você.”", "Eu, por dentro: GRITANDO DE ALEGRIA. 🎉"]),
 ('hum-14-consorcio-decidido', 'intenso', ["Cliente: “Vim fechar um consórcio. Já pesquisei, já decidi e trouxe aqui todas as informações do que eu quero.”", "Eu, por fora: mantendo a postura profissional.", "Eu, por dentro: GRITANDO DE ALEGRIA. 🥳"]),
 ('hum-15-cliente-perfeito', 'menta', ["O cliente perfeito existe:", "chega antes das 16h, já sabe o que quer, leu o contrato e ainda agradece no final. 💚"]),
 ('hum-16-fim-de-mes', 'petroleo', ["Último dia do mês, faltando um seguro pra bater a meta.", "Cliente entra na agência: “Queria fazer um seguro.”", "Eu: “Você foi enviado por Deus?”"]),
 ('hum-12-quero-render-muito', 'intenso', ["Cliente: “Quero um investimento que renda bastante, sem risco nenhum e que eu possa sacar quando quiser.”", "Eu: “Também quero. Ainda não inventaram.”"])]
def humor(style, lines):
    st = sarcasmo.STYLES[style]; body = "".join(f"<p>{l}</p>" for l in lines)
    big = sum(len(l) for l in lines) > 150
    css = sarcasmo.CSS % st + ('.tx p{font-size:50px!important}.tx p + p{margin-top:32px!important}' if big else '')
    inner = (f'<div class="tw"><div class="head"><div class="av"><div><img src="data:image/png;base64,{LOGO}"></div></div>'
             f'<div><div class="nm">Ensina Banco{VERIFIED}</div><div class="hd">@ensinabanco</div></div></div>'
             f'<div class="tx">{body}</div><div class="sig">Bancos e cooperativas · dezembro de 2026</div></div>')
    return page("offwhite", inner, top=False, extra_css=css)
if __name__ == "__main__":
    for folder, items, fn in (('motivacionais', MOT, lambda st, ls: semana3.tweet(st, ls, "Bora crescer. 💚")), ('humor', HUM, humor)):
        (OUT / folder).mkdir(parents=True, exist_ok=True); pngs = []
        for slug, st, ls in items:
            p = OUT / folder / f'{slug}.png'; shoot(fn(st, ls), p); pngs.append(p)
        strip(pngs[:6], OUT / f'_conferencia-{folder}-1.png'); strip(pngs[6:], OUT / f'_conferencia-{folder}-2.png')
        print(folder, len(pngs))
