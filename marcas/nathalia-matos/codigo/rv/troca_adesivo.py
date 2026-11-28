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
rs=np.random.default_rng(1)
def ransac(pts,rmin,rmax):
  P=pts.reshape(-1,2).astype(np.float32);n=len(P);best=None
  if n<20:return None
  for _ in range(300):
    a,b,c=P[rs.choice(n,3,replace=False)]
    d=2*(a[0]*(b[1]-c[1])+b[0]*(c[1]-a[1])+c[0]*(a[1]-b[1]))
    if abs(d)<1e-3:continue
    ux=((a@a)*(b[1]-c[1])+(b@b)*(c[1]-a[1])+(c@c)*(a[1]-b[1]))/d;uy=((a@a)*(c[0]-b[0])+(b@b)*(a[0]-c[0])+(c@c)*(b[0]-a[0]))/d
    r=np.hypot(a[0]-ux,a[1]-uy)
    if r<rmin or r>rmax:continue
    inl=np.abs(np.hypot(P[:,0]-ux,P[:,1]-uy)-r)<2.5;sc=inl.sum()
    if best is None or sc>best[0]:best=(sc,ux,uy,r,inl)
  if best is None:return None
  sc,ux,uy,r,inl=best
  if sc<max(25,.3*n) or sc<2*np.pi*r*.28:return None
  Q=P[inl];A=np.c_[2*Q,np.ones(len(Q))];bb=(Q**2).sum(1);x=np.linalg.lstsq(A,bb,rcond=None)[0];rr=np.sqrt(x[2]+x[0]**2+x[1]**2)
  return (x[0],x[1],rr,sc/(2*np.pi*rr))
only=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
os.makedirs('st/o',exist_ok=True);prev=None;pk=-9;prevR=None;sm=None
for k,fn in enumerate(F[:END]):
  if only and k not in only:continue
  im=cv2.imread(fn);H,W=im.shape[:2];hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
  h,s,v=cv2.split(hsv)
  org=((h<=22)|(h>=172))&(s>190)&(v>110)
  m=org.astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
  cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);best=None
  maxA=max([cv2.contourArea(c) for c in cs],default=0)
  for c in cs:
    a=cv2.contourArea(c)
    if a<350 or len(c)<8:continue
    if maxA>5000 and a<.25*maxA:continue
    hull=cv2.convexHull(c);ha=cv2.contourArea(hull);(x,y),r=cv2.minEnclosingCircle(hull)
    circ=ha/(np.pi*r*r+1e-6);score=min(a,30000)*circ*circ*(1 if prev is None else 1/(1+np.hypot(x-prev[0],y-prev[1])/300))
    if r>165 or r<14:continue
    near=prev is not None and np.hypot(x-prev[0],y-prev[1])<160
    ef=0
    if len(hull)>=5:
      (_e,(_M,_m),_)=cv2.fitEllipse(hull);ef=a/(np.pi*_M*_m/4+1e-6);asp=max(_M,_m)/max(1,min(_M,_m))
      if ef>.82 and asp<3.2 and a>1200:score=max(score,min(a,30000)*.6*(1 if prev is None else 1/(1+np.hypot(x-prev[0],y-prev[1])/300)))
    if (circ>.42 or (near and circ>.28 and a>1500) or (ef>.82 and a>1200)) and (best is None or score>best[0]):best=(score,c,hull,(x,y))
  out=im.copy()
  if best:
    _,c,hull,ctr=best;prev=ctr;pk=k;prevR=cv2.minEnclosingCircle(hull)[1]
    circ_h=cv2.contourArea(hull)/(np.pi*cv2.minEnclosingCircle(hull)[1]**2+1e-6)
    rc=ransac(c,14,170) if circ_h<.86 else None
    if rc is not None and rc[3]>.3:
      ex,ey,rr0,_=rc;MA=ma=2*rr0;ang=0
      if 'sm' in dir() and sm is not None and pk==k and abs(sm[0]-ex)<25 and abs(sm[1]-ey)<25 and abs(sm[2]-rr0)<12:ex,ey,rr0=[.5*a_+.5*b_ for a_,b_ in zip(sm,(ex,ey,rr0))];MA=ma=2*rr0
      sm=(ex,ey,rr0)
    elif len(hull)>=5:
      pts=c.reshape(-1,2);M_=cv2.moments(c);cx0,cy0=M_['m10']/max(M_['m00'],1),M_['m01']/max(M_['m00'],1)
      d=pts-np.array([cx0,cy0]);nrm=d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-6);q=(pts+nrm*6).astype(int);q[:,0]=q[:,0].clip(0,W-1);q[:,1]=q[:,1].clip(0,H-1)
      hh,ss_,vv_=h[q[:,1],q[:,0]],s[q[:,1],q[:,0]],v[q[:,1],q[:,0]]
      skin=((hh<=25)|(hh>=170))&(ss_>35)&(ss_<185)&(vv_>70);dark=vv_<60
      good=pts[~(skin|dark)]
      src=good if len(good)>=12 else hull.reshape(-1,2)
      (ex,ey),(MA,ma),ang=cv2.fitEllipse(src.reshape(-1,1,2).astype(np.int32))
      (hx,hy),hr=cv2.minEnclosingCircle(hull)
      if max(MA,ma)>hr*3.2 or min(MA,ma)<hr*.5:(ex,ey),(MA,ma),ang=cv2.fitEllipse(hull)
      sm=((ex,ey,(MA+ma)/4))
    else:(ex,ey),r=cv2.minEnclosingCircle(hull);MA=ma=2*r;ang=0
    (cx_,cy_),rr=cv2.minEnclosingCircle(hull)
    if rc is None and max(MA,ma)<2*rr*.9:MA=ma=2*rr;ex,ey=cx_,cy_;ang=0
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
