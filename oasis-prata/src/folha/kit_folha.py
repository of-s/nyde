"""Kit da identidade original (folha de palmeira) enviada pela Milena."""
from PIL import Image, ImageOps, ImageFilter
import numpy as np, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K='../out/kit/oasis-prata-'; O='out/'; os.makedirs(O,exist_ok=True)
leaf=Image.open('../original/lg0-0-23.png').convert('RGBA'); leaf=leaf.crop(leaf.getbbox())
def logo(color):
    a=Image.open(K+'logo-preto.png').convert('RGBA'); a=a.crop(a.getbbox())
    al=a.split()[3]; c=Image.new('RGBA',a.size,color); c.putalpha(al); return c
def folha(color, rot=-30, lw=0.66, dx=0.53, dy=-0.50, shadow=True):
    L=logo(color); W,H=L.size
    lf=leaf if shadow else leaf
    f=lf.rotate(rot,expand=True,resample=Image.BICUBIC); f=f.crop(f.getbbox())
    fw=int(W*lw); f=f.resize((fw,int(f.height*fw/f.width)),Image.LANCZOS)
    x=int(W*dx-fw/2); y=int(H*dy*1.0)
    top=min(0,y); cw=W; ch=H-top
    can=Image.new('RGBA',(cw,ch),(0,0,0,0))
    can.alpha_composite(f,(x,y-top)); can.alpha_composite(L,(0,-top))
    pad=int(W*.06); out=Image.new('RGBA',(cw+2*pad,ch+2*pad),(0,0,0,0)); out.alpha_composite(can,(pad,pad))
    return out
for nm,col in [('preto',(20,20,20,255)),('cacau',(52,36,29,255)),('branco',(255,255,255,255)),('oliva',(134,134,104,255))]:
    im=folha(col); im.save(O+f'oasis-prata-folha-{nm}.png'); print(nm,im.size)
leaf.save(O+'oasis-prata-folha-so.png')
# prévia
bg=Image.new('RGB',(2400,1000),(225,218,214)); a=Image.open(O+'oasis-prata-folha-cacau.png'); a.thumbnail((1100,900)); bg.paste(a,(40,40),a)
b=Image.new('RGB',(1200,1000),(20,20,20)); w=Image.open(O+'oasis-prata-folha-branco.png'); w.thumbnail((1100,900)); b.paste(w,(40,40),w); bg.paste(b,(1200,0))
bg.resize((1200,500)).save('/tmp/claude-0/-home-user/22b3211f-fcdb-5312-99d5-9ca132419268/scratchpad/folha.jpg')
