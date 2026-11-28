"""Semana 3 de dezembro/2026 (14, 15, 17 e 18/12; o dia 16 está na série sarcástica)."""
import sys

from render import LOGO, ROOT, VERIFIED, kw, num_html, page, shoot, strip
from semana1 import cover, point
from fotos import cover_photo

OUT = ROOT / "semana-3"

TW = {
    "branco": dict(bg="#FFFFFF", text="#0F1419", sub="#5B6B70", hl="#16C46A"),
    "profundo": dict(bg="radial-gradient(120% 90% at 85% 0%,#0F3D30 0%,#0A2E24 45%,#061C16 100%)", text="#FFFFFF", sub="#A9C9BC", hl="grad"),
}


def tweet(style, paras, sig):
    t = TW[style]
    hl = ("background:linear-gradient(90deg,#2FC6D6,#35E08F);-webkit-background-clip:text;background-clip:text;color:transparent"
          if t["hl"] == "grad" else f"color:{t['hl']}")
    css = f"""
    body{{background:{t['bg']};color:{t['text']}}}
    .tw{{position:absolute;left:110px;right:110px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}}
    .head{{display:flex;align-items:center;gap:26px;margin-bottom:56px}}
    .av{{width:150px;height:150px;border-radius:50%;padding:6px;background:linear-gradient(135deg,#2FC6D6,#35E08F);flex:none}}
    .av div{{width:100%;height:100%;border-radius:50%;background:#0B0C0F;display:flex;align-items:center;justify-content:center}}
    .av img{{width:70%;display:block}}
    .nm{{font-weight:700;font-size:46px;line-height:1.1;display:flex;align-items:center;gap:12px}}
    .nm svg{{width:44px;height:44px}}
    .hd{{font-weight:400;font-size:36px;color:{t['sub']};margin-top:4px}}
    .tx p{{font-weight:400;font-size:62px;line-height:1.3}}
    .tx p + p{{margin-top:44px}}
    .tx b{{font-weight:700;{hl}}}
    .sig{{font-weight:400;font-size:40px;color:{t['sub']};margin-top:60px}}
    """
    body = "".join(f"<p>{p}</p>" for p in paras)
    inner = (f'<div class="tw"><div class="head"><div class="av"><div><img src="data:image/png;base64,{LOGO}"></div></div>'
             f'<div><div class="nm">Ensina Banco{VERIFIED}</div><div class="hd">@ensinabanco</div></div></div>'
             f'<div class="tx">{body}</div><div class="sig">{sig}</div></div>')
    return page("offwhite", inner, top=False, extra_css=css)


def comment_cta(theme, chip, title, sub, word, pill_bg, pill_fg, btn_bg, btn_fg, i, T, extra=""):
    return page(theme, f"""<div class="safe"><div class="chip">{chip}</div>
      <h1 style="font-size:76px">{kw(title, theme)}</h1>
      <div class="sub">{sub}</div>
      <div style="margin-top:54px;display:flex;align-items:center;gap:22px;background:{pill_bg};border-radius:999px;padding:22px 22px 22px 44px">
        <div style="flex:1;font-weight:800;font-size:52px;color:{pill_fg};letter-spacing:.02em">{word}</div>
        <div style="width:88px;height:88px;border-radius:50%;background:{btn_bg};color:{btn_fg};font-size:40px;font-weight:800;display:flex;align-items:center;justify-content:center">&rarr;</div></div>
      {extra}</div>""", i, T)


# ------------------------------------------------------------------ post 10 (seg 14)
def post10():
    return [tweet("branco", ["Quem atende bem em dezembro colhe <b>indicação</b> em janeiro."], "Boa semana, time. 💚")]


# ------------------------------------------------------------------ post 11 (ter 15, virada)
def post11():
    th, T = "intenso", 5
    s = [cover(th, "Virada de ano", "Como foi o seu **2026**?", "Responde com sinceridade. Ninguém está olhando.", 1, T)]
    q_css = """
    .qs{margin-top:36px;display:flex;flex-direction:column;gap:22px}
    .q{background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.12);border-radius:28px;padding:30px 36px;
      font-weight:600;font-size:38px;line-height:1.35}
    """
    s.append(page(th, f"""<div class="safe">{num_html('3', th)}<div class="eyebrow">Perguntas para fechar o ano</div>
      <h2>Pensa um pouco <span style="color:#35E08F">antes de arrastar</span></h2>
      <div class="qs"><div class="q">Qual venda te deu mais orgulho?</div>
      <div class="q">Que objeção ainda te trava?</div>
      <div class="q">Que produto você ainda não domina?</div></div></div>""", 2, T, swipe=True, extra_css=q_css))
    s.append(point(th, "→", "A leitura", "Se alguma resposta incomodou, é por aí que **2027** começa.",
                   "Ninguém fecha o ano sabendo tudo. Quem cresce é quem sabe onde precisa melhorar.", 3, T))
    s.append(point(th, "✓", "Para chegar preparado", "Conheça a **Central da Ensina Banco**",
                   "Abordagens prontas, scripts e materiais por produto para você começar 2027 sabendo o que dizer em cada atendimento.", 4, T))
    s.append(comment_cta(th, "Virada de ano", "Quer começar 2027 **preparado**?", "Comenta a palavra abaixo que a gente te manda os detalhes.",
                         "2027", "#FFFFFF", "#04432C", "#35E08F", "#06170F", 5, T))
    return s


# ------------------------------------------------------------------ post 12 (qui 17, crédito)
def post12():
    th, T = "petroleo", 5
    s = [cover(th, "Vendas", "Férias ou dívidas? Como orientar o cliente no **crédito** de janeiro", "Mesma linha de crédito, conversas diferentes.", 1, T)]
    s.append(point(th, "01", "Antes de simular", "Entenda o **motivo**",
                   "Viagem e quitar dívida pedem conversas diferentes. Pergunte para que é o dinheiro antes de abrir o simulador.", 2, T))
    s.append(point(th, "02", "Na simulação", "Compare o **CET**, não só a parcela", None, 3, T,
                   card="Parcela baixa com prazo longo pode sair caro.<br><br>Mostre o <b>custo total</b> e deixe o cliente escolher com clareza."))
    dialog_css = """
    .bubble{border-radius:34px;padding:34px 40px;font-size:36px;line-height:1.42;font-weight:500;max-width:86%}
    .who{font-weight:700;font-size:24px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px}
    .cli{background:rgba(255,255,255,.09);border:2px solid rgba(255,255,255,.12);align-self:flex-start;border-bottom-left-radius:8px}
    .cli .who{color:#B3CDD4}
    .ger{background:linear-gradient(120deg,#2FC6D6,#35E08F);color:#06170F;align-self:flex-end;border-bottom-right-radius:8px;margin-top:30px}
    """
    s.append(page(th, f"""<div class="safe">{num_html('03', th)}<div class="eyebrow">Na prática</div>
      <div style="display:flex;flex-direction:column;margin-top:16px">
      <div class="bubble cli"><div class="who">Cliente</div>“Quero um empréstimo pra viajar em janeiro.”</div>
      <div class="bubble ger"><div class="who">Gerente</div>“Boa! Vamos ver juntos quanto cabe no seu orçamento depois da viagem? Assim você volta tranquilo.”</div>
      </div></div>""", 4, T, swipe=True, extra_css=dialog_css))
    s.append(comment_cta(th, "Material gratuito", "Quer o material completo de **crédito**?", "Comenta a palavra abaixo que a gente te envia.",
                         "CRÉDITO", "#FFFFFF", "#0E3A47", "linear-gradient(135deg,#2FC6D6,#35E08F)", "#06170F", 5, T))
    return s


# ------------------------------------------------------------------ post 13 (sex 18, script)
def post13():
    from fotos import full_photo, has
    th, T = "profundo", 5
    foto = "gerente-telefone.jpg" if has("gerente-telefone.jpg") else "gerente-atendimento.jpg"
    s = [full_photo(foto, "Script", "Script de atendimento para o **fim de ano**", "Para usar nas ligações desta semana.", "", 1, T, swipe=True, size=78)]
    s.append(point(th, "01", "Abertura", "Comece pelo **cliente**", None, 2, T,
                   card="“Antes do ano acabar, quis te ligar pra saber como foi 2026 pra você.”"))
    s.append(point(th, "02", "Diagnóstico", "Pergunte pelos **planos**", None, 3, T,
                   card="“Tem algum plano pra 2027 que eu possa te ajudar a organizar?”"))
    s.append(point(th, "03", "Fechamento", "Proponha um **próximo passo**", None, 4, T,
                   card="“Vamos deixar isso pronto ainda em dezembro, pra você começar janeiro tranquilo?”"))
    s.append(page(th, """<div class="safe"><div class="chip">Script</div>
      <h1 style="font-size:76px">Ligação de fim de ano não é cobrança. É <span class="kw-grad">relacionamento</span>.</h1>
      <div class="sub">E relacionamento vira venda em janeiro.</div>
      <div style="margin-top:56px;align-self:flex-start;background:linear-gradient(90deg,#2FC6D6,#35E08F);color:#06170F;
        font-weight:800;font-size:36px;padding:26px 46px;border-radius:999px">Salva e usa esta semana</div></div>""", 5, T))
    return s


POSTS = {
    "post-10-abertura-semana": post10,
    "post-11-como-foi-2026": post11,
    "post-12-credito-janeiro": post12,
    "post-13-script-fim-de-ano": post13,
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
