"""Duas versões do slide final: sem CTA (padrão) e base do CTA com a palavra editável na página."""
import json
from pathlib import Path
from render import kw, page, shoot
from semana2 import qr_b64
OUT = Path(__file__).resolve().parents[1] / 'cta'
POSTS = {  # id: (tema, total de slides, chip, palavra sugerida)
    'consorcio': ('neon', 5, 'Vendas', 'CONSÓRCIO'), 'seguros': ('petroleo', 5, 'Vendas', 'SEGUROS'),
    'invest13': ('menta', 5, 'Vendas', 'INVESTIR'), 'credito': ('petroleo', 5, 'Vendas', 'CRÉDITO'),
    'comece': ('offwhite', 5, 'Virada de ano', 'PREPARADO'), 'prepare': ('petroleo', 5, 'Virada de ano', '2027')}
def pill_style(th):
    if th == 'neon': return dict(bg='#FFFFFF', fg='#0A1F17', btn='#0A1F17', btnfg='#35E08F')
    if th in ('menta', 'offwhite'): return dict(bg='#0F1419', fg='#35E08F', btn='#35E08F', btnfg='#06170F')
    return dict(bg='#FFFFFF', fg='#0E3A47' if th == 'petroleo' else '#0A2E24', btn='grad', btnfg='#06170F')
CSS = """.blk{position:absolute;left:90px;right:90px;top:%dpx;display:flex;flex-direction:column}.blk h1{font-size:%dpx}
.src{position:absolute;left:90px;right:90px;top:%dpx;display:flex;align-items:center;gap:28px;background:#fff;border:2px solid #E6E2D8;border-radius:28px;padding:24px 30px}
.src img{width:150px;height:150px}.src div{font-size:26px;line-height:1.45;color:#5B6B70;font-weight:500}.src b{color:#0F1419}"""
FGC = lambda: (f'<div class="src"><img src="data:image/png;base64,{qr_b64("https://www.fgc.org.br")}"><div><b>Fonte:</b> Fundo Garantidor de Créditos (FGC)'
               '<br>fgc.org.br · FGCoop: fgcoop.coop.br</div></div>')
if __name__ == '__main__':
    for pid, (th, T, chip, word) in POSTS.items():
        d = OUT / pid; d.mkdir(parents=True, exist_ok=True)
        fgc = pid == 'invest13'
        top, pill_y, src_y = (230, 700, 900) if fgc else (330, 780, 0)
        css = CSS % (top, 80, src_y)
        base = (f'<div class="blk"><div class="chip">Material gratuito</div><h1>{kw("Quer receber o **material completo**?", th)}</h1>'
                f'<div class="sub">Comenta a palavra abaixo que a gente te envia.</div></div>' + (FGC() if fgc else ''))
        shoot(page(th, base, T, T, extra_css=css), d / 'cta-base.png')
        sem = (f'<div class="blk"><div class="chip">{chip}</div><h1>{kw("Salva esse post pra usar no **próximo atendimento**.", th)}</h1>'
               f'<div class="sub">E manda pro colega que também vai precisar.</div></div>' + (FGC() if fgc else ''))
        shoot(page(th, sem, T, T, extra_css=css), d / 'sem-cta.png')
        json.dump(dict(pill_y=pill_y, word=word, **pill_style(th)), open(d / 'cta.json', 'w'), ensure_ascii=False)
        print(pid)
