from geo import *
from shapely import affinity
from mono import M
P={}
# A: penteadeira em linha (espelho em arco sobre o tampo, pc no espelho)
def pA():
    w=5
    arch=strk(chain(line((62,128),(62,72)),arc((100,72),38,180,360),line((138,72),(138,128))),w)
    top=strk(line((44,138),(156,138)),w)
    legs=unary_union([strk(line((56,138),(52,186)),w),strk(line((144,138),(148,186)),w)])
    drawer=strk(line((86,150),(114,150)),w)
    g=norm4=M['4']; x0,y0,x1,y1=g.bounds; s=64/(y1-y0)
    m=affinity.affine_transform(g,[s,0,0,s,100-(x0+x1)/2*s,60-y0*s])
    return unary_union([arch,top,legs,drawer,m])
P['A']=pA()
# B: espelho oval de mesa (C = moldura oval, p = haste e pé)
def pB():
    c=(100,82); Wt=9
    E=affinity.scale(Point(c).buffer(1,512),46,58,origin=c)
    Ei=affinity.scale(Point(c).buffer(1,512),46-Wt,58-Wt,origin=c)
    C=E.difference(Ei).difference(wedge(c,-36,36))
    bc=(106,80); br=21
    bowl=ring(bc,br,br-Wt)
    sx=bc[0]-br
    stem=box(sx,58,sx+Wt,176)
    foot=strk(line((sx+Wt/2-26,180),(sx+Wt/2+26,180)),Wt*0.8)
    p=unary_union([bowl,stem])
    C=C.difference(p.buffer(6,64))
    return unary_union([C,p,foot])
P['B']=pB()
# C: reflexo no tampo
def pC():
    g=M['4']; x0,y0,x1,y1=g.bounds; s=96/(y1-y0)
    m=affinity.affine_transform(g,[s,0,0,s,100-(x0+x1)/2*s,22-y0*s])
    base=118+4
    tampo=box(36,base,164,base+3)
    ref=affinity.scale(m,1,-1,origin=(100,base+3+6+ (118-22)/2*0 ))
    ref=affinity.translate(ref,0,0)
    # reflexo: desloca para baixo do tampo
    rb=ref.bounds; ref=affinity.translate(ref,0,(base+9)-rb[1])
    bands=[]; y=base+9; h=5.0; gap=1.2
    while y<200:
        bands.append(box(0,y,200,y+h)); y+=h+gap; h*=0.80; gap*=1.25
    ref=ref.intersection(unary_union(bands)).intersection(box(0,0,200,base+9+46))
    return unary_union([m,tampo,ref])
P['C']=pC()
# refinamentos
def oval(foot='pe'):
    c=(100,80); Wt=8
    E=affinity.scale(Point(c).buffer(1,512),44,58,origin=c)
    Ei=affinity.scale(Point(c).buffer(1,512),44-Wt,58-Wt,origin=c)
    C=E.difference(Ei).difference(wedge(c,-34,34))
    bc=(104,80); br=20
    bowl=ring(bc,br,br-Wt); sx=bc[0]-br
    if foot=='pe':
        stem=box(sx,58,sx+Wt,168)
        base=unary_union([strk(arc((sx+Wt/2,196),26,236,304),Wt*0.75)])
        ext=[base]
    else:
        stem=box(sx,58,sx+Wt,160)
        ext=[box(40,160,160,164.5)]
    p=unary_union([bowl,stem])
    C=C.difference(p.buffer(5.5,64))
    return unary_union([C,p,*ext])
P['B1']=oval('pe'); P['B2']=oval('tampo')
def archC():
    w=4.5
    arch=strk(chain(line((60,150),(60,78)),arc((100,78),40,180,360),line((140,78),(140,150))),w)
    inner=strk(chain(line((68,150),(68,78)),arc((100,78),32,180,360),line((132,78),(132,150))),1.6)
    tampo=box(36,152,164,157)
    g=M['4']; x0,y0,x1,y1=g.bounds; s=62/(y1-y0)
    m=affinity.affine_transform(g,[s,0,0,s,100-(x0+x1)/2*s,70-y0*s])
    return unary_union([arch,inner,tampo,m])
P['A2']=archC()
