"""Monta os Reels da Central do Gerente (1080x1920) a partir das gravações de tela.

uso: python3 reels.py <pasta-gravacoes> <pasta-saida>
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "dezembro-2026" / "build"))
from render import FONTS, LOGO, VERIFIED  # noqa: E402

REC, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920
VW, VH = 545, 1180            # vídeo do app dentro do celular
VX, VY = (W - VW) // 2, 540
BZ = 16                       # borda do celular

BG = "radial-gradient(120% 70% at 85% 0%,#0F3D30 0%,#0A2E24 45%,#061C16 100%)"
BASE = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{font-family:'Poppins',sans-serif;background:{BG};color:#fff;position:relative;-webkit-font-smoothing:antialiased}}
.hd{{position:absolute;top:120px;left:80px;display:flex;align-items:center;gap:20px}}
.av{{width:96px;height:96px;border-radius:50%;padding:5px;background:linear-gradient(135deg,#2FC6D6,#35E08F)}}
.av div{{width:100%;height:100%;border-radius:50%;background:#0B0C0F;display:flex;align-items:center;justify-content:center}}
.av img{{width:70%}}
.nm{{font-weight:700;font-size:32px;display:flex;align-items:center;gap:10px}}.nm svg{{width:30px;height:30px}}
.hn{{font-weight:500;font-size:24px;color:#A9C9BC}}
.cap{{position:absolute;left:80px;right:80px;top:250px;height:260px;display:flex;flex-direction:column;justify-content:center;gap:16px}}
.step{{align-self:flex-start;background:#35E08F;color:#06170F;font-weight:800;font-size:26px;letter-spacing:.1em;text-transform:uppercase;padding:10px 24px;border-radius:999px}}
.tx{{font-weight:800;font-size:54px;line-height:1.12;letter-spacing:-.01em}}
.tx em{{font-style:normal;background:linear-gradient(90deg,#2FC6D6,#35E08F);-webkit-background-clip:text;background-clip:text;color:transparent}}
.ft{{position:absolute;left:0;right:0;bottom:120px;text-align:center;font-weight:600;font-size:26px;color:#A9C9BC}}
"""
HEAD = (f'<div class="hd"><div class="av"><div><img src="data:image/png;base64,{LOGO}"></div></div>'
        f'<div><div class="nm">Ensina Banco{VERIFIED}</div><div class="hn">@ensinabanco</div></div></div>')


def em(t):
    import re
    return re.sub(r"\*\*(.+?)\*\*", r"<em>\1</em>", t)


def shoot(html, out):
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "s.html"
        f.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS}{BASE}</style></head><body>{html}</body></html>", encoding="utf-8")
        raw = Path(d) / "r.png"
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=2", f"--window-size={W},{H}", f"--screenshot={raw}", f.as_uri()],
                       check=True, capture_output=True)
        Image.open(raw).convert("RGB").resize((W, H), Image.LANCZOS).save(out)


def bg_step(step, text, out):
    shoot(HEAD + f'<div class="cap"><div class="step">{step}</div><div class="tx">{em(text)}</div></div>'
          '<div class="ft">Central do Gerente · Ensina Banco</div>', out)


def card(chip, big, sub, out, cta=None):
    extra = ""
    if cta:
        extra = ('<div style="margin-top:70px;display:flex;flex-direction:column;gap:22px;align-items:flex-start">'
                 '<div style="background:linear-gradient(90deg,#2FC6D6,#35E08F);color:#06170F;font-weight:800;font-size:44px;padding:26px 48px;border-radius:999px">Link na bio &rarr;</div>'
                 '<div style="font-weight:600;font-size:36px;color:#C9E6DA">ou comenta <b style="color:#35E08F">CENTRAL</b> que a gente te manda</div></div>')
    shoot(HEAD + f'<div style="position:absolute;left:80px;right:80px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">'
          f'<div class="step">{chip}</div><div class="tx" style="font-size:96px;margin-top:34px;line-height:1.05">{em(big)}</div>'
          f'<div style="font-weight:500;font-size:40px;line-height:1.4;color:#C9E6DA;margin-top:34px">{sub}</div>{extra}</div>', out)


def frame_png(out):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([VX - BZ - 4, VY - BZ - 4, VX + VW + BZ + 4, VY + VH + BZ + 4], radius=78, fill=(53, 224, 143, 255))
    d.rounded_rectangle([VX - BZ, VY - BZ, VX + VW + BZ, VY + VH + BZ], radius=74, fill=(11, 12, 15, 255))
    hole = Image.new("L", (W, H), 0)
    ImageDraw.Draw(hole).rounded_rectangle([VX, VY, VX + VW, VY + VH], radius=56, fill=255)
    a = im.split()[3]
    a.paste(0, mask=hole)
    im.putalpha(a)
    im.save(out)


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def build(name, segs, start, speed, intro, outro):
    """segs: [(t_ini, t_fim, etapa, texto)] em segundos da gravação original."""
    tmp = OUT / f"_{name}"
    tmp.mkdir(exist_ok=True)
    frame_png(tmp / "frame.png")
    lst = []
    for i, (a, b, st, tx) in enumerate(segs):
        png = tmp / f"bg{i}.png"
        bg_step(st, tx, png)
        lst.append((png, (b - a) / speed))
    with open(tmp / "bg.txt", "w") as f:
        for png, dur in lst:
            f.write(f"file '{png}'\nduration {dur:.3f}\n")
        f.write(f"file '{lst[-1][0]}'\n")
    total = sum(d for _, d in lst)
    a0 = segs[0][0]
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "bg.txt"),
         "-ss", f"{a0:.3f}", "-i", str(REC / f"{name}.webm"), "-i", str(tmp / "frame.png"),
         "-filter_complex",
         f"[0:v]fps=30,format=yuv420p,scale={W}:{H}[bg];"
         f"[1:v]crop=390:844:0:0,setpts=(PTS-STARTPTS)/{speed},fps=30,scale={VW}:{VH}:flags=lanczos[app];"
         f"[bg][app]overlay={VX}:{VY}:shortest=1[v1];[v1][2:v]overlay=0:0,format=yuv420p[v]",
         "-map", "[v]", "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-r", "30",
         str(tmp / "meio.mp4")])
    parts = []
    for k, (chip, big, sub, dur, cta) in (("intro", intro), ("outro", outro)):
        png = tmp / f"{k}.png"
        card(chip, big, sub, png, cta)
        mp4 = tmp / f"{k}.mp4"
        run(["ffmpeg", "-y", "-loop", "1", "-i", str(png), "-t", str(dur), "-vf", "fps=30,format=yuv420p",
             "-c:v", "libx264", "-preset", "medium", "-crf", "18", str(mp4)])
        parts.append(mp4)
    seq = [parts[0], tmp / "meio.mp4", parts[1]]
    with open(tmp / "seq.txt", "w") as f:
        for s in seq:
            f.write(f"file '{s}'\n")
    final = OUT / f"reels-{name}.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "seq.txt"),
         "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
         "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(final)])
    # capa do reels (frame da intro)
    Image.open(tmp / "intro.png").save(OUT / f"reels-{name}-capa.png")
    print(name, final)


m = json.loads((REC / "abordagens.json").read_text())
build("abordagens", [
    (m["inicio"], m["dados"], "Passo 1", "Abra a **Central de Abordagens**"),
    (m["dados"], m["banco"], "Passo 2", "Preencha o **nome do cliente** e os seus dados"),
    (m["banco"], m["abordagem"], "Passo 3", "Escolha o **banco** e o **produto**"),
    (m["abordagem"], m["copiar"], "Passo 4", "A mensagem já sai com o **nome do cliente**"),
    (m["copiar"], m["fim"] + 0.5, "Passo 5", "Toque em **copiar** e cole no WhatsApp"),
], m["inicio"], 1.0,
    ("Central do Gerente", "Mensagem pronta de WhatsApp em **30 segundos**", "Veja como usar a Central de Abordagens.", 2.5, None),
    ("Central do Gerente", "Pare de começar do **zero**", "Abordagens prontas por produto e por banco.", 3.5, True))

t = json.loads((REC / "tour.json").read_text())
build("tour", [
    (t["inicio"], t["abordagens"], "Central do Gerente", "Suas **ferramentas** num lugar só"),
    (t["abordagens"], t["cartao"], "Abordagens", "Mensagens prontas de **WhatsApp**"),
    (t["cartao"], t["consorcio"], "Cartão", "Sua arte de **apresentação** pronta"),
    (t["consorcio"], t["credito"], "Consórcio", "Carta, parcela e **lance** na hora"),
    (t["credito"], t["seguro"], "Crédito", "Amortização e **economia** de juros"),
    (t["seguro"], t["carreira"], "Seguro de Vida", "A **proteção ideal** da família"),
    (t["carreira"], t["fim"] + 0.3, "Carreira", "Currículo e **LinkedIn** em 8 passos"),
], t["inicio"], 1.3,
    ("Central do Gerente", "O app de quem atende em **banco e cooperativa**", "Abordagens, simuladores e carreira num lugar só.", 2.5, None),
    ("Central do Gerente", "Atenda melhor com a **Central**", "Feita por quem entende de banco e cooperativa.", 3.5, True))
