"""Reels com som (estilo Acelera) e Antes e depois, feitos com PIL + numpy + ffmpeg."""
import os, subprocess, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../.."); OUT = f"{R}/videos"; FOT = f"{R}/identidade/fotos"
W, HH, FPS = 1080, 1920, 30
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = "#2B2118", "#59402B", "#89613A", "#B58B56", "#D8B98A", "#F3E8D3", "#FBF6EE"
JOST = ImageFont.truetype(f"{H}/Jost-400.ttf", 26)
def fill(c): return Image.new("RGB", (W, HH), c)
def photo(n, veil=None, a=0.0):
    im = Image.open(f"{FOT}/foto-{n}.jpg").convert("RGB"); k = max(W / im.width, HH / im.height)
    im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1), Image.LANCZOS)
    x = (im.width - W) // 2; im = im.crop((x, 0, x + W, HH))
    if veil: im = Image.blend(im, fill(veil), a)
    return im
def logo(name, w):
    im = Image.open(f"{R}/marca/penteadeiras-coutinho-{name}.png").convert("RGBA"); return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
def spaced(d, y, txt, color, sp=10):
    tw = sum(d.textlength(c, font=JOST) for c in txt) + sp * (len(txt) - 1); x = (W - tw) / 2
    for c in txt: d.text((x, y), c, font=JOST, fill=color); x += d.textlength(c, font=JOST) + sp
def zoom(im, s):
    if s <= 1.0001: return im
    w2, h2 = int(W * s), int(HH * s); z = im.resize((w2, h2), Image.BILINEAR); x, y = (w2 - W) // 2, (h2 - HH) // 2; return z.crop((x, y, x + W, y + HH))
def write_wav(path, x, sr=44100):
    x = np.clip(x / (np.abs(x).max() + 1e-9) * 0.89, -1, 1); d = (x * 32767).astype(np.int16)
    with wave.open(path, "w") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes(d.tobytes())
def swoosh(sr, dur=.16, f0=1800):
    n = int(sr * dur); t = np.arange(n) / sr; noise = np.random.randn(n)
    # filtro passa-banda simples (média móvel + diferença) e envelope
    k = 8; sm = np.convolve(noise, np.ones(k) / k, "same"); env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return (sm * env * .6 + .25 * np.sin(2 * np.pi * f0 * t) * np.exp(-t * 60))
def encode(frames_dir, wav, out):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{frames_dir}/%04d.jpg", "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out], check=True)

def acelera(nome, bgs, lg, final_bg, tag_c):
    import shutil; fd = f"{H}/fr_{nome}"; shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
    durs = []; d = .47
    while sum(durs) < 5.6: durs.append(d); d = max(.07, d * .86)
    L = logo(lg, 760); fi = 0; sr = 44100; cuts = []; t = 0
    for i, du in enumerate(durs):
        bg = bgs[i % len(bgs)]; n = max(1, round(du * FPS)); cuts.append(t)
        for k in range(n):
            im = zoom(bg, 1.05 - .05 * (k / n)).copy(); im.paste(L, ((W - L.width) // 2, (HH - L.height) // 2), L)
            im.save(f"{fd}/{fi:04d}.jpg", quality=90); fi += 1
        t += n / FPS
    t_final = t; nf = int(2.4 * FPS)
    for k in range(nf):
        im = final_bg.copy(); a = min(1, k / 12); s = 1.04 - .04 * min(1, k / 20)
        L2 = L.resize((int(L.width * s), int(L.height * s)), Image.LANCZOS); im.paste(L2, ((W - L2.width) // 2, (HH - L2.height) // 2), L2)
        if k > 14:
            dr = ImageDraw.Draw(im); spaced(dr, HH // 2 + 300, "ELEGÂNCIA DIANTE DO ESPELHO", tag_c)
        im.save(f"{fd}/{fi:04d}.jpg", quality=90); fi += 1
    total = fi / FPS; x = np.zeros(int(sr * (total + .2)))
    for c in cuts:
        s = swoosh(sr, .14, 1500 + np.random.rand() * 900); i0 = int(c * sr); x[i0:i0 + len(s)] += s
    # subida antes da assinatura
    n = int(sr * .8); tt = np.arange(n) / sr; sweep = np.sin(2 * np.pi * (200 + 900 * tt / .8) * tt) * (tt / .8) ** 2 * .35
    i0 = int((t_final - .8) * sr); x[i0:i0 + n] += sweep
    # impacto grave com brilho
    n = int(sr * 1.8); tt = np.arange(n) / sr; hit = np.sin(2 * np.pi * 52 * tt) * np.exp(-tt * 3) * 1.2 + np.sin(2 * np.pi * 2093 * tt) * np.exp(-tt * 4) * .12 + np.sin(2 * np.pi * 3136 * tt) * np.exp(-tt * 5) * .08
    i0 = int(t_final * sr); x[i0:i0 + n] += hit[:len(x) - i0]
    wav = f"{fd}.wav"; write_wav(wav, x); out = f"{OUT}/penteadeiras-coutinho-reels-{nome}.mp4"; encode(fd, wav, out)
    Image.open(f"{fd}/{fi-1:04d}.jpg").save(f"{OUT}/penteadeiras-coutinho-reels-{nome}.jpg", quality=88)
    shutil.rmtree(fd); os.remove(wav); print("ok", nome, round(total, 1), "s")

def antes_depois():
    import shutil; fd = f"{H}/fr_ad"; shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
    org = Image.open(f"{R}/identidade/origem/logo-escolhida.jpg").convert("RGB")
    # recorta a área da logo no original e coloca no centro do creme
    box = org.crop((250, 170, 1290, 830)); bw = 880; box = box.resize((bw, int(box.height * bw / box.width)), Image.LANCZOS)
    base = fill("#FDF6F0"); oy = (HH - box.height) // 2; base.paste(box, ((W - bw) // 2, oy))
    k = bw / 1040; lw = (1243 - 294) * k  # posição da logo no original (do traçado)
    lx = (W - bw) // 2 + (294 - 250) * k; ly = oy + (232 - 170) * k
    vec = fill("#FDF6F0"); L = logo("logo-metalica", int(round(lw * 1.08)))
    pad = L.width * .04 / 1.08; vec.paste(L, (int(round(lx - pad)), int(round(ly - pad))), L)
    def label(im, txt, sub):
        d = ImageDraw.Draw(im); f = ImageFont.truetype(f"{H}/Jost-400.ttf", 30); tw = d.textlength(txt, font=f) + 10 * len(txt)
        d.rounded_rectangle(((W - tw) / 2 - 34, 180, (W + tw) / 2 + 34, 252), 36, fill=CAFE); spaced_f(d, 196, txt, CREME, f, 10)
        spaced_f(d, HH - 230, sub, CARA, ImageFont.truetype(f"{H}/Jost-400.ttf", 24), 7)
    fi = 0
    for k in range(int(6.4 * FPS)):
        t = k / FPS
        if t < 2: im = base.copy(); label(im, "ANTES", "IMAGEM COM BRILHO E DEGRADÊ")
        elif t < 3.2:
            p = (t - 2) / 1.2; p = p * p * (3 - 2 * p); xw = int(W * p); im = base.copy(); im.paste(vec.crop((0, 0, xw, HH)), (0, 0))
            d = ImageDraw.Draw(im); d.line([(xw, 0), (xw, HH)], fill=BRONZE, width=4); label(im, "DEPOIS" if p > .5 else "ANTES", "REDESENHADA EM VETOR")
        else: im = vec.copy(); label(im, "DEPOIS", "REDESENHADA EM VETOR")
        im.save(f"{fd}/{fi:04d}.jpg", quality=90); fi += 1
    sr = 44100; x = np.zeros(int(sr * 6.6)); s = swoosh(sr, .9, 900); i0 = int(2 * sr); x[i0:i0 + len(s)] += s * 1.2
    n = int(sr * 2); tt = np.arange(n) / sr; x[int(3.2 * sr):int(3.2 * sr) + n] += (np.sin(2 * np.pi * 1568 * tt) * .2 + np.sin(2 * np.pi * 2349 * tt) * .12) * np.exp(-tt * 3)
    wav = f"{fd}.wav"; write_wav(wav, x); out = f"{OUT}/penteadeiras-coutinho-antes-depois-logo.mp4"; encode(fd, wav, out)
    Image.open(f"{fd}/{fi-1:04d}.jpg").save(f"{OUT}/penteadeiras-coutinho-antes-depois-logo.jpg", quality=88); shutil.rmtree(fd); os.remove(wav); print("ok antes-depois")
def spaced_f(d, y, txt, color, f, sp):
    tw = sum(d.textlength(c, font=f) for c in txt) + sp * (len(txt) - 1); x = (W - tw) / 2
    for c in txt: d.text((x, y), c, font=f, fill=color); x += d.textlength(c, font=f) + sp

def etiquetas():
    """Modelos para montar antes e depois com vídeos da cliente: etiquetas transparentes e encerramento."""
    for txt in ("ANTES", "DEPOIS"):
        im = Image.new("RGBA", (W, HH), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(f"{H}/Jost-400.ttf", 34)
        tw = d.textlength(txt, font=f) + 12 * len(txt); d.rounded_rectangle(((W - tw) / 2 - 40, 200, (W + tw) / 2 + 40, 282), 41, fill=CAFE); spaced_f(d, 218, txt, CREME, f, 12)
        im.save(f"{OUT}/penteadeiras-coutinho-etiqueta-{txt.lower()}.png")
    im = fill(CAFE); L = logo("logo-metalica-clara", 760); im.paste(L, ((W - L.width) // 2, (HH - L.height) // 2 - 60), L)
    d = ImageDraw.Draw(im); spaced(d, HH // 2 + 260, "@PENTEADEIRASCOUTINHO", BEGE); im.save(f"{OUT}/penteadeiras-coutinho-encerramento.jpg", quality=92); print("ok etiquetas")

if __name__ == "__main__":
    np.random.seed(7)
    dk = lambda n: photo(n, "#1c140e", .45)
    import sys
    if "ad" in sys.argv: antes_depois(); raise SystemExit
    acelera("acelera-escuro", [fill(CAFE), dk("camarim"), fill(CHOC), dk("nogueira"), fill("#3a2b1f"), dk("gaveta"), fill(CARA), dk("natural")], "logo-metalica-clara", fill(CAFE), BEGE)
    lt = lambda n: photo(n, PAPEL, .62)
    acelera("acelera-claro", [fill(CREME), lt("nogueira"), fill(BEGE), lt("natural"), fill(PAPEL), lt("gaveta"), fill("#EADBC0"), lt("camarim")], "logo-metalica", fill(CREME), CARA)
    antes_depois(); etiquetas()
