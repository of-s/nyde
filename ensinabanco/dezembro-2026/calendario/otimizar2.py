"""Replaneja dezembro mantendo travados os posts que a usuária já programou no Instagram."""
import json, math, random
random.seed(11)
# já programados (dia, ordem no dia, id, categoria)
PROG = [(1, 0, 'seg-14', 'TW'), (1, 1, 'tw-tiraram', 'TW'), (2, 0, 'nubank', 'PP'), (3, 0, 'vs-retro', 'VS'), (3, 1, 'vs', 'VS'),
        (7, 0, 'seg-07', 'TW'), (8, 0, 'dividas', 'LT'), (15, 0, 'vs-contagem', 'VS'), (28, 0, 'seg-28', 'TW')]
FIXO = [(14, 0, 'mot-14', 'TW'), (21, 0, 'seg-21', 'TW'), (24, 0, 'vespera', 'OB'), (25, 0, 'natal', 'OB'), (31, 0, 'reveillon', 'OB')]
CAT = {'consorcio': 'PP', 'cap': 'DK', 'seguros': 'PP', 'credito': 'DK', 'invest13': 'LT', 'script': 'PP', 'comece': 'PP', 'prepare': 'DK',
       'negociacao': 'LT', 'retro': 'OB', 'reel': 'DK', 'tw-invest': 'TW', 'tw-empresta': 'TW', 'tw-presente': 'TW', 'tw-amigo': 'TW', 'tw-meta': 'TW'}
WIN = {'consorcio': (4, 12), 'cap': (4, 12), 'seguros': (4, 19), 'credito': (9, 23), 'invest13': (4, 12), 'script': (9, 23), 'comece': (16, 30),
       'prepare': (22, 30), 'negociacao': (9, 23), 'retro': (26, 30), 'reel': (9, 23), 'tw-invest': (4, 23), 'tw-empresta': (4, 30),
       'tw-presente': (9, 23), 'tw-amigo': (9, 23), 'tw-meta': (29, 30)}
used = {d for d, *_ in PROG + FIXO}
FREE = [d for d in range(1, 32) if d not in used and d not in (6, 13, 20, 27)]
ITEMS = list(CAT); C = {**CAT, **{i: c for *_, i, c in PROG + FIXO}}
PEN = {('TW', 'TW'): 5, ('PP', 'PP'): 5, ('LT', 'LT'): 3, ('VS', 'VS'): 4, ('LT', 'VS'): 3, ('DK', 'DK'): 2, ('OB', 'OB'): 2, ('OB', 'PP'): 1}
def seq_of(perm):
    out, di, dates = [], 0, {}
    for it in perm:
        if it == 'reel': dates[it] = dates[out[-1]] if out else FREE[0]
        else: dates[it] = FREE[di]; di += 1
        out.append(it)
    allp = [(d, o, i) for d, o, i, _ in PROG + FIXO] + [(dates[i], 1 if i == 'reel' else 0, i) for i in perm]
    allp.sort(); return [i for *_, i in allp], dates
def cost(perm):
    s, dates = seq_of(perm); c = 0
    for it in perm:
        a, b = WIN[it]
        if not a <= dates[it] <= b: c += 50 + 5 * min(abs(dates[it] - a), abs(dates[it] - b))
    if perm[0] == 'reel': c += 50
    for i in range(len(s)):
        for dist, w in ((1, 3), (3, 3), (2, 1)):
            if i + dist < len(s): c += w * PEN.get(tuple(sorted((C[s[i]], C[s[i + dist]]))), 0)
    return c
best = None
for run in range(40):
    p = ITEMS[:]; random.shuffle(p); cur = cost(p); T = 30.0
    for _ in range(20000):
        i, j = random.sample(range(len(p)), 2); p[i], p[j] = p[j], p[i]; nc = cost(p)
        if nc <= cur or random.random() < math.exp((cur - nc) / T): cur = nc
        else: p[i], p[j] = p[j], p[i]
        T = max(.05, T * .9996)
    if best is None or cur < best[0]: best = (cur, p[:])
seq, dates = seq_of(best[1])
full = {**{i: d for d, _, i, _ in PROG + FIXO}, **dates}
prog = {i for *_, i, _ in PROG}
# cores dos tweets: fixas nos programados; os outros alternam branco/escuro sem branco colado em claro
color = {'seg-14': 'branco', 'tw-tiraram': 'intenso', 'seg-07': 'petroleo', 'seg-28': 'intenso'}
LIGHT = {'vs', 'vs-retro', 'vs-contagem', 'dividas', 'invest13', 'negociacao'}
darks = ['profundo', 'petroleo', 'intenso']; k = 0
for idx, it in enumerate(seq):
    if C[it] != 'TW' or it in color: continue
    nb = [seq[idx + j] for j in (-3, -1, 1, 3) if 0 <= idx + j < len(seq)]
    prevtw = [color.get(seq[j]) for j in range(idx - 1, -1, -1) if C[seq[j]] == 'TW'][:1]
    can_white = not any(n in LIGHT or color.get(n) == 'branco' for n in nb)
    if can_white and prevtw != ['branco']: color[it] = 'branco'
    else:
        nbc = {color.get(n) for n in nb}
        cand = [d for d in darks if d not in nbc] or darks
        color[it] = cand[k % len(cand)]; k += 1
plan = [dict(id=it, d=full[it], cat=C[it], cor=color.get(it), prog=it in prog) for it in seq]
json.dump(plan, open('plano2.json', 'w'), ensure_ascii=False, indent=1)
print('custo', best[0])
for p in plan: print(f"{p['d']:>2} {'✓' if p['prog'] else ' '} {p['id']:<12} {p['cat']} {p['cor'] or ''}")
