"""Banco de reserva: mais versões do 'Dezembro pra todo mundo vs no banco' e mais tweets de humor."""
from render import LOGO, ROOT, VERIFIED, page, shoot, strip
from sarcasmo import CSS as TW_CSS, STYLES

OUT = ROOT / "reserva"

# topo claro x base escura
PAIRS = {
    "offwhite-grafite": dict(a_bg="#F6F4EE", a_tx="#0F1419", a_sub="#5B6B70", a_lab="#E7E3D8", b_bg="#0F1419", b_sub="#C9D3D6"),
    "menta-profundo": dict(a_bg="#DDF7EA", a_tx="#0F2A20", a_sub="#47695C", a_lab="#C3EBD6", b_bg="#0A2E24", b_sub="#B5D3C7"),
    "branco-petroleo": dict(a_bg="#FFFFFF", a_tx="#0F1419", a_sub="#5B6B70", a_lab="#EEF1F2", b_bg="#0E3A47", b_sub="#B3CDD4"),
    "offwhite-intenso": dict(a_bg="#F6F4EE", a_tx="#0F1419", a_sub="#5B6B70", a_lab="#E7E3D8", b_bg="#04432C", b_sub="#BFE3D2"),
    "branco-profundo": dict(a_bg="#FFFFFF", a_tx="#0F1419", a_sub="#5B6B70", a_lab="#EEF1F2", b_bg="#061C16", b_sub="#B5D3C7"),
}

SPLITS = [
    ("vs-amigo-secreto", "menta-profundo",
     "Amigo secreto", "Revelação: quem tirou quem.",
     "Meta **secreta**", "Revelação: quanto falta no dia 30."),
    ("vs-ceia", "branco-petroleo",
     "Ceia em família", "Peru, farofa e todo mundo reunido.",
     "Ceia na **agência**", "Café requentado e planilha aberta às 19h."),
    ("vs-contagem-regressiva", "offwhite-intenso",
     "Faltam 10 dias", "Pro Natal! Já comprou os presentes?",
     "Faltam **10 dias**", "Pra fechar a meta. Já ligou pra carteira toda?"),
    ("vs-lista-de-desejos", "branco-profundo",
     "Lista de desejos", "Viagem, roupa nova e celular novo.",
     "Lista de **desejos**", "Sistema estável, fila curta e cliente que lê o contrato."),
    ("vs-retrospectiva", "offwhite-grafite",
     "Retrospectiva", "Fotos de viagem e momentos especiais.",
     "**Retrospectiva**", "Prints de meta, protocolos e “o sistema caiu”."),
]

TWEETS = [
    ("tw-empresta-dinheiro", "branco",
     ["Pessoa: “Você que trabalha em banco ou cooperativa, me empresta um dinheiro?”",
      "Eu: trabalho lá, não sou o cofre."]),
    ("tw-horoscopo", "petroleo",
     ["Meu horóscopo de dezembro:",
      "muita fila, pouca paciência e uma meta em ascendente."]),
    ("tw-tiraram-dinheiro", "intenso",
     ["Cliente: “O banco tirou dinheiro da minha conta!”",
      "O extrato: streaming, delivery e aplicativo de transporte."]),
    ("tw-presente", "branco",
     ["Já sei o presente de Natal que eu quero:",
      "um cliente que lê o contrato antes de assinar."]),
    ("tw-13-de-paciencia", "profundo",
     ["Fim de ano no atendimento:",
      "o cliente quer o 13º na conta e a gente quer o 13º de paciência."]),
]


def kw(t):
    import re
    return re.sub(r"\*\*(.+?)\*\*", r'<span class="kw-grad">\1</span>', t)


def split(pair, ta, sa, tb, sb):
    c = PAIRS[pair]
    css = f"""
    .half{{position:absolute;left:0;right:0;padding:0 90px;display:flex;flex-direction:column;justify-content:center}}
    .a{{top:0;height:675px;padding-top:150px;background:{c['a_bg']};color:{c['a_tx']}}}
    .b{{top:675px;height:675px;background:{c['b_bg']};color:#fff;padding-bottom:70px}}
    .lab{{align-self:flex-start;font-weight:700;font-size:24px;letter-spacing:.12em;text-transform:uppercase;padding:12px 26px;border-radius:999px;margin-bottom:28px}}
    .a .lab{{background:{c['a_lab']};color:{c['a_sub']}}}
    .b .lab{{background:#35E08F;color:#06170F}}
    .big{{font-weight:800;font-size:68px;line-height:1.12;letter-spacing:-.015em}}
    .list{{font-weight:500;font-size:38px;line-height:1.45;margin-top:22px}}
    .a .list{{color:{c['a_sub']}}}.b .list{{color:{c['b_sub']}}}
    .foot{{position:absolute;left:0;right:0;bottom:44px;text-align:center;font-weight:600;font-size:28px;color:{c['b_sub']};opacity:.8}}
    .vs{{position:absolute;left:50%;top:675px;transform:translate(-50%,-50%);width:96px;height:96px;border-radius:50%;
      background:linear-gradient(135deg,#2FC6D6,#35E08F);color:#06170F;font-weight:800;font-size:32px;
      display:flex;align-items:center;justify-content:center;border:8px solid {c['a_bg']}}}
    body{{--sub:{c['a_sub']};--text:{c['a_tx']}}}
    """
    inner = f"""
    <div class="half a"><div class="lab">Dezembro pra todo mundo</div><div class="big">{kw(ta)}</div><div class="list">{sa}</div></div>
    <div class="half b"><div class="lab">Dezembro na agência</div><div class="big">{kw(tb)}</div><div class="list">{sb}</div></div>
    <div class="vs">vs</div><div class="foot">Marca o colega que vive isso.</div>"""
    return page("offwhite", inner, 1, 1, extra_css=css)


def tweet(style, lines):
    st = STYLES[style]
    body = "".join(f"<p>{l}</p>" for l in lines)
    inner = (f'<div class="tw"><div class="head"><div class="av"><div><img src="data:image/png;base64,{LOGO}"></div></div>'
             f'<div><div class="nm">Ensina Banco{VERIFIED}</div><div class="hd">@ensinabanco</div></div></div>'
             f'<div class="tx">{body}</div><div class="sig">Bancos e cooperativas · dezembro de 2026</div></div>')
    return page("offwhite", inner, top=False, extra_css=TW_CSS % st)


if __name__ == "__main__":
    a, b = [], []
    for slug, pair, *txt in SPLITS:
        p = OUT / "versus" / f"{slug}.png"
        shoot(split(pair, *txt), p)
        a.append(p)
        print(slug)
    for slug, style, lines in TWEETS:
        p = OUT / "tweets" / f"{slug}.png"
        shoot(tweet(style, lines), p)
        b.append(p)
        print(slug)
    strip(a, OUT / "_conferencia-versus.png")
    strip(b, OUT / "_conferencia-tweets.png")
