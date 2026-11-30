import cv2,numpy as np
from PIL import Image
import mockups as M  # reaproveita funções (roda os mockups de novo, rápido)
p=M.load('4284283')
hsv=cv2.cvtColor(p.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(float)
tq=((hsv[...,0]>75)&(hsv[...,0]<105)&(hsv[...,1]>40)).astype(np.float32)
tq=cv2.GaussianBlur(cv2.morphologyEx(tq,cv2.MORPH_CLOSE,np.ones((7,7))),(5,5),0)
g0=p.mean(2);tex=(g0/np.percentile(g0[tq>.5],60))**1.6
TER=M.rgb('AD6237');p=p*(1-tq[...,None])+(TER*.9*np.clip(tex,.6,1.25)[...,None])*tq[...,None]
a=np.array(Image.open('../folha/out/oasis-prata-folha-cacau.png').convert('RGBA')).astype(float)/255
card=[(348,1266),(982,1546),(978,1970),(362,1690)]
q=M.fit(a,card,.66,.48);d=M.warp(a,q,p.shape);al=d[...,3:4]*.95
p=p*(1-al)+p*d[...,:3]*al
M.save(p,'caixa-folha',(0,200,1600,2200))
