"""Semana 5 de dezembro/2026 (29 e 31/12; 28 e 30 estão na série sarcástica)."""
import sys

from render import ROOT, kw, page, shoot, strip
from semana1 import cover, point
from semana3 import comment_cta
from semana4 import ORN, ORN_CSS
from fotos import cover_photo, full_photo

OUT = ROOT / "semana-5"


# ------------------------------------------------------------------ post 18 (ter 29, oferta)
def post18():
    th, T = "petroleo", 5
    s = [cover(th, "Virada de ano", "Prepare seu **2027** agora, não em janeiro", "A diferença entre começar do zero e começar na frente.", 1, T)]
    s.append(point(th, "01", "O que acontece em janeiro", "Todo mundo começa do **zero**", None, 2, T,
                   card="Quem se prepara em dezembro já chega em janeiro <b>sabendo o que dizer</b> para cada cliente."))
    chk_css = """
    .chk{margin-top:36px;display:flex;flex-direction:column;gap:20px}
    .ck{display:flex;gap:26px;align-items:center;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.1);border-radius:28px;padding:28px 34px}
    .ck span{flex:none;width:60px;height:60px;border-radius:50%;background:#0A1F17;color:#35E08F;font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center}
    .ck p{font-weight:600;font-size:36px;line-height:1.3}
    """
    s.append(page(th, """<div class="safe"><div class="eyebrow">O que você precisa ter em mãos</div>
      <h2>Checklist para começar <span class="kw-grad">2027</span></h2>
      <div class="chk">
        <div class="ck"><span>✓</span><p>Abordagem de cada produto</p></div>
        <div class="ck"><span>✓</span><p>Scripts prontos para atendimento e ligação</p></div>
        <div class="ck"><span>✓</span><p>Respostas para as objeções mais comuns</p></div>
      </div></div>""", 3, T, swipe=True, extra_css=chk_css))
    s.append(point(th, "✓", "Tudo isso num lugar só", "**Central da Ensina Banco**",
                   "Abordagens, scripts e materiais por produto para você começar 2027 preparado.", 4, T))
    s.append(comment_cta(th, "Virada de ano", "Quer começar 2027 **na frente**?", "Comenta a palavra abaixo que a gente te manda os detalhes.",
                         "2027", "#FFFFFF", "#0E3A47", "linear-gradient(135deg,#2FC6D6,#35E08F)", "#06170F", 5, T))
    return s


# ------------------------------------------------------------------ post 19 (qui 31, réveillon)
def post19():
    th, T = "intenso", 4
    css = ORN_CSS + ":root{--line-c:rgba(255,255,255,.22)}"
    s = [full_photo("fogos-reveillon.jpg", "Réveillon", "Feliz **2027**!",
                    "Que o ano novo venha com metas batidas, clientes satisfeitos e muita carreira.", "", 1, T, swipe=True)]
    s.append(point(th, "💚", "Obrigado", "Por cada **atendimento** de 2026",
                   "Cada meta batida e cada cliente que saiu mais tranquilo da sua mesa. Isso é o que move o mercado financeiro.", 2, T))
    s.append(point(th, "→", "Em 2027", "A gente continua do seu **lado**",
                   "Mais conteúdo, mais abordagens e mais carreira para quem trabalha em bancos, fintechs e cooperativas.", 3, T))
    s.append(page(th, ORN + f"""<div class="xmas"><div class="chip">Réveillon</div>
      <h1 style="font-size:80px">Qual é a sua meta pessoal para <span style="color:#35E08F">2027</span>?</h1>
      <div class="body" style="color:var(--sub)">Conta aqui nos comentários. A gente vai torcer por você.</div>
      <div class="sign">Feliz ano novo, @ensinabanco 💚</div></div>""", 4, T, extra_css=css))
    return s


POSTS = {
    "post-18-prepare-2027": post18,
    "post-19-reveillon": post19,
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
