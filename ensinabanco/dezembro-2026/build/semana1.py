"""Semana 1 de dezembro/2026 (posts de 1, 2, 3 e 4/12)."""
import sys
from pathlib import Path

from render import ROOT, kw, num_html, page, shoot, strip

OUT = ROOT / "semana-1"


def cover(theme, chip, title, sub, i, total):
    inner = (f'<div class="safe"><div class="chip">{chip}</div><h1>{kw(title, theme)}</h1>'
             f'<div class="sub">{sub}</div></div>')
    return page(theme, inner, i, total, swipe=True)


def point(theme, n, label, title, body, i, total, card=None, swipe=True):
    c = f'<div class="card quote"><div class="body" style="margin:0">{kw(card, theme)}</div></div>' if card else ""
    b = f'<div class="body">{kw(body, theme)}</div>' if body else ""
    inner = (f'<div class="safe">{num_html(n, theme)}<div class="eyebrow">{label}</div>'
             f'<h2>{kw(title, theme)}</h2>{b}{c}</div>')
    return page(theme, inner, i, total, swipe=swipe)


# ------------------------------------------------------------------ post 1
def post1():
    th, T = "profundo", 6
    s = []
    from fotos import cover_photo, has
    s.append(cover_photo(th, "Vendas", "13º na conta: como oferecer **capitalização** sem parecer empurrado",
                   "A abordagem que transforma oferta em conversa.", "cofrinho.jpg", 1, T))
    s.append(point(th, "01", "O erro mais comum", "Começar pelo **produto**",
                   None, 2, T,
                   card="“Tenho uma capitalização ótima pra você.”<br><br>O cliente escuta: <b>“ele quer me vender alguma coisa.”</b>"))
    s.append(point(th, "02", "Comece pelo objetivo", "Pergunte antes de **oferecer**",
                   "“O que você pretende fazer com o 13º?”<br>E ouça. Ele vai falar de reserva, viagem, presente ou de quitar alguma conta.",
                   3, T))
    dialog_css = """
    .bubble{border-radius:34px;padding:34px 40px;font-size:36px;line-height:1.42;font-weight:500;max-width:86%}
    .who{font-weight:700;font-size:24px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px}
    .cli{background:rgba(255,255,255,.09);border:2px solid rgba(255,255,255,.12);align-self:flex-start;border-bottom-left-radius:8px}
    .cli .who{color:#B5D3C7}
    .ger{background:linear-gradient(120deg,#2FC6D6,#35E08F);color:#06170F;align-self:flex-end;border-bottom-right-radius:8px;margin-top:30px}
    """
    s.append(page(th, f"""<div class="safe">{num_html('03', th)}<div class="eyebrow">Conecte ao que ele disse</div>
      <div style="display:flex;flex-direction:column;margin-top:16px">
      <div class="bubble cli"><div class="who">Cliente</div>“Quero guardar uma parte, mas sempre acabo gastando.”</div>
      <div class="bubble ger"><div class="who">Gerente</div>“Então faz sentido separar esse valor num lugar que te ajude a não mexer. Posso te mostrar uma opção que ainda concorre a sorteios?”</div>
      </div></div>""", 4, T, swipe=True, extra_css=dialog_css))
    s.append(point(th, "04", "Seja transparente", "Capitalização **não é investimento**",
                   "É guardar com disciplina e concorrer a prêmios. Explique o prazo de carência e que, no resgate antecipado, o cliente pode receber menos do que pagou.",
                   5, T, card="Transparência evita reclamação e gera <b>confiança</b>."))
    s.append(page(th, f"""<div class="safe"><div class="chip">Vendas</div>
      <h1 style="font-size:78px">Quer as abordagens certas para <span class="kw-grad">cada produto?</span></h1>
      <div class="sub">Conheça a Central da Ensina Banco.</div>
      <div style="margin-top:56px;align-self:flex-start;background:linear-gradient(90deg,#2FC6D6,#35E08F);color:#06170F;
        font-weight:800;font-size:38px;padding:26px 46px;border-radius:999px">Link na bio &rarr;</div></div>""",
                  6, T))
    return s


# ------------------------------------------------------------------ post 2
def post2():
    css = """
    .half{position:absolute;left:0;right:0;padding:0 90px;display:flex;flex-direction:column;justify-content:center}
    .a{top:0;height:675px;padding-top:120px;background:#F6F4EE;color:#0F1419}
    .b{top:675px;height:675px;background:#0F1419;color:#fff;padding-bottom:70px}
    .lab{align-self:flex-start;font-weight:700;font-size:24px;letter-spacing:.12em;text-transform:uppercase;
      padding:12px 26px;border-radius:999px;margin-bottom:28px}
    .a .lab{background:#E7E3D8;color:#5B6B70}
    .b .lab{background:#35E08F;color:#06170F}
    .big{font-weight:800;font-size:68px;line-height:1.12;letter-spacing:-.015em}
    .list{font-weight:500;font-size:38px;line-height:1.45;margin-top:22px}
    .a .list{color:#5B6B70}.b .list{color:#C9D3D6}
    .foot{position:absolute;left:0;right:0;bottom:44px;text-align:center;font-weight:600;font-size:28px;color:#8FA0A5}
    .vs{position:absolute;left:50%;top:675px;transform:translate(-50%,-50%);width:96px;height:96px;border-radius:50%;
      background:linear-gradient(135deg,#2FC6D6,#35E08F);color:#06170F;font-weight:800;font-size:32px;
      display:flex;align-items:center;justify-content:center;border:8px solid #F6F4EE}
    """
    inner = """
    <div class="half a"><div class="lab">Dezembro pra todo mundo</div>
      <div class="big">Clima de festa</div>
      <div class="list">Amigo secreto, panetone e luzinha piscando.</div></div>
    <div class="half b"><div class="lab">Dezembro na agência</div>
      <div class="big">Clima de <span class="kw-grad">fechamento</span></div>
      <div class="list">Meta pra bater, fila do 13º e “só uma dúvida rapidinha” às 15h55.</div></div>
    <div class="vs">vs</div>
    <div class="foot">Marca o colega que vive isso.</div>
    """
    return [page("offwhite", inner, 1, 1, extra_css=css)]


# ------------------------------------------------------------------ post 3
def post3():
    th, T = "neon", 5
    s = []
    from fotos import b64
    css = """.strip{position:absolute;left:0;right:0;top:0;height:690px;background-size:cover;background-position:center}
    .sfade{position:absolute;left:0;right:0;top:0;height:300px;background:linear-gradient(180deg,rgba(6,23,15,.85),rgba(6,23,15,0))}.top{z-index:5}.name{color:#fff}.handle{color:#E6F5EE}
    .cv{position:absolute;left:90px;right:90px;top:740px;bottom:170px;display:flex;flex-direction:column}
    .cv h1{font-size:72px}.credit{position:absolute;right:30px;top:650px;font-weight:500;font-size:19px;color:#fff;text-shadow:0 1px 4px rgba(0,0,0,.6)}"""
    s.append(page(th, f'<div class="strip" style="background-image:url(data:image/jpeg;base64,{b64("abr-transito.jpg")})"></div><div class="sfade"></div>'
                  f'<div class="credit">Foto: Rafa Neddermeyer/Agência Brasil</div><div class="cv"><div class="chip">Vendas</div><h1>{kw("Cliente com plano para 2027 é cliente pronto para o **consórcio**", th)}</h1>'
                  '<div class="sub" style="margin-top:20px">Use o clima de planejamento a seu favor.</div></div>', 1, T, swipe=True, extra_css=css))
    s.append(point(th, "01", "Dezembro é mês de planos", "O cliente já está pensando em **2027**",
                   "Carro novo, reforma, imóvel, viagem. Você só precisa perguntar.", 2, T))
    s.append(point(th, "02", "A pergunta que abre a conversa", "Comece pelo **sonho**, não pela cota",
                   None, 3, T,
                   card="“Qual é o seu grande objetivo para 2027?”<br><br>E depois: <b>“Você já pensou em como vai chegar lá?”</b>"))
    list_css = """
    .items{margin-top:36px;display:flex;flex-direction:column;gap:22px}
    .it{display:flex;gap:28px;align-items:flex-start;background:rgba(10,31,23,.08);border-radius:28px;padding:30px 34px}
    .it .n{flex:none;width:64px;height:64px;border-radius:50%;background:#0A1F17;color:#35E08F;font-weight:800;
      font-size:32px;display:flex;align-items:center;justify-content:center}
    .it p{font-weight:500;font-size:34px;line-height:1.38}
    .it b{font-weight:700}
    """
    s.append(page(th, f"""<div class="safe"><div class="eyebrow">Como apresentar</div>
      <h2>Clareza vende mais que <span class="kw-marker">promessa</span></h2>
      <div class="items">
        <div class="it"><div class="n">1</div><p><b>Não tem juros</b>, mas tem taxa de administração. Deixe isso claro.</p></div>
        <div class="it"><div class="n">2</div><p>A contemplação é por <b>sorteio ou lance</b>, sem data garantida.</p></div>
        <div class="it"><div class="n">3</div><p>É ideal pra quem <b>planeja</b>, não pra quem precisa do bem amanhã.</p></div>
      </div></div>""", 4, T, swipe=True, extra_css=list_css))
    cta_css = """
    .comment{margin-top:54px;display:flex;align-items:center;gap:22px;background:#FFFFFF;border-radius:999px;
      padding:22px 22px 22px 44px;box-shadow:0 18px 40px rgba(10,31,23,.18)}
    .comment .txt{flex:1;font-weight:800;font-size:52px;color:#0A1F17;letter-spacing:.02em}
    .comment .send{width:88px;height:88px;border-radius:50%;background:#0A1F17;color:#35E08F;font-size:40px;
      display:flex;align-items:center;justify-content:center;font-weight:800}
    """
    s.append(page(th, """<div class="safe"><div class="chip">Material gratuito</div>
      <h1 style="font-size:78px">Quer a apostila completa de <span class="kw-marker">consórcio?</span></h1>
      <div class="sub">Comenta a palavra abaixo que a gente te envia.</div>
      <div class="comment"><div class="txt">CONSÓRCIO</div><div class="send">&rarr;</div></div></div>""",
                  5, T, extra_css=cta_css))
    return s


# ------------------------------------------------------------------ post 4
def post4():
    th, T = "menta", 6
    s = []
    s.append(cover(th, "Dica", "Como ajudar o cliente a **organizar as dívidas** antes de virar o ano",
                   "4 passos para uma conversa que o cliente não esquece.", 1, T))
    s.append(point(th, "01", "Passo 1", "Liste **tudo**",
                   "Cada dívida com valor, parcela, taxa e se está em atraso. Sem essa foto, não dá pra decidir nada.", 2, T))
    s.append(point(th, "02", "Passo 2", "Priorize as **mais caras**",
                   "Rotativo do cartão e cheque especial costumam ter os juros mais altos. Comece por eles.", 3, T))
    s.append(point(th, "03", "Passo 3", "Troque dívida cara por **mais barata**",
                   "Avalie portabilidade, consignado ou renegociação. Mostre a diferença na parcela e no custo total (CET).", 4, T))
    s.append(point(th, "04", "Passo 4", "Use o 13º com **estratégia**",
                   "Quitar ou amortizar primeiro o que mais pesa no bolso.", 5, T))
    s.append(page(th, """<div class="safe"><div class="chip">Dica</div>
      <h1 style="font-size:74px">Ajudar o cliente a sair do aperto também é <span style="color:#0E9F57">vender bem</span>.</h1>
      <div class="sub">Ele volta, confia e indica.</div>
      <div style="margin-top:56px;align-self:flex-start;background:#0F2A20;color:#35E08F;
        font-weight:800;font-size:36px;padding:26px 46px;border-radius:999px">Salva e manda pro colega</div></div>""",
                  6, T))
    return s


POSTS = {
    "post-01-capitalizacao": post1,
    "post-02-humor-dezembro": post2,
    "post-03-consorcio": post3,
    "post-04-dividas": post4,
}

if __name__ == "__main__":
    only = sys.argv[1:]
    allpngs = []
    for slug, fn in POSTS.items():
        if only and slug not in only:
            continue
        pngs = []
        for k, html in enumerate(fn(), 1):
            p = OUT / slug / f"slide-{k:02d}.png"
            shoot(html, p)
            pngs.append(p)
        strip(pngs, OUT / "_conferencia" / f"{slug}.png")
        allpngs += pngs
        print(slug, len(pngs))
