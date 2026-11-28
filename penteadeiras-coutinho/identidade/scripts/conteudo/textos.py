"""Conteúdo de dezembro da Penteadeiras Coutinho: textos dos posts, stories, carrossel e legendas."""
IG = "@penteadeirascoutinho"
TAGS = "#penteadeira #penteadeiracamarim #decoracaodequarto #cantodabeleza #penteadeirascoutinho"
CTA = "💬 Chama no direct para ver modelos e medidas."
def cap(*p, tags=TAGS): return "\n\n".join(list(p) + [tags])

# ---------- CONTEÚDO (feed) ----------
# tipo: foto | tipo | lista ; foto = índice da foto (1..6)
CONTEUDO = [
 dict(id="peca-de-destaque", tipo="foto", foto="nogueira", eyb="decoração", tit="A peça que <i>muda</i> o quarto", txt="Madeira, espelho e luz certa. A penteadeira virou ponto de destaque do ambiente.",
      cap=cap("A peça que muda o quarto ✨", "A penteadeira deixou de ser só um móvel de apoio. Hoje ela é o ponto de destaque do quarto: madeira natural, tons quentes e um espelho bonito.", "Um canto só seu, para começar o dia com calma.", CTA)),
 dict(id="altura-certa", tipo="lista", eyb="guia rápido", tit="A altura <i>certa</i>", itens=["Tampo entre 72 e 78 cm do chão", "Banqueta cerca de 28 cm mais baixa que o tampo", "Espaço livre para as pernas embaixo", "Espelho na altura dos olhos, sentada"],
      cap=cap("Salva esse post antes de escolher a sua 📌", "Penteadeira boa é aquela em que você senta com conforto.", "✔️ Tampo entre 72 e 78 cm do chão\n✔️ Banqueta cerca de 28 cm mais baixa que o tampo\n✔️ Espaço livre para as pernas\n✔️ Espelho na altura dos olhos", "Ficou em dúvida? A gente ajuda com as medidas 💬")),
 dict(id="luz-camarim", tipo="foto", foto="camarim", eyb="iluminação", tit="Luz certa, <i>maquiagem</i> perfeita", txt="O espelho com luz mostra o tom real da pele e evita erro na base e no contorno.",
      cap=cap("Luz certa, maquiagem perfeita 💡", "O espelho iluminado imita a luz do dia. Você enxerga o tom real da pele e acerta a base, o corretivo e o contorno.", "E a lâmpada de LED não esquenta, então dá para ficar perto do espelho com conforto.", CTA)),
 dict(id="luz-quente-ou-fria", tipo="tipo", bg="cafe", eyb="iluminação", tit="Luz quente <i>ou</i> fria?", txt="Para maquiar, prefira luz neutra, perto da luz do dia. A luz quente fica para criar clima no quarto.",
      cap=cap("Luz quente ou fria? 🤔", "Para maquiar, a melhor escolha é a luz neutra, a mais parecida com a luz do dia. Ela mostra as cores como elas são.", "A luz quente é aconchegante e fica linda no quarto, mas pode enganar na hora da maquiagem.", "Dica: se o seu espelho tiver as duas opções, use a neutra para maquiar e a quente para relaxar ✨")),
 dict(id="tudo-no-lugar", tipo="foto", foto="gaveta", eyb="organização", tit="Tudo no seu <i>lugar</i>", txt="Gavetas com divisórias deixam a bancada livre e cada item fácil de achar.",
      cap=cap("Tudo no seu lugar 🗂️", "Gaveta com divisória muda a rotina: a bancada fica livre e você acha o pincel certo sem procurar.", "Menos bagunça, mais tempo para você.", CTA)),
 dict(id="itens-da-bancada", tipo="lista", eyb="checklist", tit="O que não pode <i>faltar</i>", itens=["Copo para os pincéis", "Bandeja para os perfumes", "Porta-joias com divisórias", "Espelho de aumento", "Uma vela ou difusor"],
      cap=cap("O que não pode faltar na sua bancada ✨", "1. Copo para os pincéis\n2. Bandeja para os perfumes\n3. Porta-joias com divisórias\n4. Espelho de aumento\n5. Uma vela ou difusor", "Poucos itens, bem escolhidos. A bancada fica bonita e funcional.", "Qual desses você já tem? Conta aqui 👇")),
 dict(id="cabe-no-seu-espaco", tipo="tipo", bg="bege", eyb="espaços pequenos", tit="Cabe no seu <i>espaço</i>", txt="A penteadeira suspensa deixa o piso livre e o quarto mais leve.",
      cap=cap("Cabe no seu espaço. E no seu estilo 🤍", "Quarto pequeno também pode ter um canto da beleza. A penteadeira suspensa fica presa na parede, deixa o piso livre e o ambiente parece maior.", "Ideal para apartamento.", CTA)),
 dict(id="meca-antes", tipo="lista", bg="choc", eyb="antes de comprar", tit="Meça <i>antes</i>", itens=["A largura da parede livre", "A profundidade até a cama ou a porta", "A distância até a tomada", "Por onde a luz natural entra"],
      cap=cap("Antes de comprar, meça 📏", "✔️ A largura da parede livre\n✔️ A profundidade até a cama ou a porta\n✔️ A distância até a tomada, para o espelho com luz\n✔️ Por onde entra a luz natural", "Com essas medidas, a gente indica o modelo certo para o seu quarto.", "💬 Manda as medidas no direct.")),
 dict(id="ritual", tipo="tipo", bg="cafe", eyb="autocuidado", tit="O seu <i>ritual</i>", txt="Perfume, uma vela acesa e cinco minutos só seus antes de sair.",
      cap=cap("O seu ritual 🕯️", "Perfume, uma vela acesa, a música de que você gosta e cinco minutos só seus antes de sair.", "A penteadeira é o lugar desse momento.", "Como é o seu ritual da manhã? Conta pra gente 👇")),
 dict(id="espelho-sem-manchas", tipo="lista", eyb="limpeza", tit="Espelho <i>sem</i> manchas", itens=["Use pano de microfibra seco", "Borrife o limpador no pano, não no espelho", "Passe em movimentos de S", "Na moldura de madeira, só pano levemente úmido"],
      cap=cap("Espelho brilhando, sem manchas ✨", "1. Use pano de microfibra\n2. Borrife o limpador no pano, não direto no espelho\n3. Passe em movimentos de S, de cima para baixo\n4. Na moldura de madeira, só pano levemente úmido", "Salva para a próxima faxina 📌")),
 dict(id="toque-natural", tipo="foto", foto="natural", eyb="estilo", tit="Toque <i>natural</i>", txt="Palha, madeira clara e plantas secas para um quarto leve e aconchegante.",
      cap=cap("Toque natural 🌾", "Palha, madeira clara e plantas secas. O estilo natural deixa o quarto leve e aconchegante.", "Combina com roupa de cama em linho e tons de bege.", CTA)),
 dict(id="nao-e-so-maquiagem", tipo="tipo", bg="creme", eyb="uso", tit="Não é só para <i>maquiagem</i>", txt="Skincare, cabelo, joias e até um cantinho para escrever. A penteadeira acompanha a sua rotina.",
      cap=cap("Penteadeira não é só para maquiagem 💛", "✔️ Skincare de manhã e à noite\n✔️ Cabelo e acessórios\n✔️ Joias e perfumes organizados\n✔️ Um cantinho para escrever ou ler", "Ela acompanha a sua rotina inteira.")),
 dict(id="por-frequencia", tipo="lista", eyb="organização", tit="Organize por <i>uso</i>", itens=["Todo dia: na bancada", "Toda semana: na primeira gaveta", "De vez em quando: nas gavetas de baixo", "Vencidos: fora"],
      cap=cap("O segredo da penteadeira organizada 🗂️", "Organize pela frequência de uso:", "✔️ Todo dia: na bancada\n✔️ Toda semana: na primeira gaveta\n✔️ De vez em quando: nas gavetas de baixo\n✔️ Vencidos: fora", "Simples assim. Salva para colocar em prática 📌")),
 dict(id="frase-espelho", tipo="tipo", bg="choc", eyb="", tit="Comece o dia diante de um <i>espelho</i> bonito", txt="",
      cap=cap("Comece o dia diante de um espelho bonito ✨", "Pequenos rituais mudam o dia inteiro.")),
 dict(id="madeira-que-dura", tipo="lista", bg="creme", eyb="cuidados", tit="Madeira que <i>dura</i>", itens=["Limpe com pano seco ou levemente úmido", "Evite sol direto o dia todo", "Perfumes sempre sobre uma bandeja", "Nada de produtos com álcool no verniz"],
      cap=cap("Como cuidar da sua penteadeira de madeira 🤎", "✔️ Pano seco ou levemente úmido\n✔️ Evite sol direto o dia inteiro\n✔️ Perfumes e esmaltes sempre sobre uma bandeja\n✔️ Nada de álcool no verniz", "Com esses cuidados, ela fica bonita por muitos anos.")),
 dict(id="canto-da-beleza", tipo="foto", foto="nogueira", eyb="passo a passo", tit="Monte o seu <i>canto</i>", txt="Tomada perto, luz boa, banqueta confortável e um espelho que você ama.",
      cap=cap("Monte o seu canto da beleza ✨", "1. Escolha uma parede com tomada perto\n2. Aproveite a luz natural ou use espelho iluminado\n3. Banqueta confortável, na altura certa\n4. Um espelho que você ama", CTA)),
]

# ---------- DATAS ----------
DATAS = [
 dict(id="presente", d="05/12", tipo="foto", foto="camarim", eyb="natal", tit="O presente que ela vai <i>usar</i> todo dia", txt="Uma penteadeira é presente para o ano inteiro.",
      cap=cap("O presente que ela vai usar todos os dias 🎁", "Uma penteadeira é presente para o ano inteiro: todo dia de manhã, toda noite antes de dormir.", "Quer presentear neste Natal? Fale com a gente para ver modelos e prazos 💬")),
 dict(id="encomende", d="10/12", tipo="tipo", bg="cafe", eyb="natal", tit="Para chegar <i>antes</i> do Natal", txt="Fale com a gente agora e confira os prazos de entrega.",
      cap=cap("Quer a sua penteadeira antes do Natal? 🎄", "Fale com a gente agora para conferir modelos e prazos de entrega para a sua região.", "Quanto antes, melhor 💬")),
 dict(id="retrospectiva", d="20/12", tipo="tipo", bg="creme", eyb="2026", tit="Obrigada por <i>2026</i>", txt="Cada penteadeira entregue virou o canto preferido de alguém.",
      cap=cap("Obrigada por 2026 🤎", "Cada penteadeira entregue este ano virou o canto preferido de alguém. Obrigada por confiar na Penteadeiras Coutinho.", "Que venham muitos rituais em 2027 ✨")),
 dict(id="vespera", d="24/12", tipo="tipo", bg="choc", eyb="véspera de natal", tit="Uma noite <i>especial</i>", txt="Que a sua noite seja leve, bonita e cheia de afeto.",
      cap=cap("Uma noite especial ✨", "Que a sua noite de Natal seja leve, bonita e cheia de afeto.", "Boas festas, com carinho, Penteadeiras Coutinho 🤎")),
 dict(id="natal", d="25/12", tipo="tipo", bg="cafe", eyb="25 de dezembro", tit="Feliz <i>Natal</i>", txt="Com carinho, Penteadeiras Coutinho.",
      cap=cap("Feliz Natal 🎄", "Que o seu dia seja cheio de amor, mesa farta e gente querida.", "Com carinho, Penteadeiras Coutinho 🤎")),
 dict(id="ano-novo", d="31/12", tipo="tipo", bg="cafe", eyb="2027", tit="Feliz <i>Ano</i> Novo", txt="Que 2027 traga muitos começos diante do espelho.",
      cap=cap("Feliz Ano Novo ✨", "Que 2027 traga muitos começos bonitos diante do espelho.", "Obrigada por estar com a gente. Até o ano que vem 🥂")),
]

# ---------- ESTILOS ----------
ESTILOS = [
 dict(id="camarim", n="Camarim", tr=["Espelho com lâmpadas", "Luz de maquiadora", "Para quem maquia todo dia"]),
 dict(id="suspensa", n="Suspensa", tr=["Presa na parede", "Piso livre", "Ótima para apartamento"]),
 dict(id="compacta", n="Compacta", tr=["Espelho dobrável", "Ocupa pouco espaço", "Fácil de mudar de lugar"]),
 dict(id="classica", n="Clássica", tr=["Gavetas dos dois lados", "Muito espaço para guardar", "Visual atemporal"]),
 dict(id="natural", n="Natural", tr=["Palha e madeira clara", "Quarto leve e aconchegante", "Combina com linho e plantas"]),
 dict(id="minimalista", n="Minimalista", tr=["Linhas retas", "Espelho redondo", "Bancada limpa"]),
]
for e in ESTILOS:
    e["cap"] = cap(f"Estilo {e['n']} ✨", "\n".join("✔️ " + t for t in e["tr"]), "Qual estilo combina mais com você? Conta aqui 👇")

# ---------- CARROSSEL ----------
CARROSSEL = [
 dict(t="capa", tit="Como escolher a <i>penteadeira</i> ideal", txt="5 perguntas antes de comprar"),
 dict(t="passo", n="01", tit="Quanto <i>espaço</i> você tem?", txt="Meça a parede livre e a distância até a cama. Para quarto pequeno, prefira a suspensa ou a compacta."),
 dict(t="passo", n="02", tit="Para que você vai <i>usar</i>?", txt="Maquiagem todo dia pede bancada larga. Skincare e joias pedem gavetas com divisórias."),
 dict(t="passo", n="03", tit="Como é a <i>luz</i>?", txt="Pouca luz natural? Escolha espelho iluminado, com luz neutra para maquiar."),
 dict(t="passo", n="04", tit="Quanto precisa <i>guardar</i>?", txt="Conte os itens que você usa. Gaveta funda para secador, rasa para maquiagem."),
 dict(t="passo", n="05", tit="Qual é o seu <i>estilo</i>?", txt="Camarim, natural, clássica ou minimalista. Ela precisa combinar com o resto do quarto."),
 dict(t="fim", tit="Ficou em <i>dúvida</i>?", txt="Manda as medidas do seu quarto no direct que a gente indica o modelo certo."),
]
CAP_CARROSSEL = cap("Como escolher a penteadeira ideal 🤎", "Arrasta para o lado e responda às 5 perguntas antes de comprar 👉", "Salva para consultar depois 📌")

# ---------- STORIES (9:16) ----------
STORIES = [
 dict(id="bom-dia", tipo="foto", foto="nogueira", tit="Bom dia <i>daqui</i>", tip="Poste de manhã. Use o sticker de música no espaço livre."),
 dict(id="enquete-luz", tipo="tipo", bg="cafe", tit="Luz quente <i>ou</i> fria?", tip="Adicione o sticker de enquete no espaço livre: Quente / Fria."),
 dict(id="pergunte", tipo="tipo", bg="creme", tit="Pergunte sobre <i>penteadeiras</i>", tip="Adicione a caixinha de perguntas no espaço livre."),
 dict(id="novo-post", tipo="foto", foto="gaveta", tit="Post novo no <i>feed</i>", tip="Compartilhe o post do dia por cima desta arte."),
 dict(id="qual-estilo", tipo="tipo", bg="choc", tit="Qual é o seu <i>estilo</i>?", tip="Use o sticker de teste com as opções: Camarim, Natural, Clássica, Minimalista."),
 dict(id="contagem-natal", tipo="tipo", bg="cafe", tit="Falta pouco para o <i>Natal</i>", tip="Adicione o sticker de contagem regressiva para 25/12."),
 dict(id="encomende", tipo="foto", foto="camarim", tit="Encomende para o <i>Natal</i>", tip="Use o sticker de link apontando para o WhatsApp ou o direct."),
 dict(id="feliz-2027", tipo="tipo", bg="cafe", tit="Feliz <i>2027</i>", tip="Poste no dia 31/12 com a contagem regressiva para meia-noite."),
]
