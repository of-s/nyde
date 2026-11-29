"""Reel Acelera com fotos: cortes pelos mockups reais que começam em ~0,47 s e encurtam até ~0,07 s, terminando na assinatura. Som próprio feito com numpy."""
import os, glob, wave, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../.."); FON = os.path.abspath(f"{H}/../fonts")
OUT = f"{R}/videos"; FR = f"{OUT}/acelera-fotos-frames"; os.makedirs(FR, exist_ok=True)
W, HH, FPS, P = 1080, 1920, 30, "penteadeiras-coutinho"
CAFE, BEGE, CREME, BRONZE = (30, 23, 17), (216, 185, 138), (243, 232, 211), (181, 139, 86)
def cover(p):
    im = Image.open(p).convert("RGB"); s = max(W / im.width, HH / im.height)
    im = im.resize((int(im.width*s)+1, int(im.height*s)+1), Image.LANCZOS); x = (im.width-W)//2; y = (im.height-HH)//2
    return im.crop((x, y, x+W, y+HH))
names = ["fachada-real", "cartao-mao-creme", "madeira-dourado", "caneca", "sacola-porta", "pote", "bloco", "cartoes-pedra", "placa-luz-janela",
         "cartao-mao", "papel-natal", "ecobag", "placa-sombra-planta"]
shots = [cover(f"{R}/mockups-foto/{P}-foto-{n}.jpg") for n in names]
shots += [cover(f"{R}/mockups-estudio/slides/{n}.jpg") for n in ["e2-cartoes-leque", "e6-caixa", "e5-copo", "e7-cartoes", "e8-celular"]]
order = [0, 1, 2, 3, 13, 4, 5, 14, 6, 7, 15, 8, 9, 16, 10, 11, 17, 12, 0, 2, 13, 3, 1, 14]
durs = list(np.geomspace(.47, .07, len(order)))
sig = Image.new("RGB", (W, HH), CAFE); lg = Image.open(f"{R}/marca/{P}-logo-metalica-clara.png").convert("RGBA")
lg = lg.resize((600, int(lg.height*600/lg.width)), Image.LANCZOS); sig.paste(lg, ((W-lg.width)//2, 820 - lg.height//2), lg)
d = ImageDraw.Draw(sig); F = ImageFont.truetype(f"{FON}/Jost.ttf", 28); F2 = ImageFont.truetype(f"{FON}/Jost.ttf", 22)
for txt, y, f, c in [("elegância diante do espelho", 1120, F, BEGE), ("@penteadeirascoutinho", 1180, F2, BRONZE), ("identidade visual por NYDE Creative", 1680, F2, (137, 97, 58))]:
    t = " ".join(txt) if f is F2 and txt.startswith("identidade") else txt; bw = d.textlength(t, font=f); d.text(((W-bw)/2, y), t, font=f, fill=c)
def zoom(im, s):
    w2, h2 = int(W*s), int(HH*s); z = im.resize((w2, h2), Image.BILINEAR); x, y = (w2-W)//2, (h2-HH)//2; return z.crop((x, y, x+W, y+HH))
f = 0; cuts = []; t = 0.0
for k, dur in zip(order, durs):
    n = max(2, round(dur * FPS)); cuts.append(t)
    for i in range(n): zoom(shots[k], 1 + .05 * i / n).save(f"{FR}/{f:04d}.jpg", quality=90); f += 1
    t += n / FPS
T_SIG = t; nsig = int(2.6 * FPS)
for i in range(nsig):
    a = min(1, i / 8); im = Image.blend(Image.new("RGB", (W, HH), (251, 246, 238)), sig, a) if i < 8 else sig
    zoom(im, 1.04 - .04 * min(1, i / nsig)).save(f"{FR}/{f:04d}.jpg", quality=90); f += 1
END = f / FPS
sr = 44100; a = np.zeros(int((END + 1) * sr)); rng = np.random.default_rng(3)
def put(x, t0):
    s = max(0, int(t0 * sr)); a[s:s+len(x)] += x[:len(a)-s]
def lp(x, k): return np.convolve(x, np.ones(k)/k, "same")
for i, c in enumerate(cuts):
    n = int(.16 * sr); tt = np.arange(n)/sr; w = lp(rng.standard_normal(n), 6) * np.sin(np.pi * tt / .16) ** 2 * .5
    click = np.sin(2*np.pi*2200*tt) * np.exp(-tt*180) * .35; put(w + click, c - .05)
n = int(1.6 * sr); r = np.linspace(0, 1, n); put(lp(rng.standard_normal(n), 3) * r**2 * .35 + .08*np.sin(2*np.pi*(110+330*r**2)*np.arange(n)/sr)*r, T_SIG - 1.6)
tt = np.arange(int(1.8*sr))/sr; put(.95*np.sin(2*np.pi*(48+40*np.exp(-tt*18))*tt)*np.exp(-tt*2.4) + .25*lp(rng.standard_normal(len(tt)), 4)*np.exp(-tt*7), T_SIG)
tt = np.arange(int(2.2*sr))/sr; put(sum(np.sin(2*np.pi*fq*tt)*np.exp(-tt*(2.2+i)) for i, fq in enumerate([880, 1318.5, 1760, 2637]))*.12, T_SIG + .5)
a = a[:int(END*sr)]; a = a / np.abs(a).max() * .89
with wave.open(f"{OUT}/acelera-fotos.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", f"{FR}/%04d.jpg", "-i", f"{OUT}/acelera-fotos.wav", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"{OUT}/{P}-reels-acelera-fotos.mp4"], check=True)
print("ok", f, "quadros", round(END, 2), "s")
