import numpy as np, wave
SR=44100
rng=np.random.default_rng(7)
def band(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);m=((f>=lo)&(f<=hi)).astype(float)
    # soft edges
    m=np.convolve(m,np.hanning(41)/np.hanning(41).sum(),'same');return np.fft.irfft(X*m,len(x))
def env(n,a,d,shape=3):
    t=np.arange(n)/SR;e=np.minimum(1,t/max(a,1e-4))*np.exp(-np.maximum(0,t-a)/max(d,1e-4)*shape/3);return e
def swoosh(dur=.28,lo=(300,900),hi=(1500,5000),amp=.5):
    n=int(dur*SR);x=rng.standard_normal(n);a=band(x,*lo);b=band(x,*hi);k=np.linspace(0,1,n)**1.2
    y=a*(1-k)+b*k;y*=np.sin(np.pi*np.linspace(0,1,n))**1.5;return amp*y/ (np.abs(y).max()+1e-9)
def click(amp=.35):
    n=int(.012*SR);x=rng.standard_normal(n);x=band(x,2500,9000);return amp*x*env(n,.0005,.004)/ (np.abs(x).max()+1e-9)
def riser(dur=1.2,amp=.45):
    n=int(dur*SR);t=np.arange(n)/SR;x=rng.standard_normal(n);parts=8;y=np.zeros(n)
    for i in range(parts):
        s=i*n//parts;e=(i+1)*n//parts;fc=400*2**(i*0.55);y[s:e]=band(x,fc*.6,fc*1.6)[s:e]
    f=180*2**(t/dur*2.2);tone=np.sin(2*np.pi*np.cumsum(f)/SR)*.25
    y=(y/np.abs(y).max()+tone)*(t/dur)**2;return amp*y/np.abs(y).max()
def impact(amp=.95,dur=2.6):
    n=int(dur*SR);t=np.arange(n)/SR;f=55*np.exp(-t*1.2)+38;boom=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.2)
    x=rng.standard_normal(n);hit=band(x,60,1800)*np.exp(-t*18)*.6
    sh=sum(np.sin(2*np.pi*fr*t+p)*np.exp(-t*(2.2+i*.4)) for i,(fr,p) in enumerate([(2637,0),(3520,1),(4699,2),(5274,.5)]))*.06
    y=boom+hit/np.abs(hit).max()*.5+sh;return amp*y/np.abs(y).max()
def mix(total,events):
    out=np.zeros(int(total*SR)+SR)
    for t0,sig in events:
        s=int(t0*SR);e=min(len(out),s+len(sig));out[s:e]+=sig[:e-s]
    out=out[:int(total*SR)];pk=np.abs(out).max();out=out/pk*10**(-1/20);return out
def write(path,y):
    st=np.stack([y,y],1);d=(st*32767).astype('<i2')
    with wave.open(path,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(d.tobytes())
