import numpy as np,sys
sys.path.insert(0,'.');import sound as S
SR=S.SR;T=16.5
def shimmer(d=2.2):
    n=int(d*SR);t=np.arange(n)/SR;rng=np.random.default_rng(5);y=np.zeros(n)
    for k in range(46):
        s=int(rng.random()*n*.8);fr=2400+rng.random()*4200;tt=np.arange(n-s)/SR;y[s:]+=np.sin(2*np.pi*fr*tt)*np.exp(-tt*8)*.12
    return y*np.minimum(1,t/.15)
def pad(d,fs,amp=.12):
    n=int(d*SR);t=np.arange(n)/SR;y=sum(np.sin(2*np.pi*f*t)*(1+.3*np.sin(2*np.pi*.2*t+i)) for i,f in enumerate(fs))/len(fs)
    return amp*y*np.minimum(1,t/1.5)*np.minimum(1,(d-t)/1.5)
ev=[(0,pad(4.6,[220,277.2,329.6],.10)),(2.9,S.riser(1.6,.35)),(4.5,S.impact(.55,2.4)),(4.5,shimmer()),(4.5,pad(9.6,[196,246.9,293.7,392],.13)),(13.8,S.swoosh(.5,amp=.45)),(14.1,shimmer(1.6)),(14.0,pad(2.5,[261.6,329.6,392],.10))]
y=S.mix(T,ev);y*=np.minimum(1,(T-np.arange(len(y))/SR)/.8);S.write('out/abrir/som.wav',y)
