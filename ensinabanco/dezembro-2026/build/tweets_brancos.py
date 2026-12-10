"""Carrosséis de tweets em fundo branco (estilo do post que mais engajou)."""
from render import ROOT, strip, shoot
from extras import tweet

OUT = ROOT / 'reserva/tweets-brancos'
CARR = {
 'carrossel-1-agencia': [
  ['Cliente: “Quero fazer um Pix, mas esqueci a senha do app.”', 'Eu: “Tudo bem, a gente recupera pelo e-mail.”', 'Cliente: “Esqueci o e-mail também. E troquei de celular.”'],
  ['Cliente: “Moça, o 13º cai hoje?”', 'Eu: “Depende da empresa onde você trabalha.”', 'Cliente: “Mas você não consegue ver aí no sistema?”'],
  ['Cliente: “Dá pra aumentar o meu limite?”', 'Eu: “Vou fazer a análise.”', 'Cliente: “Mas é rapidinho, é só apertar o botão.”'],
  ['Fila de dezembro: 23 pessoas.', 'A pessoa na minha frente: “Só vou atualizar o cadastro e ver uma coisinha.”'],
  ['Cliente: “Já fiz tudo pelo app.”', 'Também o cliente: “Mas vim aqui pra você conferir se deu certo.”'],
  ['Emprestei a minha caneta pra um cliente às 10h.', 'Três clientes depois, ela já tinha mudado de cidade.'],
  ['15h58: “Ainda dá tempo?”', 'Eu, que só vou sair da agência às 19h: “Dá sim.” 😅'],
 ],
 'carrossel-2-ja-ouviu': [
  ['Cliente: “Quero a parcela menor.”', 'Eu: “Podemos aumentar o prazo.”', 'Cliente: “Não, quero o mesmo prazo e a parcela menor.”'],
  ['Cliente: “Não recebi o código.”', 'O código: chegou no celular que está na mão dele.'],
  ['Cliente: “Vocês trocaram o meu cartão sem avisar!”', 'O cartão: venceu.'],
  ['Cliente: “Eu não fiz essa compra!”', 'Eu mostro o extrato.', 'Cliente: “Ah… foi lá em casa.”'],
  ['Cliente: “Trouxe RG, CPF e comprovante de residência.”', 'Eu, emocionada.', 'O comprovante: de 2019.'],
  ['Cliente: “Pode me ligar mais tarde?”', 'Eu ligo mais tarde.', 'Cliente: “Quem fala?”'],
  ['Cliente: “Meu filho vai abrir uma conta.”', 'Eu: “Ótimo! Ele pode vir com os documentos?”', 'Cliente: “Não pode vir, não tem os documentos e não quer assinar nada.”'],
 ],
}
if __name__ == '__main__':
    allp = []
    for name, tws in CARR.items():
        d = OUT / name; d.mkdir(parents=True, exist_ok=True)
        for k, lines in enumerate(tws, 1):
            p = d / f'slide-{k:02d}.png'; shoot(tweet('branco', lines), p); allp.append(p)
        print(name, len(tws))
    strip(allp, OUT / '_conferencia.png')
