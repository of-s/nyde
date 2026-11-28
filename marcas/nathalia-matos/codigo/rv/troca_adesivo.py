import cv2,numpy as np,sys,os,glob
F=sorted(glob.glob('st/f/*.jpg'));END=int(13.0*30)
st=cv2.imread('out/kit/nathalia-matos-logo-redonda-grafite.png',cv2.IMREAD_UNCHANGED);S=st.shape[0]
stc=st[:,:,:3].astype(np.float32);sta=(st[:,:,3]/255.).astype(np.float32)
# brilho de adesivo (vinil): leve gradiente
g=np.linspace(1.12,.9,S,dtype=np.float32)[:,None]*np.ones((1,S),np.float32)
# template do ícone do Instagram (marca d'água)
def wmask(r0,r1,box):
  x0,y0,x1,y1=box;mn=None
  for k in range(r0,r1,4):
    g=cv2.cvtColor(cv2.imread(F[k]),cv2.COLOR_BGR2GRAY)[y0:y1,x0:x1];mn=g if mn is None else np.minimum(mn,g)
  m=np.zeros((1280,720),np.uint8);m[y0:y1,x0:x1]=((mn>150)*255).astype(np.uint8);return cv2.dilate(m,np.ones((5,5),np.uint8))
WA=wmask(24,262,(540,300,700,420));WB=wmask(285,388,(0,680,220,800))
cv2.rectangle(WA,(616,318),(669,370),255,-1);cv2.rectangle(WB,(50,697),(103,749),255,-1);cv2.imwrite('st/wa.png',WA);cv2.imwrite('st/wb.png',WB)
only=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
os.makedirs('st/o',exist_ok=True);prev=None;pk=-9;prevR=None
for k,fn in enumerate(F[:END]):
  if only and k not in only:continue
  im=cv2.imread(fn);H,W=im.shape[:2];hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
  h,s,v=cv2.split(hsv)
  org=((h<=22)|(h>=172))&(s>190)&(v>110)
  m=org.astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
  cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);best=None
  for c in cs:
    a=cv2.contourArea(c)
    if a<350 or len(c)<8:continue
    hull=cv2.convexHull(c);ha=cv2.contourArea(hull);(x,y),r=cv2.minEnclosingCircle(hull)
    circ=ha/(np.pi*r*r+1e-6);score=min(a,30000)*circ*circ*(1 if prev is None else 1/(1+np.hypot(x-prev[0],y-prev[1])/300))
    if r>165 or r<14:continue
    near=prev is not None and np.hypot(x-prev[0],y-prev[1])<160
    if (circ>.42 or (near and circ>.28 and a>1500)) and (best is None or score>best[0]):best=(score,c,hull,(x,y))
  out=im.copy()
  if best:
    _,c,hull,ctr=best;prev=ctr;pk=k;prevR=cv2.minEnclosingCircle(hull)[1]
    if len(hull)>=5:
      (ex,ey),(MA,ma),ang=cv2.fitEllipse(hull)
    else:(ex,ey),r=cv2.minEnclosingCircle(hull);MA=ma=2*r;ang=0
    (cx_,cy_),rr=cv2.minEnclosingCircle(hull)
    if max(MA,ma)<2*rr*.9:MA=ma=2*rr;ex,ey=cx_,cy_;ang=0
    MA*=1.05;ma*=1.05
    # mapeia o adesivo (círculo) para a elipse
    th=np.deg2rad(ang);ca,sa=np.cos(th),np.sin(th)
    Rm=np.array([[ca,-sa],[sa,ca]],np.float32);A=(Rm@np.diag([MA/S,ma/S]).astype(np.float32)@Rm.T).astype(np.float32);t=np.array([ex,ey])-A@np.array([S/2,S/2])
    M=np.hstack([A,t[:,None]]).astype(np.float32)
    wc=cv2.warpAffine(stc*g[:,:,None],M,(W,H),flags=cv2.INTER_AREA);wa=cv2.warpAffine(sta,M,(W,H),flags=cv2.INTER_LINEAR)
    ell=np.zeros((H,W),np.uint8);cv2.ellipse(ell,((ex,ey),(MA,ma),ang),255,-1)
    white=(s<70)&(v>170)
    org2=((h<=25)|(h>=168))&(s>95)&(v>90)
    keep=(org2|white)&(ell>0)
    km=cv2.morphologyEx(keep.astype(np.uint8)*255,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    km=cv2.GaussianBlur(km,(5,5),0).astype(np.float32)/255.
    # luz local a partir do laranja original
    vv=v.astype(np.float32);mv=vv[org&(ell>0)].mean() if (org&(ell>0)).sum()>20 else 200
    light=np.clip(cv2.GaussianBlur(vv,(31,31),0)/mv,.55,1.2)
    al=(wa*km)[:,:,None]
    comp=wc*light[:,:,None]
    out=(out.astype(np.float32)*(1-al)+comp*al).clip(0,255).astype(np.uint8)
    big=np.zeros((H,W),np.uint8);cv2.ellipse(big,((ex,ey),(MA*1.25,ma*1.25),ang),255,-1)
    hs2=cv2.cvtColor(out,cv2.COLOR_BGR2HSV);left=(((hs2[:,:,0]<=22)|(hs2[:,:,0]>=172))&(hs2[:,:,1]>140)&(hs2[:,:,2]>110)&(big>0)).astype(np.uint8)*255
    if left.sum()>0:
      left=cv2.dilate(left,np.ones((3,3),np.uint8));d=out.copy();d[left>0]=(45,42,42);lb=cv2.GaussianBlur(left,(3,3),0).astype(np.float32)[:,:,None]/255;out=(out*(1-lb)+d*lb).astype(np.uint8)
  hs3=cv2.cvtColor(out,cv2.COLOR_BGR2HSV);H3,S3,V3=cv2.split(hs3)
  rest=(((H3<=22)|(H3>=172))&(S3>185)&(V3>90)).astype(np.uint8)*255
  rest=cv2.morphologyEx(rest,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
  n_,lab,stt,_=cv2.connectedComponentsWithStats(rest)
  fill=np.zeros_like(rest)
  for i in range(1,n_):
    if stt[i,4]<250:continue
    comp=(lab==i).astype(np.uint8)*255;cs2,_=cv2.findContours(comp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);hl=cv2.convexHull(cs2[0]);hm=np.zeros_like(rest);cv2.drawContours(hm,[hl],-1,255,-1)
    fill|=comp|(((S3<70)&(V3>165)).astype(np.uint8)*255&hm)
  if fill.any():
    fill=cv2.dilate(fill,np.ones((3,3),np.uint8));vv3=V3.astype(np.float32)
    dk=np.stack([28+.16*vv3,27+.15*vv3,27+.15*vv3],-1)
    fb=cv2.GaussianBlur(fill,(3,3),0).astype(np.float32)[:,:,None]/255
    out=(out*(1-fb)+dk*fb).clip(0,255).astype(np.uint8)
  wm=WA if 9<=k<268 else (WB if k>=272 else None)
  if wm is not None:out=cv2.inpaint(out,wm,6,cv2.INPAINT_TELEA)
  cv2.imwrite(f'st/o/{k:04d}.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,95])
print('ok')
