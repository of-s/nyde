"""Semana 4 de dezembro/2026 (21, 22, 24 e 25/12; o dia 23 está na série sarcástica)."""
import sys

from render import ROOT, kw, page, shoot, strip
from semana1 import cover, point
from semana3 import comment_cta, tweet
from fotos import cover_photo, full_photo

OUT = ROOT / "semana-4"

ORN_CSS = """
.orn{position:absolute;top:0;right:90px;display:flex;gap:46px;align-items:flex-start}
.orn i{display:flex;flex-direction:column;align-items:center}
.orn i::before{content:"";width:3px;background:var(--line-c)}
.orn i::after{content:"";border-radius:50%;background:linear-gradient(135deg,#2FC6D6,#35E08F);margin-top:-2px}
.orn i:nth-child(1)::before{height:190px}.orn i:nth-child(1)::after{width:64px;height:64px}
.orn i:nth-child(2)::before{height:110px}.orn i:nth-child(2)::after{width:44px;height:44px}
.orn i:nth-child(3)::before{height:250px}.orn i:nth-child(3)::after{width:84px;height:84px}
.xmas{position:absolute;left:90px;right:90px;top:330px;bottom:150px;display:flex;flex-direction:column;justify-content:center}
.xmas h1{font-size:96px;line-height:1.04}
.xmas .body{font-size:42px;line-height:1.45;margin-top:40px}
.sign{margin-top:56px;font-weight:600;font-size:32px;color:var(--sub)}
"""
ORN = '<div class="orn"><i></i><i></i><i></i></div>'


# ------------------------------------------------------------------ post 14 (seg 21)
def post14():
    return [tweet("profundo", ["Última semana cheia do ano.", "Termina do jeito que você quer <b>começar 2027</b>."], "Boa semana, time. 💚")]


# ------------------------------------------------------------------ post 15 (ter 22, virada)
def post15():
    th, T = "offwhite", 5
    s = [full_photo("retro-ir.jpg", "Virada de ano", "Comece **2027** preparado", "O que separa quem começa janeiro correndo de quem começa vendendo.", "", 1, T, swipe=True, pos="center 20%", size=78)]
    s.append(point(th, "01", "Janeiro chega cheio de planos", "O cliente volta das festas com **pedidos**",
                   "Viagem, carro, casa, quitar dívida. Cada pedido pede uma abordagem diferente.", 2, T))
    s.append(point(th, "02", "Quem sai na frente", "Chega sabendo o que **dizer**", None, 3, T,
                   card="Quem conhece a abordagem de cada produto não improvisa no atendimento. <b>Conduz.</b>"))
    s.append(point(th, "✓", "Para chegar preparado", "Conheça a **Central da Ensina Banco**",
                   "Abordagens prontas, scripts e materiais por produto para você começar 2027 sabendo o que dizer.", 4, T))
    s.append(comment_cta(th, "Virada de ano", "Quer começar 2027 **preparado**?", "Comenta a palavra abaixo que a gente te manda os detalhes.",
                         "PREPARADO", "#0F1419", "#35E08F", "#35E08F", "#06170F", 5, T))
    return s


# ------------------------------------------------------------------ post 16 (qui 24, véspera)
def post16():
    return [full_photo("presentes-natal.jpg", "Véspera de Natal", "Feliz **véspera** de Natal",
                       "Hoje a agência fecha mais cedo, mas o cuidado com cada cliente fica. A todos que fazem o mercado financeiro acontecer: obrigado.",
                       "", size=92)]


# ------------------------------------------------------------------ post 17 (sex 25, Natal)
def post17():
    return [full_photo("bolinhas-natal.jpg", "Natal", "Feliz **Natal**!",
                       "Obrigado por estar com a gente em 2026. Que 2027 venha com metas batidas e muitos clientes satisfeitos.",
                       "Com carinho, Ensina Banco 💚")]


POSTS = {
    "post-14-abertura-semana": post14,
    "post-15-comece-2027": post15,
    "post-16-vespera-de-natal": post16,
    "post-17-feliz-natal": post17,
}

if __name__ == "__main__":
    only = sys.argv[1:]
    for slug, fn in POSTS.items():
        if only and slug not in only:
            continue
        pngs = []
        for k, html in enumerate(fn(), 1):
            p = OUT / slug / f"slide-{k:02d}.png"
            shoot(html, p)
            pngs.append(p)
        strip(pngs, OUT / "_conferencia" / f"{slug}.png")
        print(slug, len(pngs))
