"""Capa em vídeo: grade 4x5 em que TODOS os quadros trocam juntos no ritmo, 'tchum' a cada troca."""
import os, glob, random, wave, numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../../.."); FON = os.path.abspath(f"{H}/../fonts"); MAR = f"{R}/marca"
OUT = f"{R}/videos/capa-grade"; FR = f"{OUT}/frames" + ("-story" if "story" in __import__("sys").argv else ""); os.makedirs(FR, exist_ok=True)
import sys
STORY = "story" in sys.argv
W, Hh, C, FPS = (1080, 1920, 270, 30) if STORY else (1080, 1350, 270, 30); P = "penteadeiras-coutinho"
ROWS = 7 if STORY else 5; OY = (Hh - ROWS * C) // 2
CAFE, CHOC, CARA, BRONZE, BEGE, CREME, PAPEL = (43,33,24), (89,64,43), (137,97,58), (181,139,86), (216,185,138), (243,232,211), (251,246,238)
random.seed(11)
def sq(p, s=C, fy=.45):
    im = Image.open(p).convert("RGB"); k = min(im.size); x = (im.width - k)//2; y = int((im.height - k) * fy)
    return im.crop((x, y, x+k, y+k)).resize((s, s), Image.LANCZOS)
def mark(n, bg, w):
    t = Image.new("RGB", (C, C), bg); im = Image.open(f"{MAR}/{P}-{n}.png").convert("RGBA")
    im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS); t.paste(im, ((C-im.width)//2, (C-im.height)//2), im); return t
F = ImageFont.truetype(f"{FON}/Jost.ttf", 13)
def swatch(c, txt):
    t = Image.new("RGB", (C, C), c); d = ImageDraw.Draw(t); s = " ".join("#%02X%02X%02X" % c)
    d.text((22, C - 36), s, font=F, fill=txt); return t
tiles = {"foto": [], "marca": [], "cor": []}
for p in sorted(glob.glob(f"{R}/mockups-foto/*.jpg")):
    if "faixa-tijolo" not in p: tiles["foto"].append(sq(p))
for n in ["e2-cartoes-leque", "e5-copo", "e6-caixa", "e7-cartoes", "e8-celular"]:
    tiles["foto"].append(sq(f"{R}/mockups-estudio/slides/{n}.jpg", fy=.5))
for n, bg, w in [("logo-metalica", CREME, 200), ("logo-creme", CAFE, 200), ("logo-cafe", BEGE, 200), ("logo-metalica-clara", CHOC, 200),
                 ("logo-bronze", PAPEL, 200), ("logo-creme", BRONZE, 200), ("logo-cafe", PAPEL, 200), ("logo-bege-dourado", CAFE, 200),
                 ("monograma-metalico", CREME, 150), ("monograma-metalico-claro", CAFE, 150), ("monograma-cafe", BEGE, 140), ("monograma-creme", CARA, 140),
                 ("monograma-bronze", PAPEL, 140), ("monograma-bege-dourado", CHOC, 140), ("selo-circular-cafe", PAPEL, 200), ("selo-circular-creme", CARA, 200),
                 ("selo-circular-chocolate", CREME, 200), ("logo-redonda-bronze", CREME, 190), ("logo-redonda-creme", CHOC, 190), ("logo-redonda-cafe", BEGE, 190),
                 ("selo-bronze", CAFE, 190), ("selo-cafe", CREME, 190), ("avatar-bronze", PAPEL, 190), ("avatar-cafe", BEGE, 190)]:
    if os.path.exists(f"{MAR}/{P}-{n}.png"): tiles["marca"].append(mark(n, bg, w))
for p in sorted(glob.glob(f"{MAR}/{P}-padrao-*.png")): tiles["marca"].append(sq(p))
for c, t in [(CREME, CARA), (BEGE, CHOC), (BRONZE, CREME), (CARA, CREME), (CHOC, BEGE), (CAFE, BRONZE)]: tiles["cor"].append(swatch(c, t))
allt = tiles["foto"] + tiles["marca"] + tiles["cor"]; kind = ["foto"]*len(tiles["foto"]) + ["marca"]*len(tiles["marca"]) + ["cor"]*len(tiles["cor"])
print("peças:", {k: len(v) for k, v in tiles.items()})
F2 = ImageFont.truetype(f"{FON}/Jost.ttf", 14); F3 = ImageFont.truetype(f"{FON}/Jost.ttf", 30)
def texto(lines, font, col=CAFE, bg=PAPEL, spaced=False):
    t = Image.new("RGB", (C, C), bg); d = ImageDraw.Draw(t)
    if spaced:
        s_ = " ".join(lines); bw = d.textlength(s_, font=font); d.text(((C-bw)/2, C/2 - 9), s_, font=font, fill=col)
    else: d.multiline_text((34, C/2 - 38), lines, font=font, fill=col, spacing=6)
    return t
FIX = {(1, 0): texto("Penteadeiras\nCoutinho", F3), (2, 1): mark("logo-metalica", CREME, 200), (0, 2): mark("monograma-metalico-claro", CAFE, 150),
       (3, 2): texto("IDENTIDADE VISUAL", F2, spaced=True), (1, 3): mark("selo-circular-cafe", PAPEL, 200), (2, 4): texto("NYDE CREATIVE", F2, (150, 140, 128), spaced=True)}
if ROWS == 7: FIX.update({(3, 5): mark("logo-creme", CAFE, 200), (0, 6): mark("monograma-cafe", BEGE, 140)})
cells = [(x, y) for y in range(ROWS) for x in range(4) if (x, y) not in FIX]
_fx = {t.tobytes() for t in FIX.values()}  # o que está fixo não aparece de novo nos quadros que trocam
_keep = [i for i, t in enumerate(allt) if t.tobytes() not in _fx]; allt = [allt[i] for i in _keep]; kind = [kind[i] for i in _keep]
def layout(prev=None):
    """um quadro por célula, sem repetir na tela e sem repetir o que estava na mesma célula"""
    for _ in range(200):
        pick = random.sample(range(len(allt)), len(cells))
        if prev and any(a == b for a, b in zip(pick, prev)): continue
        # equilíbrio: cerca de metade fotos, resto marca e cor
        nf = sum(kind[i] == "foto" for i in pick)
        if len(cells)*.4 <= nf <= len(cells)*.65 and sum(kind[i] == "cor" for i in pick) <= 4: return pick
    return pick
beats = [0.0]; t = 0.0
for g in [0.45]*3 + [0.32]*4 + [0.22]*8 + [0.15]*10 + [0.32] + [0.38]*4: t += g; beats.append(round(t, 3))
END = beats[-1] + 1.7; strong = set(beats[-4:])
order = [layout()]
for k in range(1, len(beats)):
    new = layout(order[-1])
    if beats[k] not in strong:
        keep = set(random.sample(range(len(cells)), len(cells) // 2))
        new = [order[-1][i] if i in keep else new[i] for i in range(len(cells))]
        if len(set(new)) < len(new): new = layout(order[-1])
    order.append(new)
N = int(END * FPS)
for f in range(N):
    tt = f / FPS; b = max(i for i, x in enumerate(beats) if x <= tt + 1e-6)
    im = Image.new("RGB", (W, Hh), PAPEL)
    for ci, (cx, cy) in enumerate(cells): im.paste(allt[order[b][ci]], (cx*C, OY + cy*C))
    for (cx, cy), tile in FIX.items(): im.paste(tile, (cx*C, OY + cy*C))
    im.save(f"{FR}/{f:04d}.png")
sr = 44100; audio = np.zeros(int(END * sr) + sr)
def tchum(t0, amp):
    n = int(.32 * sr); x = np.arange(n) / sr
    fr = 55 + 140 * np.exp(-x * 28); ph = 2*np.pi*np.cumsum(fr)/sr
    body = np.sin(ph) * np.exp(-x * 11)
    click = np.random.default_rng(int(t0*1000)).normal(0, 1, n) * np.exp(-x * 260) * .35
    air = np.sin(2*np.pi*2400*x) * np.exp(-x * 90) * .08
    s = int(t0 * sr); audio[s:s+n] += amp * (body + click + air)
for x in beats: tchum(x, 1.0 if x in strong else .45)
rv = np.zeros_like(audio)
for d, g in [(.05, .25), (.11, .15), (.19, .08)]: k = int(d*sr); rv[k:] += audio[:-k] * g
audio = audio + rv; audio = audio / np.max(np.abs(audio)) * .85
fade = int(.4 * sr); audio[-fade:] *= np.linspace(1, 0, fade)
with wave.open(f"{OUT}/som.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((audio * 32767).astype("<i2").tobytes())
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", f"{FR}/%04d.png", "-i", f"{OUT}/som.wav",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                f"{OUT}/penteadeiras-coutinho-capa-grade" + ("-story" if STORY else "") + ".mp4"], check=True)
print("ok", N, "frames", END, "s,", len(beats), "trocas")
