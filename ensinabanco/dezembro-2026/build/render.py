"""Motor de renderização dos posts da Ensina Banco.

Gera um HTML por slide (fontes e logo embutidos em base64), fotografa com o
google-chrome headless em escala 2x e reduz para 1080x1350 com PIL LANCZOS.
"""
import base64
import io
import re
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
W, H = 1080, 1350

# ---------------------------------------------------------------- assets

def _b64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


def _logo_b64():
    # Usa o arquivo original; só remove a margem transparente em volta.
    im = Image.open(ASSETS / "logo.png").convert("RGBA")
    im = im.crop(im.split()[3].getbbox())
    buf = io.BytesIO()
    im.save(buf, "PNG")
    return base64.b64encode(buf.getvalue()).decode()


FONTS = "".join(
    "@font-face{font-family:'Poppins';font-weight:%d;src:url(data:font/ttf;base64,%s) format('truetype');}"
    % (w, _b64(ASSETS / "fonts" / f"Poppins-{n}.ttf"))
    for w, n in [(400, "Regular"), (500, "Medium"), (600, "SemiBold"), (700, "Bold"), (800, "ExtraBold")]
)
LOGO = _logo_b64()
# selo verificado azul
VERIFIED = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#1D9BF0" d="M22.25 12c0-1.43-.88-2.67-2.19-3.34.46-1.39.2-2.9-.81-3.91s-2.52-1.27-3.91-.81'
            'c-.66-1.31-1.91-2.19-3.34-2.19s-2.67.88-3.33 2.19c-1.4-.46-2.91-.2-3.92.81s-1.26 2.52-.8 3.91C2.63 9.33 1.75 10.57 1.75 12'
            's.88 2.67 2.19 3.34c-.46 1.39-.2 2.9.81 3.91s2.52 1.26 3.91.81c.67 1.31 1.91 2.19 3.34 2.19s2.68-.88 3.34-2.19'
            'c1.39.46 2.9.2 3.91-.81s1.27-2.52.81-3.91c1.31-.67 2.19-1.91 2.19-3.34z"/><path fill="#fff" d="M10.54 16.2l-3.6-3.6 1.41-1.41 2.19 2.19 4.89-4.89 1.41 1.41z"/></svg>')

# ---------------------------------------------------------------- atmosferas

GRAD = "linear-gradient(90deg,#2FC6D6,#35E08F)"
THEMES = {
    "profundo": dict(bg="radial-gradient(120% 90% at 85% 0%,#0F3D30 0%,#0A2E24 45%,#061C16 100%)",
                     text="#FFFFFF", sub="#B5D3C7", kw="grad", chip_bg="#35E08F", chip_fg="#06170F",
                     card="rgba(255,255,255,.06)", card_line="rgba(255,255,255,.10)", num="grad",
                     cell_off="rgba(255,255,255,.12)"),
    "intenso": dict(bg="radial-gradient(120% 90% at 15% 0%,#07603F 0%,#04432C 45%,#022A1B 100%)",
                    text="#FFFFFF", sub="#BFE3D2", kw="#35E08F", chip_bg="#35E08F", chip_fg="#06170F",
                    card="rgba(255,255,255,.07)", card_line="rgba(255,255,255,.12)", num="grad",
                    cell_off="rgba(255,255,255,.14)"),
    "petroleo": dict(bg="radial-gradient(120% 90% at 85% 0%,#145062 0%,#0E3A47 45%,#082630 100%)",
                     text="#FFFFFF", sub="#B3CDD4", kw="grad", chip_bg="#35E08F", chip_fg="#06170F",
                     card="rgba(255,255,255,.06)", card_line="rgba(255,255,255,.10)", num="grad",
                     cell_off="rgba(255,255,255,.12)"),
    "neon": dict(bg="linear-gradient(160deg,#3BE69A 0%,#35E08F 50%,#2ED6A8 100%)",
                 text="#0A1F17", sub="#174A35", kw="marker", chip_bg="#0A1F17", chip_fg="#35E08F",
                 card="rgba(10,31,23,.08)", card_line="rgba(10,31,23,.14)", num="#0A1F17",
                 cell_off="rgba(10,31,23,.16)", cell_on="#0A1F17", lh=1.2),
    "offwhite": dict(bg="#F6F4EE", text="#0F1419", sub="#5B6B70", kw="#16C46A", chip_bg="#35E08F",
                     chip_fg="#06170F", card="#FFFFFF", card_line="#E6E2D8", num="grad",
                     cell_off="#E3DFD4"),
    "menta": dict(bg="linear-gradient(170deg,#E6FAF0 0%,#DDF7EA 55%,#CFF2E0 100%)",
                  text="#0F2A20", sub="#47695C", kw="#0E9F57", chip_bg="#0F2A20", chip_fg="#35E08F",
                  card="#FFFFFF", card_line="#C3EBD6", num="grad", cell_off="#BFE6D2"),
}

BASE_CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:'Poppins',sans-serif;background:var(--bg);color:var(--text);position:relative;
  -webkit-font-smoothing:antialiased}
.top{position:absolute;z-index:5;top:72px;left:90px;right:90px;display:flex;align-items:center;justify-content:space-between}
.badge{display:flex;align-items:center;gap:18px}
.logo{width:104px;height:104px;border-radius:50%;padding:5px;background:linear-gradient(135deg,#2FC6D6,#35E08F);flex:none}
.logo div{width:100%;height:100%;border-radius:50%;background:#0B0C0F;display:flex;align-items:center;justify-content:center;
  box-shadow:0 0 0 4px var(--ring-gap,transparent)}
.logo img{width:70%;display:block}
.ident{display:flex;flex-direction:column;gap:2px}
.name{font-weight:700;font-size:32px;line-height:1.1;display:flex;align-items:center;gap:10px}
.name svg{width:32px;height:32px;flex:none}
.handle{font-weight:500;font-size:25px;color:var(--sub)}
.count{font-weight:700;font-size:24px;background:#0F1419;color:#fff;border-radius:999px;padding:8px 20px}
.safe{position:absolute;left:90px;right:90px;top:190px;bottom:200px;display:flex;flex-direction:column;justify-content:center}
.chip{align-self:flex-start;background:var(--chip-bg);color:var(--chip-fg);font-weight:700;font-size:24px;
  letter-spacing:.12em;text-transform:uppercase;padding:12px 26px;border-radius:999px;margin-bottom:38px}
h1{font-weight:800;font-size:86px;line-height:1.08;letter-spacing:-.02em}
h2{font-weight:800;font-size:66px;line-height:1.1;letter-spacing:-.015em}
.sub{font-weight:500;font-size:38px;line-height:1.4;color:var(--sub);margin-top:36px}
.body{font-weight:500;font-size:40px;line-height:1.45;margin-top:34px}
.body b{font-weight:700}
.kw-grad{background:linear-gradient(90deg,#2FC6D6,#35E08F);-webkit-background-clip:text;background-clip:text;color:transparent}
.kw-marker{background:#FFFFFF;color:#0A1F17;padding:0 .14em;border-radius:.12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.num{font-weight:800;font-size:150px;line-height:1;letter-spacing:-.03em;margin-bottom:18px}
.num-grad{background:linear-gradient(90deg,#35D0D8,#35E08F);-webkit-background-clip:text;background-clip:text;color:transparent}
.eyebrow{font-weight:700;font-size:26px;letter-spacing:.14em;text-transform:uppercase;color:var(--sub);margin-bottom:18px}
.card{background:var(--card);border:2px solid var(--card-line);border-radius:32px;padding:44px 48px;margin-top:40px}
.quote{border-left:10px solid #35E08F}
.swipe{position:absolute;right:90px;bottom:118px;font-weight:700;font-size:28px;color:var(--text);
  display:flex;align-items:center;gap:14px}
.swipe span{display:inline-flex;width:56px;height:56px;border-radius:50%;align-items:center;justify-content:center;
  background:var(--chip-bg);color:var(--chip-fg);font-size:30px}
.progress{position:absolute;left:90px;right:90px;bottom:62px;height:8px;display:grid;gap:10px}
.cell{height:8px;border-radius:99px}
"""


def kw(text, theme):
    """Troca **palavra** pela palavra-chave destacada na cor da atmosfera."""
    t = THEMES[theme]
    def rep(m):
        if t["kw"] == "grad":
            return f'<span class="kw-grad">{m.group(1)}</span>'
        if t["kw"] == "marker":
            return f'<span class="kw-marker">{m.group(1)}</span>'
        return f'<span style="color:{t["kw"]}">{m.group(1)}</span>'
    return re.sub(r"\*\*(.+?)\*\*", rep, text)


def progress(i, total, theme):
    t = THEMES[theme]
    cells, filled = total, i
    html = [f'<div class="progress" style="grid-template-columns:repeat({cells},1fr)">']
    for c in range(cells):
        if c < filled:
            if "cell_on" in t:
                color = t["cell_on"]
            else:  # degradê da marca ao longo da barra
                f = c / max(cells - 1, 1)
                a, b = (0x2F, 0xC6, 0xD6), (0x35, 0xE0, 0x8F)
                color = "#%02X%02X%02X" % tuple(round(a[k] + (b[k] - a[k]) * f) for k in range(3))
        else:
            color = t["cell_off"]
        html.append(f'<div class="cell" style="background:{color}"></div>')
    html.append("</div>")
    return "".join(html)


def page(theme, inner, i=None, total=None, swipe=False, top=True, extra_css=""):
    t = THEMES[theme]
    vars_ = (f"--bg:{t['bg']};--text:{t['text']};--sub:{t['sub']};--chip-bg:{t['chip_bg']};"
             f"--chip-fg:{t['chip_fg']};--card:{t['card']};--card-line:{t['card_line']}")
    head = ""
    if top:
        count = ""  # sem contador: o Instagram já mostra 1/N nesse canto
        head = (f'<div class="top"><div class="badge"><div class="logo"><div><img src="data:image/png;base64,{LOGO}"></div></div>'
                f'<div class="ident"><div class="name">Ensina Banco{VERIFIED}</div><div class="handle">@ensinabanco</div></div></div>{count}</div>')
    sw = ('<div class="swipe">Arrasta <span><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2.6" '
          'stroke-linecap="round" stroke-linejoin="round" style="display:block"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></div>') if swipe else ""
    bar = progress(i, total, theme) if total and total > 1 else ""
    if t.get("lh"):
        extra_css += "h1,h2{line-height:%s}" % t["lh"]
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS}:root{{{vars_}}}{BASE_CSS}{extra_css}</style>"
            f"</head><body>{head}{inner}{sw}{bar}</body></html>")


def num_html(n, theme):
    t = THEMES[theme]
    if t["num"] == "grad":
        return f'<div class="num num-grad">{n}</div>'
    return f'<div class="num" style="color:{t["num"]}">{n}</div>'


# ---------------------------------------------------------------- render

def shoot(html, out_png):
    out_png = Path(out_png)
    out_png.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "s.html"
        f.write_text(html, encoding="utf-8")
        raw = Path(d) / "raw.png"
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", f"--window-size={W},{H}", f"--screenshot={raw}",
                        f.as_uri()], check=True, capture_output=True)
        im = Image.open(raw).convert("RGB")
        assert im.size == (W * 2, H * 2), im.size
        im.resize((W, H), Image.LANCZOS).save(out_png, optimize=True)


def strip(pngs, out_png, h=540):
    ims = [Image.open(p) for p in pngs]
    w = round(W * h / H)
    gap = 16
    sheet = Image.new("RGB", (len(ims) * w + (len(ims) + 1) * gap, h + 2 * gap), "#2A2D33")
    for k, im in enumerate(ims):
        sheet.paste(im.resize((w, h), Image.LANCZOS), (gap + k * (w + gap), gap))
    Path(out_png).parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_png)
