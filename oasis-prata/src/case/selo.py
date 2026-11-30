from PIL import Image,ImageDraw,ImageFilter
import glob
D='/home/user/nydeprojetos/nyde/case-oasis-prata/';K='/home/user/nydeprojetos/nyde/acervo/a/kit/'
n=Image.open(K+'nyde-monograma-traco-preto.png').convert('RGBA');n=n.crop(n.split()[3].getbbox())
DD=72;ss=4
b=Image.new('RGBA',(DD*ss+40*ss,DD*ss+40*ss),(0,0,0,0));sh=Image.new('RGBA',b.size,(0,0,0,0))
ImageDraw.Draw(sh).ellipse((20*ss,24*ss,20*ss+DD*ss,24*ss+DD*ss),fill=(0,0,0,70));sh=sh.filter(ImageFilter.GaussianBlur(8*ss))
b=Image.alpha_composite(b,sh);ImageDraw.Draw(b).ellipse((20*ss,20*ss,20*ss+DD*ss,20*ss+DD*ss),fill=(247,247,245,240))
h=int(DD*ss*.46);m=n.resize((int(n.width*h/n.height),h),Image.LANCZOS);b.alpha_composite(m,((b.width-m.width)//2,(b.height-m.height)//2))
bd=b.resize((b.width//ss,b.height//ss),Image.LANCZOS)
for f in sorted(glob.glob('out/nyde-case-oasis-*.jpg')):
    im=Image.open(f).convert('RGBA');im.alpha_composite(bd,(1080-36-DD-20,1350-36-DD-20))
    im.convert('RGB').save(D+'nyde-case-oasis-prata-'+f[-6:],quality=92)
print('ok')
