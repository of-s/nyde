"""Semana 2 de dezembro/2026 (posts de 7, 8, 10 e 11/12; o dia 9 está na série sarcástica)."""
import base64
import io
import sys
from pathlib import Path

import qrcode
from render import ASSETS, LOGO, ROOT, VERIFIED, kw, num_html, page, shoot, strip
from semana1 import cover, point

OUT = ROOT / "semana-2"
FOTOS = ASSETS / "fotos"


def foto(name):
    return base64.b64encode((FOTOS / name).read_bytes()).decode()


def qr_b64(url):
    q = qrcode.QRCode(border=1, box_size=10)
    q.add_data(url)
    img = q.make_image(fill_color="#0F1419", back_color="white")
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return base64.b64encode(buf.getvalue()).decode()


PHOTO_CSS = """
.frame{margin-top:44px;border-radius:34px;padding:6px;background:linear-gradient(135deg,#2FC6D6,#35E08F)}
.frame img{display:block;width:100%;height:400px;object-fit:cover;border-radius:28px}
h1.ph{font-size:72px}
.credit{position:absolute;left:90px;bottom:112px;font-weight:500;font-size:20px;color:var(--sub)}
"""


def cover_photo(theme, chip, title, sub, img, i, total):
    if not (FOTOS / img).exists():  # sem foto em alta: capa só tipográfica
        return cover(theme, chip, title, sub, i, total)
    inner = (f'<div class="safe"><div class="chip">{chip}</div><h1 class="ph">{kw(title, theme)}</h1>'
             f'<div class="sub" style="margin-top:24px">{sub}</div>'
             f'<div class="frame"><img src="data:image/jpeg;base64,{foto(img)}"></div></div>'
             '<div class="credit">Imagem ilustrativa</div>')
    return page(theme, inner, i, total, swipe=True, extra_css=PHOTO_CSS)


# ------------------------------------------------------------------ post 5 (tweet motivacional)
def post5():
    css = """
    body{background:radial-gradient(120% 90% at 85% 0%,#0F3D30 0%,#0A2E24 45%,#061C16 100%);color:#fff}
    .tw{position:absolute;left:110px;right:110px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
    .head{display:flex;align-items:center;gap:26px;margin-bottom:56px}
    .av{width:150px;height:150px;border-radius:50%;padding:6px;background:linear-gradient(135deg,#2FC6D6,#35E08F);flex:none}
    .av div{width:100%;height:100%;border-radius:50%;background:#0B0C0F;display:flex;align-items:center;justify-content:center}
    .av img{width:70%;display:block}
    .nm{font-weight:700;font-size:46px;line-height:1.1;display:flex;align-items:center;gap:12px}
    .nm svg{width:44px;height:44px}
    .hd{font-weight:400;font-size:36px;color:#A9C9BC;margin-top:4px}
    .tx p{font-weight:400;font-size:62px;line-height:1.3}
    .tx p + p{margin-top:44px}
    .tx b{font-weight:700;background:linear-gradient(90deg,#2FC6D6,#35E08F);-webkit-background-clip:text;background-clip:text;color:transparent}
    .sig{font-weight:400;font-size:40px;color:#A9C9BC;margin-top:60px}
    """
    inner = (f'<div class="tw"><div class="head"><div class="av"><div><img src="data:image/png;base64,{LOGO}"></div></div>'
             f'<div><div class="nm">Ensina Banco{VERIFIED}</div><div class="hd">@ensinabanco</div></div></div>'
             '<div class="tx"><p>Meta de dezembro não se bate no dia 30.</p>'
             '<p>Se bate em <b>cada atendimento bem feito</b>, a partir de hoje.</p></div>'
             '<div class="sig">Boa semana, time. 💚</div></div>')
    return [page("profundo", inner, top=False, extra_css=css)]


# ------------------------------------------------------------------ post 6 (13º investir)
def post6():
    th, T = "offwhite", 5
    s = [cover_photo(th, "Vendas", "Sobrou 13º? Ajude o cliente a **investir com segurança**",
                     "Antes do produto, a ordem certa.", "13-salario.jpg", 1, T)]
    s.append(point(th, "01", "Primeiro", "Quitar as **dívidas caras**",
                   "Se o cliente tem rotativo do cartão ou cheque especial, quitar costuma valer mais do que qualquer investimento.", 2, T))
    s.append(point(th, "02", "Depois", "Montar a **reserva de emergência**",
                   "De 3 a 6 meses de despesas, com liquidez diária e baixo risco: CDB de liquidez diária, Tesouro Selic ou fundo DI.", 3, T))
    s.append(point(th, "03", "Só então", "Investir para os **objetivos**",
                   "Prazo e perfil definem o produto: CDB, LCI, LCA, Tesouro IPCA+ ou previdência.", 4, T,
                   card="Explique a garantia do <b>FGC</b> (bancos) ou do <b>FGCoop</b> (cooperativas): até R$ 250 mil por CPF, por instituição."))
    q = qr_b64("https://www.fgc.org.br")
    s.append(page(th, f"""<div class="safe"><div class="chip">Material gratuito</div>
      <h1 style="font-size:76px">Quer o material completo sobre <span style="color:#16C46A">investimentos?</span></h1>
      <div class="sub">Comenta a palavra abaixo que a gente te envia.</div>
      <div style="margin-top:44px;display:flex;align-items:center;gap:22px;background:#0F1419;border-radius:999px;padding:22px 22px 22px 44px">
        <div style="flex:1;font-weight:800;font-size:52px;color:#35E08F;letter-spacing:.02em">INVESTIR</div>
        <div style="width:88px;height:88px;border-radius:50%;background:#35E08F;color:#06170F;font-size:40px;font-weight:800;display:flex;align-items:center;justify-content:center">&rarr;</div></div>
      <div style="margin-top:56px;display:flex;align-items:center;gap:28px;background:#fff;border:2px solid #E6E2D8;border-radius:28px;padding:24px 30px">
        <img src="data:image/png;base64,{q}" style="width:150px;height:150px;display:block">
        <div style="font-size:26px;line-height:1.45;color:#5B6B70;font-weight:500"><b style="color:#0F1419">Fonte:</b> Fundo Garantidor de Créditos (FGC)<br>fgc.org.br · FGCoop: fgcoop.coop.br</div></div>
      </div>""", 5, T))
    return s


# ------------------------------------------------------------------ post 8 (seguros)
def post8():
    th, T = "petroleo", 5
    s = [cover_photo(th, "Vendas", "Comece 2027 **protegido**: como falar de seguro sem assustar o cliente",
                     "Tranquilidade vende mais que medo.", "seguros-ferias.jpg", 1, T)]
    s.append(point(th, "01", "Venda tranquilidade, não medo", "Troque o **“e se acontecer?”**", None, 2, T,
                   card="Em vez de “e se acontecer alguma coisa?”, pergunte:<br><br><b>“O que você quer garantir em 2027?”</b>"))
    list_css = """
    .items{margin-top:36px;display:flex;flex-direction:column;gap:20px}
    .it{display:flex;gap:26px;align-items:center;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.10);border-radius:28px;padding:26px 32px}
    .it .k{flex:none;min-width:240px;font-weight:700;font-size:32px;color:#35E08F}
    .it p{font-weight:500;font-size:32px;line-height:1.35}
    """
    s.append(page(th, f"""<div class="safe">{num_html('02', th)}<div class="eyebrow">Os ganchos de dezembro</div>
      <h2>Cada plano pede uma <span class="kw-grad">proteção</span></h2>
      <div class="items">
        <div class="it"><div class="k">Férias</div><p>Seguro viagem</p></div>
        <div class="it"><div class="k">Carro novo</div><p>Seguro auto</p></div>
        <div class="it"><div class="k">Casa vazia</div><p>Seguro residencial</p></div>
        <div class="it"><div class="k">Família</div><p>Seguro de vida</p></div>
      </div></div>""", 3, T, swipe=True, extra_css=list_css))
    dialog_css = """
    .bubble{border-radius:34px;padding:34px 40px;font-size:36px;line-height:1.42;font-weight:500;max-width:86%}
    .who{font-weight:700;font-size:24px;letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px}
    .cli{background:rgba(255,255,255,.09);border:2px solid rgba(255,255,255,.12);align-self:flex-start;border-bottom-left-radius:8px}
    .cli .who{color:#B3CDD4}
    .ger{background:linear-gradient(120deg,#2FC6D6,#35E08F);color:#06170F;align-self:flex-end;border-bottom-right-radius:8px;margin-top:30px}
    """
    s.append(page(th, f"""<div class="safe">{num_html('03', th)}<div class="eyebrow">Na prática</div>
      <div style="display:flex;flex-direction:column;margin-top:16px">
      <div class="bubble cli"><div class="who">Cliente</div>“Vou viajar com a família em janeiro.”</div>
      <div class="bubble ger"><div class="who">Gerente</div>“Que ótimo! Se alguém precisar de médico durante a viagem, como ficam essas despesas? Posso te mostrar um seguro viagem.”</div>
      </div></div>""", 4, T, swipe=True, extra_css=dialog_css))
    s.append(page(th, """<div class="safe"><div class="chip">Material gratuito</div>
      <h1 style="font-size:78px">Quer o material completo de <span class="kw-grad">seguros?</span></h1>
      <div class="sub">Comenta a palavra abaixo que a gente te envia.</div>
      <div style="margin-top:54px;display:flex;align-items:center;gap:22px;background:#FFFFFF;border-radius:999px;padding:22px 22px 22px 44px">
        <div style="flex:1;font-weight:800;font-size:52px;color:#0E3A47;letter-spacing:.02em">SEGUROS</div>
        <div style="width:88px;height:88px;border-radius:50%;background:linear-gradient(135deg,#2FC6D6,#35E08F);color:#06170F;font-size:40px;font-weight:800;display:flex;align-items:center;justify-content:center">&rarr;</div></div>
      </div>""", 5, T))
    return s


# ------------------------------------------------------------------ post 9 (negociação)
def post9():
    th, T = "menta", 5
    s = [cover(th, "Dica", "3 macetes de **negociação** para fechar o ano",
               "Para usar já no próximo atendimento.", 1, T)]
    s.append(point(th, "01", "Macete 1", "Fale do **valor** antes do preço",
                   "Mostre o benefício para a vida do cliente antes de falar de taxa ou parcela.", 2, T))
    s.append(point(th, "02", "Macete 2", "Silêncio depois da **proposta**",
                   "Apresente e espere. Completar o silêncio com desconto é o erro mais comum.", 3, T))
    s.append(point(th, "03", "Macete 3", "Dê **duas opções**, não uma", None, 4, T,
                   card="“Prefere a parcela menor ou o prazo mais curto?”<br><br>A conversa vira <b>escolha</b>, não sim ou não."))
    s.append(page(th, """<div class="safe"><div class="chip">Dica</div>
      <h1 style="font-size:76px">Negociar bem é ajudar o cliente a <span style="color:#0E9F57">decidir</span>.</h1>
      <div class="sub">Não é pressionar. É conduzir.</div>
      <div style="margin-top:56px;align-self:flex-start;background:#0F2A20;color:#35E08F;
        font-weight:800;font-size:36px;padding:26px 46px;border-radius:999px">Salva para a próxima negociação</div></div>""", 5, T))
    return s


POSTS = {
    "post-05-abertura-semana": post5,
    "post-06-13-salario-investir": post6,
    "post-08-seguros": post8,
    "post-09-negociacao": post9,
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
