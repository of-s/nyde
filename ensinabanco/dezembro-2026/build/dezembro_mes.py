"""Dois posts sobre o mês de dezembro: repetição da palavra e calendário."""
import calendar
from pathlib import Path
from render import page, shoot, kw
OUT = Path(__file__).resolve().parents[1] / 'reserva/dezembro'; OUT.mkdir(parents=True, exist_ok=True)
# ---- opção 1: repetição
LINHAS = ['metas batidas', 'clientes satisfeitos', 'conversas que viram negócio', 'aprender coisa nova',
          'agradecer quem ajudou', 'descansar sem culpa', 'fechar o ano com orgulho']
css1 = """
.rep{position:absolute;left:90px;right:90px;top:240px;bottom:170px;display:flex;flex-direction:column;justify-content:center;gap:14px}
.rep p{font-weight:800;font-size:46px;line-height:1.08;letter-spacing:-.015em;color:rgba(255,255,255,.28)}
.rep p span{background:linear-gradient(90deg,#2FC6D6,#35E08F);-webkit-background-clip:text;background-clip:text;color:transparent}
.rep p.last{color:#fff}.rep p.last span{color:#35E08F;-webkit-text-fill-color:#35E08F;background:none}
.rep .end{margin-top:26px;font-weight:500;font-size:32px;color:#B5D3C7}
"""
body = ''.join(f'<p class="{"last" if i == len(LINHAS) - 1 else ""}">Dezembro de <span>{l}</span>.</p>' for i, l in enumerate(LINHAS))
shoot(page('profundo', f'<div class="rep">{body}<div class="end">Que seja um mês incrível. 💚</div></div>', extra_css=css1), OUT / 'dezembro-repeticao.png')
# ---- opção 2: calendário
cal = calendar.Calendar(firstweekday=6).monthdayscalendar(2026, 12)
hd = ''.join(f'<div class="h">{d}</div>' for d in ['D', 'S', 'T', 'Q', 'Q', 'S', 'S'])
cells = ''.join(''.join(f'<div class="c{" x" if d == 31 else ""}{" o" if d == 0 else ""}">{d or ""}</div>' for d in w) for w in cal)
css2 = """
.cal{position:absolute;left:90px;right:90px;top:240px;bottom:170px;display:flex;flex-direction:column;justify-content:center}
.mes{font-weight:800;font-size:40px;letter-spacing:.16em;text-transform:uppercase;color:#0E9F57;margin-bottom:18px}
.grid{display:grid;grid-template-columns:repeat(7,1fr);gap:10px}
.grid .h{text-align:center;font-weight:700;font-size:24px;color:#47695C;padding-bottom:4px}
.grid .c{aspect-ratio:1.35;display:flex;align-items:center;justify-content:center;border-radius:18px;background:rgba(15,42,32,.06);font-weight:600;font-size:28px;color:#0F2A20}
.grid .c.o{background:none}
.grid .c.x{background:linear-gradient(135deg,#2FC6D6,#35E08F);color:#06170F;font-weight:800;box-shadow:0 10px 24px rgba(14,159,87,.35)}
.cal h1{font-size:58px;margin-top:36px;line-height:1.12}
"""
shoot(page('menta', f'<div class="cal"><div class="mes">Dezembro 2026</div><div class="grid">{hd}{cells}</div>'
           f'<h1>{kw("31 dias para terminar 2026 do jeito que você quer **começar 2027**.", "menta")}</h1></div>', extra_css=css2), OUT / 'dezembro-calendario.png')
print('ok')
