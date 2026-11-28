from geo import *
M={}
W=12
# ---- 1 Traço contínuo: C cujo topo vira o bojo do p
def m1():
    c=(100,104);R=64;a0=38
    r=33; top=(100,c[1]-R); bc=(100,top[1]+r)
    rr=16; bottom=(100,bc[1]+r); sx=100-rr
    gap=W+5  # clearance center-to-edge
    # angles on C (lower half) where x = sx +- gap
    aR=math.degrees(math.acos((sx+gap-c[0])/R)); aL=math.degrees(math.acos((sx-gap-c[0])/R))
    C1=strk(arc(c,R,a0,aR),W); C2=strk(arc(c,R,aL,270),W)
    rest=strk(chain(arc(bc,r,270,450),arc((100,bottom[1]+rr),rr,270,180),line((sx,bottom[1]+rr),(sx,194))),W)
    return unary_union([C1,C2,rest])
M['1']=m1()
# ---- 2 Didone: haste do p é o dorso do C
def m2():
    stem=box(52,52,71,198)
    outer=Polygon(arc((0,0),1,0,360,720)); 
    O=affinity.scale(Point(112,104).buffer(1,256),50,52,origin=(112,104))
    I=affinity.scale(Point(118.5,104).buffer(1,256),41.5,45.8,origin=(118.5,104))
    c=O.difference(I).difference(wedge((112,104),-34,40))
    ball=Point(pt((116,104),46.5,-34)).buffer(9.5,128)
    ball=affinity.translate(ball,-4,2)
    return unary_union([stem,c,ball])
M['2']=m2()
# ---- 3 Infinito: bojo do p e C como os dois laços
def m3():
    r=29; d=37; c1=(100-d,100); c2=(100+d,100)
    th=math.degrees(math.asin(r/d))  # tangent angle
    # tangent point on circle1 for line through (100,100)
    # direction from c1 to tangent point: angle = -(90-th) for upper
    t1u=pt(c1,r,-(90-th)); t1d=pt(c1,r,(90-th))
    t2u=pt(c2,r,180+(90-th)); t2d=pt(c2,r,180-(90-th))
    gap=42
    path=chain(arc(c2,r,-gap,-180+ (90-th) - 0 if False else -(90+th)+0, ),)
    # explicit: C (right loop) from upper terminal counterclockwise to tangent t2u
    a2u=math.degrees(math.atan2(t2u[1]-c2[1],t2u[0]-c2[0]))  # about -146
    a2d=math.degrees(math.atan2(t2d[1]-c2[1],t2d[0]-c2[0]))
    a1u=math.degrees(math.atan2(t1u[1]-c1[1],t1u[0]-c1[0]))
    a1d=math.degrees(math.atan2(t1d[1]-c1[1],t1d[0]-c1[0]))
    path=chain(arc(c2,r,-gap,a2u-360+360 if a2u<-gap else a2u), )
    p=chain(arc(c2,r,-gap,a2u if a2u<-gap else a2u-360),[t2u,t1d],arc(c1,r,a1d,a1u+360 if a1u<a1d else a1u),[t1u,t2d],arc(c2,r,a2d,gap))
    g=strk(p,W)
    stem=strk(line((c1[0]-r,100),(c1[0]-r,186)),W)
    # crossing knockout: second diagonal passes over first with gap
    g=unary_union([strk(arc(c2,r,-gap,a2u if a2u<-gap else a2u-360),W)])
    # under-stroke: t2u -> t1d, split around centre with round caps
    import numpy as np
    u=np.array(t1d)-np.array(t2u); L=np.linalg.norm(u); u/=L
    v=np.array(t2d)-np.array(t1u); v/=np.linalg.norm(v)
    sinang=abs(u[0]*v[1]-u[1]*v[0])
    h=(W/2+3.5)/sinang+W/2
    m=np.array((100.0,100.0))
    under=unary_union([strk([t2u,tuple(m-u*h)],W),strk([tuple(m+u*h),t1d],W)])
    over=strk(chain(arc(c1,r,a1d,a1u+360 if a1u<a1d else a1u),[t1u,t2d],arc(c2,r,a2d,gap)),W)
    g=unary_union([g,under,over])
    return unary_union([g,stem])
M['3']=m3()
# ---- 4 Geométrico: anel C concêntrico ao p
def m4():
    c=(100,100); Wt=14
    C=ring(c,72,72-Wt).difference(wedge(c,-40,40))
    br=33; bc=(102,98)
    bowl=ring(bc,br,br-Wt)
    sx0=bc[0]-br; stem=box(sx0,bc[1]-br,sx0+Wt,184)
    p=unary_union([bowl,stem])
    C=C.difference(p.buffer(7,128))
    return unary_union([C,p])
M['4']=m4()
