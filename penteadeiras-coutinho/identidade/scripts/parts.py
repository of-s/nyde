"""Separa PENTEADEIRAS e COUTINHO em letras (contorno + furos) para as animações → parts.json."""
import json, re
from brand import J, LW, LH, MX0, MY0, MX1, MY1
def subs(d): return re.findall(r'M[^M]*', d)
def bb(p):
    n = list(map(float, re.findall(r'-?[\d.]+', p))); return min(n[0::2]), min(n[1::2]), max(n[0::2]), max(n[1::2])
def group(d):
    items = sorted(((bb(p), p) for p in subs(d)), key=lambda x: x[0][0])
    out = []
    for b, p in items:
        if out and b[0] < out[-1]["b"][2] - 2:  # sobrepõe no x → mesma letra (furo)
            o = out[-1]; o["d"] += p; o["b"] = [min(o["b"][0], b[0]), min(o["b"][1], b[1]), max(o["b"][2], b[2]), max(o["b"][3], b[3])]
        else: out.append({"d": p, "b": list(b)})
    return out
t1 = group(J["t1"]); t2 = group(J["t2"])
print(len(t1), [round(x["b"][0]) for x in t1]); print(len(t2), [round(x["b"][2]-x["b"][0]) for x in t2])
json.dump({"LW": LW, "LH": LH, "MB": [MX0, MY0, MX1, MY1], "m": J["m"], "t1": t1, "t2": t2}, open("parts.json", "w"))
