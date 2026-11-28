"""Separa o traçado (potrace) em monograma, PENTEADEIRAS e COUTINHO + filetes; grava logo.json."""
import re, json, os
H = os.path.dirname(os.path.abspath(__file__))
s = open(f"{H}/../origem/logo-tracado.svg").read()
d = s.split(' d="')[1].split('"')[0]
subs = re.findall(r'M[^M]*', d)
def nums(p): return list(map(float, re.findall(r'-?[\d.]+', p)))
def bb(p): n = nums(p); return min(n[0::2]), min(n[1::2]), max(n[0::2]), max(n[1::2])
G = {"m": [], "t1": [], "t2": []}
for p in subs:
    y = bb(p)[1]
    G["m" if y < 1950 else "t1" if y < 2250 else "t2"].append(p)
allb = [bb(p) for p in subs]
X0 = min(b[0] for b in allb); Y0 = min(b[1] for b in allb); X1 = max(b[2] for b in allb); Y1 = max(b[3] for b in allb)
def shift(p, dx, dy):
    out = []; n = 0
    def rep(m):
        nonlocal n
        v = float(m.group()); v = v - (dx if n % 2 == 0 else dy); n += 1
        return f"{v:.1f}"
    return re.sub(r'-?[\d.]+', rep, p)
J = {k: "".join(shift(p, X0, Y0) for p in v) for k, v in G.items()}
J["W"] = round(X1 - X0, 1); J["H"] = round(Y1 - Y0, 1)
mb = [bb(p) for p in G["m"]]
J["MB"] = [round(min(b[0] for b in mb) - X0, 1), round(min(b[1] for b in mb) - Y0, 1), round(max(b[2] for b in mb) - X0, 1), round(max(b[3] for b in mb) - Y0, 1)]
json.dump(J, open(f"{H}/logo.json", "w"))
print(J["W"], J["H"], J["MB"], {k: len(v) for k, v in G.items()})
