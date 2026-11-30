"""Mockups com foto real (Pexels) para o case da Oásis no perfil da NYDE."""
import cv2, numpy as np
from PIL import Image
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
KIT='../out/kit/oasis-prata-'; ST='stock/px-'; OUT='mk/'
MUSGO=np.array([58,90,86])[::-1][::-1]  # placeholder
def rgb(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
MUS=rgb('565A3A'); PRE=rgb('2A2A28'); OSS=rgb('F4F2ED')
def art(name, pad=0.0):
    a=np.array(Image.open(KIT+name+'.png').convert('RGBA')).astype(float)/255
    ys,xs=np.where(a[...,3]>0.02); a=a[ys.min():ys.max()+1, xs.min():xs.max()+1]
    if pad:
        p=int(a.shape[1]*pad); a=np.pad(a,((p,p),(p,p),(0,0)))
    return a
def warp(a, quad, shape):
    h,w=a.shape[:2]; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad))
    return cv2.warpPerspective(a.astype(np.float32),M,(shape[1],shape[0]),flags=cv2.INTER_AREA if w>2000 else cv2.INTER_LINEAR,borderValue=(0,0,0,0))
def fit(a, box_quad, frac=0.7, cy=0.5):
    """quad do desenho centrado num quad maior (frac da largura)."""
    q=np.float32(box_quad); h,w=a.shape[:2]
    def P(u,v):  # bilinear no quad
        top=q[0]+(q[1]-q[0])*u; bot=q[3]+(q[2]-q[3])*u; return top+(bot-top)*v
    qw=np.linalg.norm(q[1]-q[0]); qh=np.linalg.norm(q[3]-q[0])
    uw=frac; vh=uw*qw*h/w/qh; v0=cy-vh/2; u0=(1-uw)/2
    return [P(u0,v0),P(u0+uw,v0),P(u0+uw,v0+vh),P(u0,v0+vh)]
def ink(photo, a, quad, color, strength=.9):
    d=warp(a,quad,photo.shape); al=d[...,3:4]*strength
    tint=color/255
    return photo*(1-al)+photo*tint*al
def load(id): return cv2.cvtColor(cv2.imread(ST+id+'.jpg'),cv2.COLOR_BGR2RGB).astype(float)
def save(p, name, crop=None):
    im=Image.fromarray(np.clip(p,0,255).astype(np.uint8))
    if crop: im=im.crop(crop)
    im.save(OUT+name+'.jpg',quality=92); print(name, im.size)
def recolor(p, mask, color, keep=1.0):
    """troca a cor mantendo a luz (luminância relativa)"""
    g=p.mean(2,keepdims=True); ref=np.percentile(g[mask>.5],80) if (mask>.5).any() else 200
    sh=np.clip(g/ref,0,1.3)
    m=mask[...,None]; return p*(1-m)+ (color*sh)*m
def logo_mask(): return art('logo-preto')

# 1. VELA (rótulo)
p=load('6311870'); lab=[(554,1352),(902,1352),(898,1686),(554,1678)]
lg=art('logo-preto'); q=fit(lg,lab,.72,.42); p=ink(p,lg,q,PRE)
tag=art('letra-a-preto') if False else None
save(p,'vela',(0,400,1600,2400))

# 2. LIVRO verde mata com logo em baixo relevo
p=load('6373289'); H,W=p.shape[:2]
cov=np.zeros((H,W),np.float32); cv2.fillConvexPoly(cov,np.int32([(700,220),(1178,220),(1184,928),(700,930)]),1); cov=cv2.GaussianBlur(cov,(5,5),0)
g=p.mean(2); tex=g/np.percentile(g[cov>.5],60)
lin=(MUS*1.05)*np.clip(tex,0.75,1.2)[...,None]
p=p*(1-cov[...,None])+lin*cov[...,None]
# relevo
lg=art('logo-preto'); face=[(720,222),(1175,222),(1182,926),(720,928)]; q=fit(lg,face,.6,.42)
al=warp(lg,q,p.shape)[...,3]
bl=cv2.GaussianBlur(al,(0,0),2.2)
gx=cv2.Sobel(bl,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(bl,cv2.CV_32F,0,1,ksize=3)
shade=-(gx*0.7+gy*0.7)*0.9  # luz de cima-esquerda
emb=1+np.clip(shade,-0.35,0.35)[...,None]-al[...,None]*0.07
p=p*emb
save(p,'livro',(380,0,1280,1067)) if False else save(p,'livro',(347,0,1600-347,1067))

# 3. SACOLA na mão
p=load('8166433')
hsv=cv2.cvtColor(p.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(float)
blue=((hsv[...,0]>95)&(hsv[...,0]<130)&(hsv[...,1]>80)).astype(np.float32)
blue=cv2.GaussianBlur(cv2.dilate(blue,np.ones((3,3))),(5,5),0)
p=recolor(p,blue,rgb('C9A79A'))  # unha nude
mug=np.zeros(p.shape[:2],np.float32); cv2.rectangle(mug,(735,1375),(1135,1735),1,-1)
pink=((hsv[...,0]<25)|(hsv[...,0]>150))&(hsv[...,1]>6)&(hsv[...,2]>110)
mug*=1

mug=(mug*pink).astype(np.float32);mug=cv2.morphologyEx(mug,cv2.MORPH_CLOSE,np.ones((15,15)));mug=cv2.GaussianBlur(mug,(7,7),0)
p=recolor(p,mug,rgb('B7BCA2'))
face=[(775,697),(1393,668),(1395,1262),(760,1250)]
lg=art('logo-preto'); q=fit(lg,face,.62,.62); p=ink(p,lg,q,PRE,.95)
box=[(420,1345),(683,1345),(683,1625),(420,1625)]
mo=art('monograma-preto'); q=fit(mo,box,.3,.5); p=ink(p,mo,q,MUS,.9)
save(p,'sacola',(0,0,1600,2000))

# 4. ECOBAG
p=load('9869067'); H,W=p.shape[:2]
# tira a marquinha "b"
m=np.zeros((H,W),np.uint8); cv2.circle(m,(1051,937),26,255,-1); p=cv2.inpaint(p.astype(np.uint8),m,9,cv2.INPAINT_TELEA).astype(float)
# fundo cinza -> osso quente
bgm=(np.abs(p-p.mean(2,keepdims=True)).max(2)<12)&(p.mean(2)<175)
bag=np.zeros((H,W),np.float32);cv2.fillConvexPoly(bag,np.int32([(500,320),(1115,320),(1120,995),(495,995)]),1);cv2.fillConvexPoly(bag,np.int32([(680,80),(940,80),(940,330),(680,330)]),1)
bgm=cv2.GaussianBlur((bgm*(1-cv2.dilate(bag,np.ones((9,9))))).astype(np.float32),(9,9),0)

face=[(515,340),(1105,335),(1110,985),(508,985)]
lg=art('logo-musgo'); q=fit(lg,face,.64,.5); p=ink(p,lg,q,MUS,.95)
save(p,'ecobag',(381,0,1600-381,1067)) if False else save(p,'ecobag',(373,0,1227,1067))

# 5. CAIXINHA verde mata + cartão
p=load('4284283')
hsv=cv2.cvtColor(p.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(float)
tq=((hsv[...,0]>75)&(hsv[...,0]<105)&(hsv[...,1]>40)).astype(np.float32)
tq=cv2.GaussianBlur(cv2.morphologyEx(tq,cv2.MORPH_CLOSE,np.ones((7,7))),(5,5),0)
g0=p.mean(2);tex=(g0/np.percentile(g0[tq>.5],60))**1.6;p=p*(1-tq[...,None])+(MUS*1.1*np.clip(tex,.55,1.35)[...,None])*tq[...,None]
card=[(348,1266),(982,1546),(978,1970),(362,1690)]
lg=art('logo-preto'); q=fit(lg,card,.62,.5); p=ink(p,lg,q,PRE,.9)
save(p,'caixa',(0,200,1600,2200))

# 6. PAREDE com letreiro (arco)
p=load('6615806'); H,W=p.shape[:2]
lg=art('logo-musgo',pad=.05); w=470; h=int(lg.shape[0]*w/lg.shape[1]); cx,cy=585,960
q=[(cx-w/2,cy-h/2),(cx+w/2,cy-h/2),(cx+w/2,cy+h/2),(cx-w/2,cy+h/2)]
al=warp(lg,q,p.shape)[...,3]
sh=cv2.GaussianBlur(np.roll(np.roll(al,10,0),7,1),(0,0),6)*.45
p=p*(1-sh[...,None])
ext=np.zeros_like(al)
for k in range(1,5): ext=np.maximum(ext,np.roll(np.roll(al,k,0),k//2,1))
light=np.clip(p.mean(2)/np.percentile(p.mean(2)[al>.5],60),.8,1.15)[...,None]
p=p*(1-ext[...,None])+(MUS*.72*light)*ext[...,None]
p=p*(1-al[...,None])+(MUS*light)*al[...,None]
save(p,'parede',(0,330,1600,2330))
