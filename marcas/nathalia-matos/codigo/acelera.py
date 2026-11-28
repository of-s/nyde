import sys,subprocess,numpy as np
from PIL import Image
sys.path.insert(0,'.');import sound as S
v=sys.argv[1];D=f'out/acelera/{v}';FPS=30;W,H=1080,1920
N=26;r=(0.07/0.47)**(1/(N-1));durs=[0.47*r**i for i in range(N)]
import glob;NS=len(glob.glob(f'{D}/[0-9][0-9].png'));order=[i%NS for i in range(N)]
imgs={i:Image.open(f'{D}/{i:02d}.png').convert('RGB') for i in range(NS)};fin=Image.open(f'{D}/fim.png').convert('RGB')
def zoom(im,z):
    w,h=int(W*z),int(H*z);b=im.resize((w,h),Image.BILINEAR);x,y=(w-W)//2,(h-H)//2;return b.crop((x,y,x+W,y+H))
frames=[];t=0;cuts=[]
for k,d in enumerate(durs):
    t0=round(t*FPS);t+=d;t1=max(t0+1,round(t*FPS));cuts.append(t0/FPS)
    for f in range(t0,t1):p=(f-t0)/max(1,t1-t0);frames.append((order[k],1.06-0.06*(1-(1-p)**3)))
SIG=len(frames)/FPS;FIN=2.8
for f in range(int(FIN*FPS)):p=f/(FIN*FPS);frames.append(('fin',1.0+0.035*p))
total=len(frames)/FPS
ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p',f'out/_ac_{v}.mp4'],stdin=subprocess.PIPE)
cache={}
for key,z in frames:
    im=fin if key=='fin' else imgs[key]
    ff.stdin.write(zoom(im,z).tobytes())
ff.stdin.close();ff.wait()
ev=[]
for i,c in enumerate(cuts):
    d=durs[i];amp=.55-0.25*i/N
    ev.append((max(0,c-0.04),S.swoosh(dur=min(.3,max(.08,d*.9)),amp=amp)));ev.append((c,S.click(.3)))
ev.append((SIG-1.2,S.riser(1.2)));ev.append((SIG,S.impact()))
y=S.mix(total,ev);fade=np.ones(len(y));n=int(.6*S.SR);fade[-n:]=np.linspace(1,0,n);S.write(f'out/_ac_{v}.wav',y*fade)
import os;os.makedirs('out/reels-identidade',exist_ok=True)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'out/_ac_{v}.mp4','-i',f'out/_ac_{v}.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'out/reels-identidade/nathalia-matos-reels-acelera-{v}.mp4'],check=True)
print(v,round(total,2),'s')
