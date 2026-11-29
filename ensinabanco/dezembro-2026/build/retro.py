"""Retrospectiva 2026 no universo bancário (modelo Manchete). Seg 28/12."""
import base64
import io
import re

import qrcode
from fotos import b64, has
from render import ROOT, page, shoot, strip

OUT = ROOT / "semana-5" / "post-20-retrospectiva-2026"
FONTES_URL = "https://of-s.github.io/nydeprojetos/ensina-banco/fontes/"
T = 9
CREDIT = {
    "abr-master.jpg": "Foto: Rovena Rosa/Agência Brasil",
    "abr-pix.jpg": "Foto: Bruno Peres/Agência Brasil",
    "abr-bc-torre.jpg": "Foto: Antonio Cruz/Agência Brasil",
    "abr-bc-entrada.jpg": "Foto: Rafa Neddermeyer/Agência Brasil",
    "abr-dinheiro.jpg": "Foto: Marcello Casal Jr/Agência Brasil",
}


def kwg(t):
    return re.sub(r"\*\*(.+?)\*\*", r'<span style="color:#35E08F">\1</span>', t)


def kw_block(t):
    """Manchete em blocos brancos (texto preto, palavra-chave verde)."""
    return re.sub(r"\*\*(.+?)\*\*", r'<span style="color:#16A85C">\1</span>', t)


BASE = """
body{background:linear-gradient(180deg,#181A1F 0%,#0B0C0F 100%);color:#fff}
.top{z-index:6}.name{color:#fff}.handle{color:#C9D3D6}
.bgph{position:absolute;left:0;right:0;top:0;background-size:cover;background-position:center}
.credit{position:absolute;left:90px;bottom:112px;font-weight:500;font-size:20px;color:rgba(255,255,255,.55);z-index:6}
.tag{align-self:flex-start;background:#35E08F;color:#06170F;font-weight:700;font-size:24px;letter-spacing:.12em;
  text-transform:uppercase;padding:12px 26px;border-radius:999px}
"""


def cover():
    css = BASE + """
    .col{position:absolute;left:0;right:0;top:0;height:760px;display:grid;grid-template-rows:1fr 1fr 1fr;gap:6px;background:#0B0C0F}
    .col div{background-size:cover;background-position:center;position:relative}
    .col div::after{content:"";position:absolute;left:0;right:0;top:0;height:6px;background:linear-gradient(90deg,#2FC6D6,#35E08F)}
    .colfade{position:absolute;left:0;right:0;top:520px;height:250px;background:linear-gradient(180deg,rgba(11,12,15,0),#0B0C0F)}
    .topfade{position:absolute;left:0;right:0;top:0;height:230px;background:linear-gradient(180deg,rgba(11,12,15,.8),rgba(11,12,15,0))}
    .cv{position:absolute;left:90px;right:90px;bottom:170px;display:flex;flex-direction:column;gap:28px}
    .hl{font-weight:800;font-size:78px;line-height:1.3;letter-spacing:-.015em}
    .hl span.b{background:#fff;color:#0F1419;padding:2px 18px;border-radius:10px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
    .go{font-weight:700;font-size:30px;color:#fff;display:flex;gap:14px;align-items:center}
    .go i{color:#35E08F;font-style:normal;font-size:36px}
    """
    pics = ["abr-master.jpg", "abr-pix.jpg", "abr-bc-torre.jpg"]
    col = "".join(f'<div style="background-image:url(data:image/jpeg;base64,{b64(p)})"></div>' for p in pics)
    inner = (f'<div class="col">{col}</div><div class="colfade"></div><div class="topfade"></div>'
             '<div class="cv"><div class="tag">Retrospectiva 2026</div>'
             f'<div class="hl"><span class="b">{kw_block("2026 em bancos e cooperativas: as **manchetes** do ano")}</span></div>'
             '<div class="go"><i>&rarr;</i> Arrasta e relembre</div></div>'
             '<div class="credit">Fotos: Rovena Rosa, Bruno Peres e Antonio Cruz/Agência Brasil</div>')
    return page("profundo", inner, 1, T, extra_css=css)


def news(i, img, mes, num, num_sub, title, text, fonte):
    photo = img and has(img)
    css = BASE + f"""
    .bgph{{height:{560 if photo else 0}px;background-position:center {('18%' if img=='retro-ir.jpg' else '40%')}}}
    .fade{{position:absolute;left:0;right:0;top:300px;height:262px;background:linear-gradient(180deg,rgba(24,26,31,0),#181A1F)}}
    .topfade{{position:absolute;left:0;right:0;top:0;height:240px;background:linear-gradient(180deg,rgba(11,12,15,.75),rgba(11,12,15,0))}}
    .nw{{position:absolute;left:90px;right:90px;top:{500 if photo else 250}px;bottom:200px;display:flex;flex-direction:column;justify-content:{'flex-start' if photo else 'center'}}}
    .num{{font-weight:800;font-size:{110 if photo else 150}px;line-height:1;letter-spacing:-.03em;margin-top:26px;
      background:linear-gradient(90deg,#35D0D8,#35E08F);-webkit-background-clip:text;background-clip:text;color:transparent}}
    .nsub{{font-weight:600;font-size:26px;color:#9FB0B5;margin-top:10px}}
    .ttl{{font-weight:800;font-size:54px;line-height:1.14;margin-top:28px;letter-spacing:-.01em}}
    .txt{{font-weight:500;font-size:32px;line-height:1.45;color:#C9D3D6;margin-top:22px}}
    .src{{position:absolute;left:90px;right:300px;bottom:112px;font-weight:500;font-size:21px;color:#8193A0}}
    .src b{{color:#C9D3D6;font-weight:600}}
    """
    bg = (f'<div class="bgph" style="background-image:url(data:image/jpeg;base64,{b64(img)})"></div><div class="fade"></div><div class="topfade"></div>'
          if photo else "")
    inner = (bg + f'<div class="nw"><div class="tag">{mes}</div><div class="num">{num}</div><div class="nsub">{num_sub}</div>'
             f'<div class="ttl">{kwg(title)}</div><div class="txt">{text}</div></div>'
             f'<div class="src"><b>Fonte:</b> {fonte}' + ((' · ' + CREDIT.get(img, 'Imagem ilustrativa')) if photo else '') + '</div>')
    return page("profundo", inner, i, T, swipe=True, extra_css=css)


def leitura():
    css = BASE + """
    .nw{position:absolute;left:90px;right:90px;top:230px;bottom:200px;display:flex;flex-direction:column;justify-content:center}
    .ttl{font-weight:800;font-size:76px;line-height:1.1;margin-top:30px}
    .its{margin-top:40px;display:flex;flex-direction:column;gap:20px}
    .it{background:rgba(255,255,255,.05);border:2px solid rgba(255,255,255,.08);border-left:10px solid #35E08F;border-radius:24px;padding:26px 32px}
    .it b{display:block;font-weight:700;font-size:32px;color:#fff}
    .it span{display:block;font-weight:500;font-size:29px;line-height:1.4;color:#C9D3D6;margin-top:6px}
    """
    items = [("Cliente mais protegido", "O FGC pagou quem tinha direito e o MED 2.0 deixou o Pix mais seguro."),
             ("Juros ainda altos", "Cuidado redobrado no crédito e boa hora para conversar sobre renda fixa."),
             ("Carreira em movimento", "O setor muda rápido. Quem se atualiza sai na frente.")]
    its = "".join(f'<div class="it"><b>{a}</b><span>{b}</span></div>' for a, b in items)
    inner = f'<div class="nw"><div class="tag">A leitura</div><div class="ttl">{kwg("O que 2026 **ensinou**")}</div><div class="its">{its}</div></div>'
    return page("profundo", inner, 8, T, swipe=True, extra_css=css)


def cta():
    q = qrcode.QRCode(border=1, box_size=10)
    q.add_data(FONTES_URL)
    buf = io.BytesIO()
    q.make_image(fill_color="#0F1419", back_color="white").save(buf, "PNG")
    qr = base64.b64encode(buf.getvalue()).decode()
    css = BASE + """
    .nw{position:absolute;left:90px;right:90px;top:230px;bottom:200px;display:flex;flex-direction:column;justify-content:center}
    .ttl{font-weight:800;font-size:76px;line-height:1.12;margin-top:30px}
    .sub{font-weight:500;font-size:36px;color:#C9D3D6;margin-top:24px}
    .qr{margin-top:56px;display:flex;align-items:center;gap:30px;background:rgba(255,255,255,.05);border:2px solid rgba(255,255,255,.08);border-radius:28px;padding:26px 30px}
    .qr img{width:170px;height:170px;border-radius:12px;background:#fff;padding:8px}
    .qr div{font-weight:500;font-size:27px;line-height:1.45;color:#C9D3D6}
    .qr b{color:#fff;font-weight:700}
    """
    inner = (f'<div class="nw"><div class="tag">Retrospectiva 2026</div>'
             f'<div class="ttl">{kwg("Qual manchete mais mexeu com o seu **dia a dia**?")}</div>'
             '<div class="sub">Conta aqui nos comentários.</div>'
             f'<div class="qr"><img src="data:image/png;base64,{qr}"><div><b>Todas as fontes</b><br>Aponte a câmera para ver os links oficiais e as matérias.<br>@ensinabanco</div></div></div>')
    return page("profundo", inner, 9, T, extra_css=css)


SLIDES = [
    cover,
    lambda: news(2, "retro-ir.jpg", "Janeiro", "R$ 5 mil", "cerca de 10 milhões de brasileiros",
                 "Isenção do IR para quem ganha até **R$ 5 mil** começa a valer",
                 "A nova tabela vale desde 1º de janeiro. Na declaração, o efeito aparece em 2027.",
                 "Planalto (gov.br)"),
    lambda: news(3, "abr-master.jpg", "Janeiro", "R$ 32,5 bi", "pagos a 75% dos credores ainda em janeiro",
                 "FGC começa a pagar os credores do **Banco Master**",
                 "Após a liquidação pelo Banco Central em novembro de 2025, a garantia de até R$ 250 mil por CPF funcionou.",
                 "Agência Brasil"),
    lambda: news(4, "abr-pix.jpg", "Fevereiro a setembro", "80 dias", "para contestar uma devolução (antes eram 30)",
                 "**MED 2.0**: Pix ganha rastreamento contra golpes",
                 "Desde fevereiro, o dinheiro suspeito pode ser rastreado entre contas. Em setembro, o prazo de contestação aumentou.",
                 "Agência Brasil"),
    lambda: news(5, "abr-bc-entrada.jpg", "2026", "15 a 20", "instituições afetadas, segundo estimativa do BC",
                 "Fintechs sem licença deixam de usar **“banco”** no nome",
                 "Pela Resolução Conjunta 17/2025, só instituições com licença bancária, ou de conglomerado com banco, podem usar “banco” ou “bank”.",
                 "Jornal de Brasília"),
    lambda: news(6, "abr-bc-torre.jpg", "Março a novembro", "13,75%", "Selic no fim do ciclo de cortes",
                 "Selic sai de 15% e chega a **13,75%**; em novembro, o Copom pausa",
                 "Foram cinco cortes de 0,25 ponto entre março e setembro. Em 4 de novembro, o Copom manteve a taxa por cautela com a inflação.",
                 "InfoMoney · Suno · Banco Central"),
    lambda: news(7, "retro-reestruturacao.jpg", "Novembro", "~600", "desligamentos, segundo os sindicatos",
                 "Itaú, Inter e BV fazem **reestruturações**",
                 "Os cortes foram ligados a reorganização de áreas e avanço tecnológico. Os bancos não comentaram os números.",
                 "Seu Dinheiro"),
    leitura,
    cta,
]

if __name__ == "__main__":
    pngs = []
    for k, fn in enumerate(SLIDES, 1):
        p = OUT / f"slide-{k:02d}.png"
        shoot(fn(), p)
        pngs.append(p)
    strip(pngs, ROOT / "semana-5" / "_conferencia" / "post-20-retrospectiva-2026.png")
    print("ok", len(pngs))
