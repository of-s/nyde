import json,numpy as np,subprocess,sys
sys.path.insert(0,'.');import sound as S
m=json.load(open('out/k_events.json'));END=m['END'];ev=[]
def bounce():
    n=int(.18*S.SR);t=np.arange(n)/S.SR;f=420*np.exp(-t*9)+160;y=np.sin(2*np.pi*np.cumsum(f)/S.SR)*np.exp(-t*22);return .6*y+S.click(.25)[:n].tolist()+[0]*0 if False else .6*y
def lamp():
    c=S.click(.6);n=int(1.6*S.SR);t=np.arange(n)/S.SR;hum=(np.sin(2*np.pi*120*t)*.06+np.sin(2*np.pi*240*t)*.03)*np.minimum(1,t/.2)*np.exp(-t*1.2);y=hum.copy();y[:len(c)]+=c;return y
def shimmer(d=1.8):
    n=int(d*S.SR);t=np.arange(n)/S.SR;rng=np.random.default_rng(3);y=np.zeros(n)
    for k in range(40):
        s=int(rng.random()*n*.85);fr=2500+rng.random()*4000;m=n-s;tt=np.arange(m)/S.SR;y[s:]+=np.sin(2*np.pi*fr*tt)*np.exp(-tt*9)*.12
    return y*np.minimum(1,t/.3)
for k,t in m['EVENTS']:
    if k=='bounce':ev.append((t,bounce()))
    elif k=='swing':ev.append((t-.35,S.swoosh(.7,lo=(200,600),hi=(600,1800),amp=.35)))
    elif k=='fan':ev.append((t,S.swoosh(.8,lo=(150,500),hi=(800,3000),amp=.5)))
    elif k=='lamp':ev.append((t,lamp()))
    elif k=='cut':ev.append((t-.04,S.swoosh(.26,amp=.5)));ev.append((t,S.click(.3)))
    elif k=='particles':ev.append((t,shimmer()))
    elif k=='riser':ev.append((t,S.riser(1.3,.4)))
    elif k=='impact':ev.append((t,S.impact()))
y=S.mix(END,ev);n=int(.7*S.SR);y[-n:]*=np.linspace(1,0,n);S.write('out/_k.wav',y)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','out/_k.mp4','-i','out/_k.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','out/reels-identidade/nathalia-matos-reels-manifesto.mp4'],check=True);print('ok')
