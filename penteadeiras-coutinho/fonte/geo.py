import math
from shapely.geometry import Point, Polygon, LineString, box
from shapely.ops import unary_union
from shapely import affinity
def pt(c,r,deg): a=math.radians(deg); return (c[0]+r*math.cos(a), c[1]+r*math.sin(a))
def arc(c,r,a0,a1,n=None):
    n=n or max(8,int(abs(a1-a0)/1.5)); return [pt(c,r,a0+(a1-a0)*i/n) for i in range(n+1)]
def cubic(p0,p1,p2,p3,n=60):
    out=[]
    for i in range(n+1):
        t=i/n;u=1-t
        out.append((u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0],u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1]))
    return out
def chain(*parts):
    pts=[]
    for p in parts:
        if pts and math.dist(pts[-1],p[0])<1e-6: p=p[1:]
        pts+=p
    return pts
def line(a,b): return [a,b]
def strk(pts,w,cap=1): return LineString(pts).buffer(w/2,quad_segs=32,cap_style=cap,join_style=1)
def ring(c,ro,ri): return Point(c).buffer(ro,512).difference(Point(c).buffer(ri,512))
def wedge(c,a0,a1,R=400): return Polygon([c]+arc(c,R,a0,a1,40))
def f(x): return f"{x:.2f}"
def to_d(g):
    out=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        for r in [p.exterior,*p.interiors]:
            c=list(r.coords)[:-1]; out.append("M"+" ".join(f"{f(x)} {f(y)}" for x,y in c)+"Z")
    return "".join(out)
