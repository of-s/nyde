# Penteadeiras Coutinho | Identidade visual

Logo escolhida: monograma **PC infinito** em bronze, com PENTEADEIRAS em letras espaçadas e COUTINHO entre filetes.
Original em `identidade/origem/logo-escolhida.jpg`, traçado vetorial em `identidade/origem/logo-tracado.svg`.

## Pastas

| Pasta | O que tem |
|---|---|
| `marca/` | Logo e monograma em SVG (vetor) e PNG (até 3000 px): metálica, chapadas em cada cor, artes com fundo, perfil, selo e ícones |
| `feed/` | 12 artes 1080 × 1350 de apresentação (padrão, símbolo, logo, cartões, sacola, fachada, gravação na madeira, frase, embalagem, paleta, tipografia, papelaria) |
| `site/` | Favicon 32 px, ícone 180 px (iPhone), ícone 512 px, prévia de link 1200 × 630 e `head.html` com as tags para colar no `<head>` do site |
| `identidade/scripts/` | Código que gera tudo (`prep.py` → `gen.py` → `posts.py` → `previa.py`) |
| `exploracao/` | Primeira rodada de conceitos de monograma (não escolhidos) |

## Paleta

| Cor | Hex |
|---|---|
| Café profundo | `#2B2118` |
| Marrom chocolate | `#59402B` |
| Caramelo | `#89613A` |
| Bronze | `#B58B56` |
| Bege dourado | `#D8B98A` |
| Creme | `#F3E8D3` |

A versão **metálica** (degradê feito só com as cores da paleta) é a principal para redes e site. As versões **chapadas** (uma cor) servem para gravação na madeira, carimbo, bordado, adesivo e hot stamping.

## Tipografia

Jost: Light (300) para textos, Medium (500) para destaques, caixa alta com espaçamento largo para rótulos.

## Regerar

```
pip install shapely fonttools pillow
cd identidade/scripts
python3 prep.py && python3 gen.py && node <skill>/scripts/render_files.js $PWD/jobs.json
python3 posts.py && node render_posts.js /tmp/feed.png
python3 previa.py && node <skill>/scripts/render_files.js $PWD/jobs_previa.json
```

## Pendências

* Confirmar o @ do Instagram usado nos mockups (`@penteadeirascoutinho`).
* Enviar fotos reais das penteadeiras para a versão "logo sobre foto" e para a prévia de link com imagem.
