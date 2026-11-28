"""Capas e fundos com foto real (imagens geradas no Canva, salvas em assets/fotos)."""
import base64

from render import ASSETS, kw, page
from semana1 import cover

FOTOS = ASSETS / "fotos"

PHOTO_CSS = """
.frame{margin-top:40px;border-radius:34px;padding:6px;background:linear-gradient(135deg,#2FC6D6,#35E08F)}
.frame img{display:block;width:100%;height:380px;object-fit:cover;border-radius:28px}
h1.ph{font-size:70px}
.credit{position:absolute;left:90px;bottom:112px;font-weight:500;font-size:20px;color:var(--sub)}
"""


def b64(name):
    return base64.b64encode((FOTOS / name).read_bytes()).decode()


def has(name):
    return (FOTOS / name).exists()


def cover_photo(theme, chip, title, sub, img, i, total, pos="center"):
    """Capa: chip + título + subtítulo + foto em moldura degradê (como o modelo tweet)."""
    if not has(img):
        return cover(theme, chip, title, sub, i, total)
    inner = (f'<div class="safe"><div class="chip">{chip}</div><h1 class="ph">{kw(title, theme)}</h1>'
             f'<div class="sub" style="margin-top:22px">{sub}</div>'
             f'<div class="frame"><img style="object-position:{pos}" src="data:image/jpeg;base64,{b64(img)}"></div></div>'
             '<div class="credit">Imagem ilustrativa</div>')
    return page(theme, inner, i, total, swipe=True, extra_css=PHOTO_CSS)


FULL_CSS = """
.bgph{position:absolute;inset:0;background-size:cover;background-position:center}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,20,14,.75) 0%,rgba(4,20,14,.05) 28%,rgba(4,20,14,.15) 45%,rgba(4,20,14,.88) 72%,rgba(4,20,14,.96) 100%)}
.top{z-index:5}
.over{position:absolute;left:90px;right:90px;bottom:170px;color:#fff;display:flex;flex-direction:column}
.over h1{font-size:104px;line-height:1.02}
.over .body{font-size:40px;line-height:1.42;margin-top:30px;color:#E6F5EE}
.over .sign{margin-top:36px;font-weight:600;font-size:30px;color:#A9D3C0}
.handle{color:#E6F5EE}.name{color:#fff}
.credit{position:absolute;left:90px;bottom:112px;font-weight:500;font-size:20px;color:rgba(255,255,255,.6);z-index:6}
"""


def full_photo(img, chip, title, body, sign="", i=1, total=1, swipe=False):
    """Foto em tela cheia com escurecimento embaixo e o texto por cima."""
    inner = (f'<div class="bgph" style="background-image:url(data:image/jpeg;base64,{b64(img)})"></div><div class="shade"></div>'
             f'<div class="over"><div class="chip">{chip}</div><h1>{kw(title, "profundo")}</h1>'
             f'<div class="body">{body}</div>' + (f'<div class="sign">{sign}</div>' if sign else '') + '</div>'
             '<div class="credit">Imagem ilustrativa</div>')
    return page("profundo", inner, i, total, swipe=swipe, extra_css=FULL_CSS)
