import json,sys,numpy as np
sys.path.insert(0,'.');import sound as S
SR=S.SR;rng=np.random.default_rng(11)
def rip(d=.6):
    n=int(d*SR);t=np.arange(n)/SR;x=rng.standard_normal(n);y=S.band(x,700,7000)
    cr=np.zeros(n);k=0
    while k<n:
        L=int(SR*(.002+rng.random()*.008));cr[k:k+L]=rng.standard_normal(min(L,n-k))*(.5+rng.random());k+=L+int(SR*rng.random()*.012)
    y=y*.4+S.band(cr,1500,9000)*.9;env=np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08);return .7*y*env/np.abs(y).max()
def slap():
    n=int(.5*SR);t=np.arange(n)/SR;th=np.sin(2*np.pi*(90*np.exp(-t*20)+60)*t)*np.exp(-t*18);x=S.band(rng.standard_normal(n),400,6000)*np.exp(-t*30)
    return .9*(th*.8+x*.6)/1.2
def tap():return S.click(.5)
def peel(d=2.2):
    n=int(d*SR);t=np.arange(n)/SR;y=S.band(rng.standard_normal(n),2500,9000)*(.5+.5*np.sin(2*np.pi*7*t)**2)
    return .35*y*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.3)/np.abs(y).max()
def chime():
    n=int(2.4*SR);t=np.arange(n)/SR;y=sum(np.sin(2*np.pi*f*t)*np.exp(-t*(1.6+i*.5))*a for i,(f,a) in enumerate([(1318.5,.5),(1975.5,.35),(2637,.25),(3951,.12)]))
    return .55*y
def pop():
    n=int(.25*SR);t=np.arange(n)/SR;return .5*np.sin(2*np.pi*(700-1600*t)*t)*np.exp(-t*25)
def typing(d):
    n=int(d*SR);y=np.zeros(n);k=0
    while k<n-2000:
        c=S.click(.22+rng.random()*.1);y[k:k+len(c)]+=c[:max(0,min(len(c),n-k))];k+=int(SR*(.07+rng.random()*.05))
    return y
def bed(T):
    n=int(T*SR);t=np.arange(n)/SR;y=np.zeros(n)
    ch=[[220,277.2,329.6],[196,246.9,293.7],[174.6,220,261.6],[196,246.9,293.7]]
    seg=T/4
    for i,c in enumerate(ch):
        s=int(i*seg*SR);e=int((i+1)*seg*SR)+int(.5*SR);e=min(e,n);tt=np.arange(e-s)/SR
        y[s:e]+=sum(np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*2*f*tt) for f in c)/len(c)*np.minimum(1,tt/.6)*np.minimum(1,(e-s)/SR-tt)
    beat=np.zeros(n);bp=60/96
    for b in np.arange(.5,T-1,bp):
        k=int(b*SR);c=S.click(.18);beat[k:k+len(c)]+=c[:max(0,min(len(c),n-k))]
        if int(b/bp)%2==0:
            L=int(.25*SR);tt=np.arange(min(L,n-k))/SR;beat[k:k+len(tt)]+=np.sin(2*np.pi*(70*np.exp(-tt*12)+40)*tt)*np.exp(-tt*14)*.35
    return .16*y+beat
DT={'1':(697,1209),'2':(697,1336),'3':(697,1477),'4':(770,1209),'5':(770,1336),'6':(770,1477),'7':(852,1209),'8':(852,1336),'9':(852,1477),'*':(941,1209),'0':(941,1336),'#':(941,1477)}
def dtmf(k):
    if k=='call':
        n=int(.09*SR);t=np.arange(n)/SR;return .3*np.sin(2*np.pi*1200*t)*np.exp(-t*40)
    f1,f2=DT[k];n=int(.16*SR);t=np.arange(n)/SR;e=np.minimum(1,t/.005)*np.minimum(1,(.16-t)/.02);return .32*(np.sin(2*np.pi*f1*t)+np.sin(2*np.pi*f2*t))*e
def ring():
    n=int(1.25*SR);t=np.arange(n)/SR;e=np.minimum(1,t/.02)*np.minimum(1,(1.25-t)/.05);return .28*np.sin(2*np.pi*425*t)*e
name=sys.argv[1];m=json.load(open(f'out/rv/{name}.json'));T=m['dur']
F={'dtmf':lambda a:dtmf(a[0]),'ring':lambda a:ring(),'tick':lambda a:S.click(.4),'rip':lambda a:rip(a[0] if a else .6),'slap':lambda a:slap(),'tap':lambda a:tap(),'peel':lambda a:peel(a[0]),'chime':lambda a:chime(),'pop':lambda a:pop(),'whoosh':lambda a:S.swoosh(.5,amp=.45),'type':lambda a:typing(a[0])}
ev=([(0,bed(T)*.35)] if name=='discagem' else [(0,bed(T))])+[(e[1],F[e[0]](e[2:])) for e in m['ev']]
y=S.mix(T,ev);y*=np.minimum(1,(T-np.arange(len(y))/SR)/.8);S.write(f'out/rv/{name}.wav',y)
