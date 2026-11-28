"""Trilha própria do Reels (sem direitos autorais): efeitos sincronizados + batida de fundo."""
import json, wave, subprocess, sys
import numpy as np
D = sys.argv[1] if len(sys.argv) > 1 else "."
OUT = sys.argv[2] if len(sys.argv) > 2 else "reels.mp4"
SR = 44100; d = json.load(open(f"{D}/ev.json")); T = d["T"]
a = np.zeros(int((T + 2) * SR)); rng = np.random.default_rng(5)
def lp(x, f0, f1):
    out = np.empty_like(x); y = 0.; fc = np.geomspace(f0, f1, len(x)); k = 1 - np.exp(-2 * np.pi * fc / SR)
    for i in range(len(x)): y += k[i] * (x[i] - y); out[i] = y
    return out
noise = lambda n: rng.standard_normal(n); tt = lambda s: np.arange(int(s * SR)) / SR
S = {}
t = tt(.2); S['bounce'] = .8*np.sin(2*np.pi*(220*np.exp(-t*18)+90)*t)*np.exp(-t*20) + .15*lp(noise(len(t)), 3000, 400)*np.exp(-t*60)
n = int(.35*SR); w = lp(noise(n), 400, 5000); S['swish'] = .45*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0, 1, n))**2
n = int(.45*SR); w = lp(noise(n), 8000, 300); S['whoosh'] = .6*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0, 1, n))**1.5
t = tt(.06); S['click'] = .6*np.sin(2*np.pi*1800*t)*np.exp(-t*120) + .3*noise(len(t))*np.exp(-t*300)
t = tt(.25); S['pop'] = .55*np.sin(2*np.pi*(300+900*(1-np.exp(-t*30)))*t)*np.exp(-t*16) + .25*np.sin(2*np.pi*1760*t)*np.exp(-t*30)
n = int(1.0*SR); w = lp(noise(n), 200, 6000); r = np.linspace(0, 1, n); S['riser'] = .35*w/np.abs(w).max()*r**2 + .1*np.sin(2*np.pi*(110+330*r**2)*np.arange(n)/SR)*r
n = int(.16*SR); w = lp(noise(n), 6000, 700); S['cut'] = .5*w/np.abs(w).max()*np.sin(np.pi*np.linspace(0, 1, n)) + np.pad(.4*np.sin(2*np.pi*2200*tt(.02))*np.exp(-tt(.02)*200), (0, n-int(.02*SR)))
t = tt(1.8); S['impact'] = .95*np.sin(2*np.pi*(48+40*np.exp(-t*18))*t)*np.exp(-t*2.4) + .3*lp(noise(len(t)), 5000, 150)*np.exp(-t*7)
t = tt(.9); S['impact_s'] = .6*np.sin(2*np.pi*(55+50*np.exp(-t*20))*t)*np.exp(-t*5)
t = tt(2.4); S['chime'] = sum(np.sin(2*np.pi*f*t)*np.exp(-t*(2.2+i)) for i, f in enumerate([880, 1318.5, 1760, 2637]))*.12
for tm, k in d["EV"]:
    s = S[k]; st = int(tm*SR) - (int(.12*SR) if k in ('swish', 'whoosh') else int(1.0*SR) if k == 'riser' else 0); st = max(0, st)
    a[st:st+len(s)] += s[:len(a)-st]
# batida grave suave a 112 BPM com hi-hat, da entrada do celular até as partículas
ev = dict((k, tm) for tm, k in d["EV"]); beat = 60/112
start = [tm for tm, k in d["EV"] if k == 'impact_s'][0]; end = [tm for tm, k in d["EV"] if k == 'impact'][0] - .2
kick = (lambda t: .5*np.sin(2*np.pi*(50+70*np.exp(-t*30))*t)*np.exp(-t*9))(tt(.35))
hat = (lambda n: .06*lp(noise(n), 9000, 9000)*np.exp(-np.arange(n)/SR*60))(int(.08*SR))
b = start; i = 0
while b < end:
    st = int(b*SR); a[st:st+len(kick)] += kick if i % 2 == 0 else kick*.6
    h = int((b+beat/2)*SR); a[h:h+len(hat)] += hat; b += beat; i += 1
a = a[:int(T*SR)]; a = a/np.abs(a).max()*.9
fade = int(.6*SR); a[-fade:] *= np.linspace(1, 0, fade)
with wave.open(f"{D}/som.wav", "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((a*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", f"{D}/fr/%04d.jpg", "-i", f"{D}/som.wav",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True)
print("ok", OUT)
