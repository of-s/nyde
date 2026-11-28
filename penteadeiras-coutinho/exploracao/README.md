# Penteadeiras Coutinho | Identidade visual (fase 1: monograma)

Quatro construções diferentes do monograma **PC**, cada uma com prancha própria, assinatura em duas versões tipográficas e testes de aplicação.

## Pranchas

| Conceito | Ideia central | Prancha |
|---|---|---|
| 01 Traço contínuo | Um único gesto desenha o C e se curva para dentro formando o bojo do p. O topo do C é também o topo do p. A haste atravessa o C com um respiro de espaço negativo. | `apresentacao/conceito-01.png` |
| 02 O p que vira C | O bojo do p se abre e passa a ser o C. A haste é o dorso do C. Alto contraste (haste firme, curvas finas) e terminal em gota. | `apresentacao/conceito-02.png` |
| 03 Infinito | O bojo do p e o C são os dois laços de um infinito, com cruzamento por cima e por baixo. A haste do p desce do laço esquerdo. | `apresentacao/conceito-03.png` |
| 04 Geométrico | O C envolve o p em anéis concêntricos de mesma espessura. O espaço negativo separa as letras onde elas se cruzam. | `apresentacao/conceito-04.png` |

## Arquivos vetoriais (`svg/`)

Todos os desenhos estão convertidos em curvas (sem dependência de fonte instalada).

* `monograma-0N-cafe.svg` e `monograma-0N-creme.svg`: símbolo isolado, fundo transparente.
* `assinatura-0N-serif.svg`: Penteadeiras em serifa (Cormorant Garamond) + COUTINHO espaçado (Jost).
* `assinatura-0N-script.svg`: Penteadeiras em caligrafia (Pinyon Script) + COUTINHO espaçado (Jost).
* `-negativo`: versões para fundo escuro (creme e bege dourado).

## Paleta

| Cor | Hex | Uso sugerido |
|---|---|---|
| Café profundo | `#2B2118` | Símbolo e nome |
| Marrom chocolate | `#59402B` | Fundos escuros, textos de apoio |
| Caramelo | `#89613A` | COUTINHO |
| Bronze | `#B58B56` | Versão monocromática, hot stamping |
| Bege dourado | `#D8B98A` | Símbolo sobre café |
| Creme | `#F3E8D3` | Fundo principal |

## Leitura de desempenho

| | 01 | 02 | 03 | 04 |
|---|---|---|---|---|
| Leitura do P e do C | boa | ótima | ótima | ótima |
| Tamanho pequeno (perfil, favicon) | boa | média (traços finos) | boa | ótima |
| Gravação / corte na madeira | ótima (monolinha) | média | ótima | ótima |
| Personalidade de grife | alta | muito alta | média | alta |

## Fonte do desenho (`fonte/`)

Os monogramas são construídos por geometria em `fonte/mono.py` (círculos, arcos e tangentes calculados) e exportados por `fonte/build.py`. Para regerar: `pip install shapely fonttools` e `python3 build.py` dentro de `fonte/`. As fontes usadas (licença OFL, uso comercial livre) estão em `fonte/fonts/`.
