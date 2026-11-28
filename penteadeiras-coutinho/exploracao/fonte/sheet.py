import sys; from mono import M; from geo import to_d
BG="#F3E8D3";INK="#2B2118"
for k,g in M.items():
    open(f"m{k}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" fill="{BG}"/><path d="{to_d(g)}" fill="{INK}" fill-rule="evenodd"/></svg>')
open("sheet.html","w").write("<html><body style='margin:0;display:flex;background:#ccc'>"+"".join(f"<img src='m{k}.svg' width=390 style='margin:5px'>" for k in M)+"</body></html>")
