"""Monta dezembro-2026/feed/ a partir do plano: uma pasta por data, legendas e CALENDARIO.md."""
import json, re, shutil, datetime
from pathlib import Path
B = Path(__file__).resolve().parents[1]; CAL = Path('/tmp/claude-0/-home-user/4a54c211-538d-5ca8-a777-cb74593bf2f6/scratchpad/cal')
FEED = B / 'feed'; shutil.rmtree(FEED, ignore_errors=True); FEED.mkdir()
plan = json.load(open(B / 'calendario/plano.json'))
WD = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom']
SRC = {'consorcio': 'semana-1/post-03-consorcio', 'vs': 'semana-1/post-02-humor-dezembro', 'cap': 'semana-1/post-01-capitalizacao',
       'seguros': 'semana-2/post-08-seguros', 'dividas': 'semana-1/post-04-dividas', 'credito': 'semana-3/post-12-credito-janeiro',
       'invest13': 'semana-2/post-06-13-salario-investir', 'script': 'semana-3/post-13-script-fim-de-ano', 'comofoi': 'semana-3/post-11-como-foi-2026',
       'comece': 'semana-4/post-15-comece-2027', 'negociacao': 'semana-2/post-09-negociacao', 'vespera': 'semana-4/post-16-vespera-de-natal',
       'natal': 'semana-4/post-17-feliz-natal', 'retro': 'semana-5/post-20-retrospectiva-2026', 'prepare': 'semana-5/post-18-prepare-2027',
       'reveillon': 'semana-5/post-19-reveillon'}
META = {'consorcio': ('Consórcio para 2027', 'Venda', 'Carrossel'), 'vs': ('Humor: dezembro vs banco', 'Humor', 'Estático'),
        'cap': ('Capitalização com o 13º', 'Venda', 'Carrossel'), 'seguros': ('Seguros para 2027', 'Venda', 'Carrossel'),
        'dividas': ('Organizar as dívidas', 'Valor', 'Carrossel'), 'credito': ('Crédito de janeiro', 'Venda', 'Carrossel'),
        'invest13': ('13º: investir com segurança', 'Venda', 'Carrossel'), 'script': ('Script de fim de ano', 'Valor', 'Carrossel'),
        'comofoi': ('Como foi o seu 2026?', 'Virada', 'Carrossel'), 'comece': ('Comece 2027 preparado', 'Virada', 'Carrossel'),
        'negociacao': ('3 macetes de negociação', 'Valor', 'Carrossel'), 'vespera': ('Véspera de Natal', 'Natal', 'Estático'),
        'natal': ('Feliz Natal', 'Natal', 'Estático'), 'retro': ('Retrospectiva 2026 (manchetes)', 'Manchetes', 'Carrossel'),
        'prepare': ('Prepare seu 2027', 'Virada', 'Carrossel'), 'reveillon': ('Feliz 2027', 'Réveillon', 'Carrossel'),
        'reel': ('Reels animado da Central', 'Central', 'Reels'),
        'seg-07': ('Motivacional da semana', 'Motivacional', 'Tweet'), 'seg-14': ('Motivacional da semana', 'Motivacional', 'Tweet'),
        'seg-21': ('Motivacional da semana', 'Motivacional', 'Tweet'), 'seg-28': ('Motivacional da semana', 'Motivacional', 'Tweet'),
        'tw-invest': ('Tweet: investimento sem risco', 'Humor', 'Tweet'), 'tw-amigo': ('Tweet: amigo secreto', 'Humor', 'Tweet'),
        'tw-ferias': ('Tweet: férias de janeiro', 'Humor', 'Tweet'), 'tw-meta': ('Tweet: meta nova', 'Humor', 'Tweet'),
        'tw-empresta': ('Tweet: me empresta um dinheiro?', 'Humor', 'Tweet'), 'tw-tiraram': ('Tweet: o banco tirou dinheiro', 'Humor', 'Tweet'),
        'tw-presente': ('Tweet: presente de Natal', 'Humor', 'Tweet')}
# ---- legendas existentes
caps = {}
def grab(b):
    leg = re.search(r'\*\*Legenda\*\*\n(.*?)\n\n\*\*CTA:\*\*', b, re.S); cta = re.search(r'\*\*CTA:\*\*\s*(.*)', b); tg = re.search(r'\*\*Hashtags:\*\*\s*(.*)', b)
    return f"{leg.group(1).strip()}\n\n{cta.group(1).strip()}\n\n{tg.group(1).strip()}"
for w in range(1, 6):
    for b in (B / f'semana-{w}/LEGENDAS.md').read_text().split('\n## ')[1:]:
        m = re.search(r'`(post-[^/`]+)/`', b)
        if m: caps[m.group(1)] = grab(b)
for b in (B / 'serie-sarcasmo/LEGENDAS.md').read_text().split('\n## ')[1:]:
    m = re.search(r'(\d\d-[a-z-]+)\.png', b); body = b.split('\n', 1)[1].strip()
    caps[m.group(1)] = body
gen = (B / 'reserva/LEGENDAS.md').read_text().split('## Tweets')[1].split('\n', 1)[1].strip()
ce = (B.parent / 'central/LEGENDAS.md').read_text().split('## Reels ANIMADO')[1]
CAP = {k: caps[v.split('/')[1]] for k, v in SRC.items()}
CAP.update({'seg-07': caps['post-05-abertura-semana'], 'seg-14': caps['post-10-abertura-semana'], 'seg-21': caps['post-14-abertura-semana'],
            'seg-28': "Última segunda-feira do ano. 💚\nOlha pra trás: cada cliente atendido, cada meta, cada conversa difícil. 2026 foi construído assim, atendimento por atendimento.\n\nManda pro colega que fez parte desse caminho com você.\n\n#EnsinaBanco #Bancarios #Motivacao #Retrospectiva2026 #GerenteDeRelacionamento",
            'tw-invest': caps['09-investimento-sem-risco'], 'tw-amigo': caps['16-amigo-secreto'], 'tw-ferias': caps['23-ferias-de-janeiro'], 'tw-meta': caps['30-meta-nova'],
            'tw-empresta': gen, 'tw-tiraram': gen, 'tw-presente': gen, 'reel': grab(ce)})
# ---- arquivos
out = []; md = ['# Ensina Banco · Calendário de dezembro/2026', '', 'Segunda-feira = motivacional (fixo). Posts às 17h; segundas às 7h.', '',
                '| Data | Post | Formato | Pasta |', '|---|---|---|---|']
for p in plan:
    d = p['d']; wd = WD[datetime.date(2026, 12, d).weekday()]; t, cat, fmt = META[p['id']]
    folder = FEED / f"{d:02d}-{p['id']}"; folder.mkdir()
    if p['id'] in SRC:
        for f in sorted((B / SRC[p['id']]).glob('slide-*.png')): shutil.copy(f, folder / f.name)
    elif p['id'] == 'reel':
        for f in ('reels-central-animado.mp4', 'reels-central-animado-capa.png'): shutil.copy(B.parent / 'central/reels' / f, folder / f)
    else:
        shutil.copy(CAL / f"{p['id']}.png", folder / 'slide-01.png')
    (folder / 'LEGENDA.txt').write_text(CAP[p['id']] + '\n')
    hora = '' if p['id'] in ('vespera', 'natal', 'reveillon') else (' · 7h' if p['id'].startswith('seg-') else ' · 17h')
    n = len(list(folder.glob('slide-*.png')))
    out.append(dict(p, wd=wd, title=t, cat=cat, fmt=fmt, hora=hora, folder=folder.name, n=n, cap=CAP[p['id']]))
    md.append(f"| {d:02d}/12 {wd}{hora} | {t} | {fmt}{' · ' + str(n) + ' slides' if n > 1 else ''} | `feed/{folder.name}/` |")
(B / 'CALENDARIO.md').write_text('\n'.join(md) + '\n')
json.dump(out, open(B / 'calendario/feed.json', 'w'), ensure_ascii=False, indent=1)
bad = [o['id'] for o in out if '—' in o['cap']]
print(len(out), 'posts', 'travessao em:', bad)
