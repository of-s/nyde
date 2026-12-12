"""Capa no estilo faixas: fundo preto, foto recortada em faixas arredondadas e manchete com peso misto."""
import base64, sys
from pathlib import Path
from render import page, shoot, LOGO, VERIFIED

FOTOS = Path(__file__).resolve().parents[2] / 'novo-calendario/fotos'

def capa(foto, chip, titulo_html, sub, out):
    b = base64.b64encode((FOTOS / foto).read_bytes()).decode()
    X, Y, W, H = 90, 220, 900, 620           # área da foto
    widths = [270, 230, 190, 160]; gap = 16; x = X
    tiras = ''
    shapes = ['60px 220px 60px 220px', '220px 60px 220px 60px', '60px 200px 60px 200px', '200px 60px 200px 60px']
    for k, w in enumerate(widths):
        tiras += (f'<div class="t" style="left:{x}px;width:{w}px;border-radius:{shapes[k]};'
                  f'background-position:-{x - X}px 0"></div>')
        x += w + gap
    css = f"""
body{{background:#000!important;color:#fff}}
.hdr{{position:absolute;left:90px;top:80px;display:flex;align-items:center;gap:18px}}
.hdr .lg{{width:78px;height:78px;border-radius:50%;padding:4px;background:linear-gradient(135deg,#2FC6D6,#35E08F)}}
.hdr .lg div{{width:100%;height:100%;border-radius:50%;background:#0B0C0F;display:flex;align-items:center;justify-content:center}}
.hdr .lg img{{width:70%}}
.hdr .nm{{font-weight:700;font-size:30px;display:flex;align-items:center;gap:8px}}.hdr .nm svg{{width:28px;height:28px}}
.hdr .hd{{font-weight:500;font-size:22px;color:#9FB3AA}}
.t{{position:absolute;top:{Y}px;height:{H}px;background-image:url(data:image/png;base64,{b});background-size:{W + 40}px auto;background-repeat:no-repeat}}
.txt{{position:absolute;left:90px;right:90px;top:{Y + H + 46}px;display:flex;flex-direction:column;align-items:flex-start;gap:20px}}
.chip{{background:#35E08F;color:#06170F;font-weight:800;font-size:22px;letter-spacing:.12em;text-transform:uppercase;padding:9px 20px;border-radius:999px}}
.tt{{font-size:64px;line-height:1.08;letter-spacing:-.02em;font-weight:400}}
.tt b{{font-weight:800}}
.tt .g{{background:linear-gradient(90deg,#2FC6D6,#35E08F);-webkit-background-clip:text;background-clip:text;color:transparent}}
.sb{{font-weight:500;font-size:28px;line-height:1.4;color:#A9C9BC}}
.sw{{position:absolute;right:90px;bottom:62px;font-weight:700;font-size:22px;letter-spacing:.2em;color:#35E08F}}
"""
    inner = (f'<div class="hdr"><div class="lg"><div><img src="data:image/png;base64,{LOGO}"></div></div>'
             f'<div><div class="nm">Ensina Banco{VERIFIED}</div><div class="hd">@ensinabanco</div></div></div>'
             f'{tiras}<div class="txt"><div class="chip">{chip}</div><div class="tt">{titulo_html}</div><div class="sb">{sub}</div></div><div class="sw">ARRASTA ›››</div>')
    shoot(page('offwhite', inner, top=False, extra_css=css), out)

if __name__ == '__main__':
    out = Path(__file__).resolve().parents[2] / 'novo-calendario/00-12-12-itau-eua/capa-faixas.png'
    capa('eua-bandeira.png', 'Notícia · 10/12/2026',
         'O <b>Itaú</b> está a um passo de ter <b class="g">banco próprio nos EUA</b>',
         'O fundo garantidor americano aprovou. Agora falta o banco central dos Estados Unidos.', out)
    print(out)
