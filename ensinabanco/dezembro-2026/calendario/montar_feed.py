"""Monta dezembro-2026/feed/ a partir do plano: uma pasta por data, legendas e CALENDARIO.md."""
import json, re, shutil, datetime
from pathlib import Path
B = Path(__file__).resolve().parents[1]; CAL = Path('/tmp/claude-0/-home-user/4a54c211-538d-5ca8-a777-cb74593bf2f6/scratchpad/cal')
FEED = B / 'feed'; shutil.rmtree(FEED, ignore_errors=True); FEED.mkdir()
plan = json.load(open(B / 'calendario/plano2.json'))
PROGH = {'seg-14': '07:30', 'tw-tiraram': '12:30', 'nubank': '07:30', 'vs-retro': '12:30', 'vs': '12:30', 'seg-07': '07:30', 'dividas': '17:00', 'vs-contagem': '18:00', 'seg-28': '07:30'}
EXTRA = {'nubank': CAL / 'nubank-thumb.png', 'vs-retro': B / 'reserva/versus/vs-retrospectiva.png', 'vs-contagem': B / 'reserva/versus/vs-contagem-regressiva.png', 'mot-14': CAL / 'mot-14.png', 'fr-entende': B / 'reserva/frases/fr-02-entende.png', 'fr-atendeu': B / 'reserva/frases/fr-01-como-atendeu.png'}
WD = ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sáb', 'Dom']
SRC = {'consorcio': 'semana-1/post-03-consorcio', 'vs': 'semana-1/post-02-humor-dezembro', 'cap': 'semana-1/post-01-capitalizacao',
       'seguros': 'semana-2/post-08-seguros', 'dividas': 'semana-1/post-04-dividas', 'credito': 'semana-3/post-12-credito-janeiro',
       'invest13': 'semana-2/post-06-13-salario-investir', 'script': 'semana-3/post-13-script-fim-de-ano', 'comofoi': 'semana-3/post-11-como-foi-2026',
       'comece': 'semana-4/post-15-comece-2027', 'negociacao': 'semana-2/post-09-negociacao', 'vespera': 'semana-4/post-16-vespera-de-natal',
       'natal': 'semana-4/post-17-feliz-natal', 'retro': 'semana-5/post-20-retrospectiva-2026', 'prepare': 'semana-5/post-18-prepare-2027',
       'reveillon': 'semana-5/post-19-reveillon', 'seg-nomes': 'reserva/nomes'}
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
        'tw-ferias': ('Tweet: férias de janeiro', 'Humor', 'Tweet'), 'tw-meta': ('Motivacional da virada', 'Motivacional', 'Tweet'),
        'tw-empresta': ('Tweet: a senha de sempre', 'Humor', 'Tweet'), 'tw-tiraram': ('Tweet: o banco tirou dinheiro', 'Humor', 'Tweet'),
        'tw-presente': ('Tweet: pedido de Natal (consórcio)', 'Humor', 'Tweet'), 'nubank': ('Nubank passou o Bradesco (post próprio)', 'Manchete', 'Carrossel'),
        'vs-retro': ('Vs: retrospectiva', 'Humor', 'Estático'), 'vs-contagem': ('Vs: faltam 10 dias', 'Humor', 'Estático'), 'mot-14': ('Motivacional da semana', 'Motivacional', 'Tweet'),
        'seg-nomes': ('Carrossel: Procure o seu nome', 'Motivacional', 'Carrossel'), 'fr-entende': ('Frase: o cliente compra o que entende', 'Motivacional', 'Frase'), 'fr-atendeu': ('Frase: como você atendeu', 'Motivacional', 'Frase')}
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
CAP = {k: caps[v.split('/')[1]] for k, v in SRC.items() if v.split('/')[1] in caps}
rvs = (B / 'reserva/LEGENDAS.md').read_text().split('\n## ')[1].split('\n', 1)[1].strip()
CAP.update({'vs-retro': rvs, 'vs-contagem': rvs, 'nubank': 'Legenda já programada por você no Instagram.',
            'mot-14': "Segunda-feira de lembrete. 💚\nO resultado que aparece é só a parte final de um caminho cheio de dias difíceis que ninguém viu. Continua.\n\nManda pro colega que está nessa fase."})
CAP.update({'seg-07': caps['post-05-abertura-semana'], 'seg-14': caps['post-10-abertura-semana'], 'seg-21': caps['post-14-abertura-semana'],
            'seg-28': "Última segunda-feira do ano. 💚\nOlha pra trás: cada cliente atendido, cada meta, cada conversa difícil. 2026 foi construído assim, atendimento por atendimento.\n\nManda pro colega que fez parte desse caminho com você.\n\n#EnsinaBanco #Bancarios #Motivacao #Retrospectiva2026 #GerenteDeRelacionamento",
            'tw-invest': caps['09-investimento-sem-risco'], 'tw-amigo': caps['16-amigo-secreto'], 'tw-ferias': caps['23-ferias-de-janeiro'], 'tw-meta': "Penúltimo dia do ano. 💚\nSe 2027 tem um plano, hoje é um bom dia pra dar o primeiro passo: um curso, um hábito, uma conversa que você vem adiando.\n\nSalva e manda pra quem vai começar junto com você.",
            'tw-empresta': gen, 'tw-tiraram': gen, 'tw-presente': gen, 'reel': grab(ce)})
# ---- posicionamento: bancos E cooperativas; sempre 5 hashtags
BASE = ['#EnsinaBanco', '#Bancarios', '#Cooperativismo']
TAGS = {'vs-retro': ['#Humor', '#Retrospectiva2026'], 'vs-contagem': ['#Humor', '#FechamentoDeMeta'], 'mot-14': ['#Motivacao', '#Carreira'],
        'consorcio': ['#Consorcio', '#VendaConsultiva'], 'tw-invest': ['#Investimentos', '#Humor'], 'vs': ['#FechamentoDeMeta', '#Humor'],
        'cap': ['#Capitalizacao', '#DecimoTerceiro'], 'seguros': ['#Seguros', '#VendaConsultiva'], 'seg-07': ['#Motivacao', '#FechamentoDeMeta'],
        'dividas': ['#Renegociacao', '#EducacaoFinanceira'], 'tw-empresta': ['#Humor', '#Dezembro'], 'credito': ['#Credito', '#VendaConsultiva'],
        'tw-tiraram': ['#Humor', '#Atendimento'], 'invest13': ['#Investimentos', '#DecimoTerceiro'], 'seg-14': ['#Motivacao', '#Atendimento'],
        'script': ['#Relacionamento', '#Vendas'], 'tw-presente': ['#Humor', '#Natal'], 'comofoi': ['#Planejamento2027', '#Carreira'],
        'tw-amigo': ['#AmigoSecreto', '#Humor'], 'comece': ['#Planejamento2027', '#VendaConsultiva'], 'seg-21': ['#Motivacao', '#FechamentoDeMeta'],
        'negociacao': ['#Negociacao', '#Vendas'], 'tw-ferias': ['#FeriasDeJaneiro', '#Humor'], 'reel': ['#CentralDoGerente', '#Atendimento'],
        'vespera': ['#Natal', '#VesperaDeNatal'], 'natal': ['#FelizNatal', '#Natal2026'], 'retro': ['#Retrospectiva2026', '#MercadoFinanceiro'],
        'seg-28': ['#Motivacao', '#Retrospectiva2026'], 'prepare': ['#Planejamento2027', '#Carreira'], 'tw-meta': ['#Motivacao', '#AnoNovo'],
        'reveillon': ['#FelizAnoNovo', '#Meta2027'], 'seg-nomes': ['#Dezembro', '#Motivacao'], 'fr-entende': ['#VendaConsultiva', '#Comunicacao'], 'fr-atendeu': ['#Atendimento', '#Carreira']}
HUMOR_GEN = "Quem trabalha em banco ou cooperativa já viveu isso. 😂\nComenta \"eu\" se já passou por essa e marca o colega."
FIX = [('e é ideal pra quem planeja.', 'e é ideal pra quem planeja.\n\nFoto da capa: Rafa Neddermeyer/Agência Brasil.'), ('"dezembro no banco"', '"dezembro na agência"'), ('2026 no universo bancário', '2026 em bancos e cooperativas'),
       ('Quando o bancário entra no amigo secreto', 'Quando quem trabalha em banco ou cooperativa entra no amigo secreto'),
       ('Sua rotina de gerente mais leve. 💚', 'Sua rotina de gerente, no banco ou na cooperativa, mais leve. 💚'),
       ('E a Central da Ensina Banco foi feita para isso:', 'E a Central da Ensina Banco foi feita para isso, pra quem atende em banco ou cooperativa:'),
       ('Todo dezembro ele aparece.', 'Todo dezembro ele aparece, no banco e na cooperativa.')]
for k in list(CAP):
    if k == 'nubank': continue
    t = CAP[k]
    if k in ('tw-empresta', 'tw-tiraram', 'tw-presente'): t = HUMOR_GEN
    for a, b in FIX: t = t.replace(a, b)
    lines = [l for l in t.rstrip().split('\n') if not l.strip().startswith('#')]
    while lines and not lines[-1].strip(): lines.pop()
    CAP[k] = '\n'.join(lines) + '\n\n' + ' '.join(BASE + TAGS[k])
    assert len((BASE + TAGS[k])) == 5
# ---- legendas próprias (uma por post, sem repetir)
RL = json.load(open(B / 'reserva/legendas.json'))
CAP.update({'fr-entende': RL['fr-02-entende'], 'fr-atendeu': RL['fr-01-como-atendeu'],
            'seg-nomes': (B / 'reserva/nomes/LEGENDA.txt').read_text().strip(), 'tw-empresta': RL['hum-02-senha-de-sempre'], 'tw-tiraram': RL['tw-tiraram-dinheiro'], 'vs-retro': RL['vs-retrospectiva'], 'vs-contagem': RL['vs-contagem-regressiva'],
            'tw-presente': "Querido Papai Noel: menos fila e mais consórcio fechado. 🎅\nE você, o que pediria pro Papai Noel esse ano? Conta aqui.\n\n#EnsinaBanco #Bancarios #Cooperativismo #Humor #Natal"})
# ---- CTA: versão padrão sem CTA; a legenda perde a linha 'Comenta ...'
CTADIR = B / 'cta'; CTAS = {d.name for d in CTADIR.iterdir()} if CTADIR.exists() else set()
for k in CTAS:
    if k in CAP: CAP[k] = '\n'.join(l for l in CAP[k].split('\n') if not l.strip().startswith('Comenta')).replace('\n\n\n', '\n\n')
# ---- arquivos
out = []; md = ['# Ensina Banco · Calendário de dezembro/2026', '', 'Segunda-feira = motivacional (fixo). Posts às 17h; segundas às 7h.', '',
                '| Data | Post | Formato | Pasta |', '|---|---|---|---|']
for p in plan:
    d = p['d']; wd = WD[datetime.date(2026, 12, d).weekday()]; t, cat, fmt = META[p['id']]
    folder = FEED / f"{d:02d}-{p['id']}"; folder.mkdir()
    if p['id'] in SRC:
        for f in sorted((B / SRC[p['id']]).glob('slide-*.png')): shutil.copy(f, folder / f.name)
    elif p['id'] in EXTRA:
        shutil.copy(EXTRA[p['id']], folder / 'slide-01.png')
    elif p['id'] == 'reel':
        for f in ('reels-central-animado.mp4', 'reels-central-animado-capa.png'): shutil.copy(B.parent / 'central/reels' / f, folder / f)
    else:
        shutil.copy(CAL / f"{p['id']}.png", folder / 'slide-01.png')
    cta = None
    if p['id'] in CTAS:
        last = sorted(folder.glob('slide-*.png'))[-1]
        shutil.copy(CTADIR / p['id'] / 'sem-cta.png', last)
        shutil.copy(CTADIR / p['id'] / 'cta-base.png', folder / 'cta-base.png')
        cta = json.load(open(CTADIR / p['id'] / 'cta.json')); cta['slide'] = last.name
    (folder / 'LEGENDA.txt').write_text(CAP[p['id']] + '\n')
    hora = (' · programado ' + PROGH[p['id']]) if p['id'] in PROGH else '' if p['id'] in ('vespera', 'natal', 'reveillon') else (' · 7h' if p['id'].startswith('seg-') else ' · 17h')
    n = len(list(folder.glob('slide-*.png')))
    out.append(dict(p, wd=wd, title=t, cat=cat, fmt=fmt, hora=hora, folder=folder.name, n=n, cap=CAP[p['id']], cta=cta))
    md.append(f"| {d:02d}/12 {wd}{hora} | {t} | {fmt}{' · ' + str(n) + ' slides' if n > 1 else ''} | `feed/{folder.name}/` |")
(B / 'CALENDARIO.md').write_text('\n'.join(md) + '\n')
json.dump(out, open(B / 'calendario/feed.json', 'w'), ensure_ascii=False, indent=1)
bad = [o['id'] for o in out if '—' in o['cap']]
print(len(out), 'posts', 'travessao em:', bad)
