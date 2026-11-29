"""Capa em vídeo: grade clara com imagens trocando no ritmo, 'tchum' a cada troca."""
import os, glob, random, wave, numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../.."); FON = os.path.abspath(f"{H}/../fonts")
OUT = f"{R}/videos/capa-grade"; FR = f"{OUT}/frames"; os.makedirs(FR, exist_ok=True)
W, Hh, C = 1080, 1350, 270; FPS = 30; BG = (247, 243, 236); INK = (43, 33, 24)
random.seed(7)
pool = sorted(glob.glob(f"{R}/mockups-foto/*.jpg")) + sorted(glob.glob(f"{R}/mockups-estudio/slides/e*.jpg"))
pool = [p for p in pool if not any(k in p for k in ("faixa-tijolo", "e4-navegador", "e1-logo"))]
def sq(p, s):
    im = Image.open(p).convert("RGB"); k = min(im.size); x = (im.width - k)//2; y = int((im.height - k) * .45)
    return im.crop((x, y, x+k, y+k)).resize((s, s), Image.LANCZOS)
imgs = [sq(p, C) for p in pool]
# células: (coluna, linha) com imagem; texto em duas; resto vazio claro
cells = [(0,0), (2,0), (1,1), (3,1), (2,2), (0,3), (3,3), (1,4)]
F1 = ImageFont.truetype(f"{FON}/Jost.ttf", 34); F1.set_variation_by_axes([450]) if hasattr(F1, "set_variation_by_axes") else None
F2 = ImageFont.truetype(f"{FON}/Jost.ttf", 14)
def base():
    im = Image.new("RGB", (W, Hh), BG); d = ImageDraw.Draw(im)
    for x in range(1, 4): d.line((x*C, 0, x*C, Hh), fill=(236, 230, 220), width=1)
    for y in range(1, 5): d.line((0, y*C, W, y*C), fill=(236, 230, 220), width=1)
    d.text((2*C + 40, 1*C + 100), "Penteadeiras\nCoutinho", font=F1, fill=INK, spacing=4)
    for txt, cx, cy, col in [("IDENTIDADE VISUAL", 1, 2, INK), ("NYDE CREATIVE", 2, 4, (150, 140, 128))]:
        t = " ".join(txt); bw = d.textlength(t, font=F2); d.text((cx*C + (C - bw)/2, cy*C + C/2 - 9), t, font=F2, fill=col)
    return im
B = base()
# ritmo: troca em batidas; acelera no meio e termina com 4 batidas fortes e pausa
beats = [0.0]
t = 0.0
for g in [0.42]*4 + [0.3]*4 + [0.2]*8 + [0.14]*8 + [0.3]*1 + [0.36]*4: t += g; beats.append(round(t, 3))
END = beats[-1] + 1.6
strong = set(beats[-4:])
order = [random.sample(range(len(imgs)), len(cells)) for _ in beats]
for k in range(1, len(order)):  # nunca repete a mesma imagem no mesmo quadro em seguida
    order[k] = [(v if v != order[k-1][i] else (v + 3) % len(imgs)) for i, v in enumerate(order[k])]
# quadro final: escolhas bonitas fixas
fin = {"estudio-e2-cartoes-leque", "foto-fachada-real", "foto-caneca", "foto-pote", "foto-madeira-dourado", "foto-cartao-mao-creme", "estudio-e5-copo", "foto-sacola-porta"}
names = [os.path.basename(p) for p in pool]
pick = [i for i, n in enumerate(names) if any(f.split("-",1)[1] in n for f in fin)][:len(cells)]
if len(pick) == len(cells): order[-1] = pick
N = int(END * FPS)
for f in range(N):
    t = f / FPS; b = max(i for i, x in enumerate(beats) if x <= t + 1e-6)
    im = B.copy()
    for ci, (cx, cy) in enumerate(cells):
        im.paste(imgs[order[b][ci]], (cx*C, cy*C))
    im.save(f"{FR}/{f:04d}.png")
# som: 'tchum' grave a cada troca, mais forte nas 4 últimas
sr = 44100; audio = np.zeros(int(END * sr) + sr)
def tchum(t0, amp):
    n = int(.32 * sr); tt = np.arange(n) / sr
    f = 55 + 140 * np.exp(-tt * 28); ph = 2*np.pi*np.cumsum(f)/sr
    body = np.sin(ph) * np.exp(-tt * 11)
    click = np.random.default_rng(int(t0*1000)).normal(0, 1, n) * np.exp(-tt * 260) * .35
    air = np.sin(2*np.pi*2400*tt) * np.exp(-tt * 90) * .08
    s = int(t0 * sr); audio[s:s+n] += amp * (body + click + air)
for x in beats: tchum(x, 1.0 if x in strong else .45)
# reverb leve
rv = np.zeros_like(audio)
for d, g in [(.05, .25), (.11, .15), (.19, .08)]: k = int(d*sr); rv[k:] += audio[:-k] * g
audio = audio + rv; audio = audio / np.max(np.abs(audio)) * .85
fade = int(.4 * sr); audio[-fade:] *= np.linspace(1, 0, fade)
pcm = (audio * 32767).astype("<i2")
with wave.open(f"{OUT}/som.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", f"{FR}/%04d.png", "-i", f"{OUT}/som.wav",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                f"{OUT}/penteadeiras-coutinho-capa-grade.mp4"], check=True)
print("ok", N, "frames", END, "s", pick)
