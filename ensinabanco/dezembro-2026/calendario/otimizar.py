"""Distribui os posts de dezembro para o mosaico ficar equilibrado.
Vizinhos na grade: posts consecutivos (lado a lado) e a 3 posições (um embaixo do outro), em qualquer dia do mês."""
import json, math, random
random.seed(7)
FIX = {7: 'seg-07', 14: 'seg-14', 21: 'seg-21', 28: 'seg-28', 24: 'vespera', 25: 'natal', 31: 'reveillon'}
CAT = {'seg-07': 'TW', 'seg-14': 'TW', 'seg-21': 'TW', 'seg-28': 'TW', 'vespera': 'OB', 'natal': 'OB', 'reveillon': 'OB',
       'cap': 'DK', 'vs': 'LT', 'consorcio': 'PP', 'dividas': 'LT', 'invest13': 'LT', 'seguros': 'PP', 'negociacao': 'LT',
       'credito': 'DK', 'script': 'PP', 'comofoi': 'DK', 'comece': 'PP', 'prepare': 'DK', 'retro': 'OB', 'reel': 'DK',
       'tw-invest': 'TW', 'tw-amigo': 'TW', 'tw-ferias': 'TW', 'tw-meta': 'TW', 'tw-empresta': 'TW', 'tw-tiraram': 'TW', 'tw-presente': 'TW'}
WIN = {'cap': (1, 5), 'vs': (1, 5), 'consorcio': (1, 12), 'dividas': (1, 12), 'invest13': (1, 12), 'seguros': (3, 19),
       'negociacao': (5, 23), 'credito': (10, 23), 'script': (12, 23), 'comofoi': (12, 23), 'comece': (15, 30),
       'prepare': (22, 30), 'retro': (26, 30), 'reel': (8, 23), 'tw-invest': (1, 23), 'tw-amigo': (5, 23),
       'tw-ferias': (12, 23), 'tw-meta': (26, 30), 'tw-empresta': (1, 30), 'tw-tiraram': (1, 30), 'tw-presente': (8, 23)}
FREE = [d for d in range(1, 32) if d not in (6, 13, 20, 27) and d not in FIX]
ITEMS = list(WIN)
PEN = {('TW', 'TW'): 5, ('PP', 'PP'): 5, ('LT', 'LT'): 3, ('DK', 'DK'): 2, ('OB', 'OB'): 2, ('PP', 'OB'): 1}
def seq_of(perm):
    out, di, dates = [], 0, {}
    for it in perm:
        if it == 'reel':
            dates[it] = dates[out[-1]] if out else FREE[0]
        else:
            dates[it] = FREE[di]; di += 1
        out.append(it)
    allp = [(d, 0, v) for d, v in FIX.items()] + [(dates[i], 1 if i == 'reel' else 0, i) for i in perm]
    allp.sort(); return [v for _, _, v in allp], dates
def cost(perm):
    s, dates = seq_of(perm); c = 0
    for it in perm:
        a, b = WIN[it]
        if not a <= dates[it] <= b: c += 50 + 5 * min(abs(dates[it] - a), abs(dates[it] - b))
    if perm[0] == 'reel': c += 50
    for i in range(len(s)):
        for dist, w in ((1, 3), (3, 3), (2, 1)):
            if i + dist < len(s):
                k = tuple(sorted((CAT[s[i]], CAT[s[i + dist]])))
                c += w * PEN.get(k, 0)
    return c
best = None
for run in range(40):
    p = ITEMS[:]; random.shuffle(p); cur = cost(p); T = 30.0
    for it in range(20000):
        i, j = random.sample(range(len(p)), 2); p[i], p[j] = p[j], p[i]
        nc = cost(p)
        if nc <= cur or random.random() < math.exp((cur - nc) / T): cur = nc
        else: p[i], p[j] = p[j], p[i]
        T = max(.05, T * .9996)
    if best is None or cur < best[0]: best = (cur, p[:])
seq, dates = seq_of(best[1])
full = {**{v: d for d, v in FIX.items()}, **dates}
# cor dos tweets: escuro se tiver vizinho claro, senão branco
LIGHT = {'LT'}; color = {}
for i, it in enumerate(seq):
    if CAT[it] != 'TW': continue
    nb = [seq[i + k] for k in (-3, -1, 1, 3) if 0 <= i + k < len(seq)]
    light = any(CAT[n] in LIGHT or color.get(n) == 'branco' for n in nb)
    color[it] = 'profundo' if light else 'branco'
darks = ['profundo', 'petroleo', 'intenso']; k = 0
for it in seq:
    if color.get(it) == 'profundo': color[it] = darks[k % 3]; k += 1
plan = [dict(id=it, d=full[it], cat=CAT[it], cor=color.get(it)) for it in seq]
json.dump(plan, open('plano.json', 'w'), ensure_ascii=False, indent=1)
print('custo', best[0])
for p in plan: print(f"{p['d']:>2} {p['id']:<12} {p['cat']} {p['cor'] or ''}")
