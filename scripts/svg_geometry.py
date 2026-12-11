"""Deterministic SVG drawing geometry. No I/O, dependencies or aesthetic claims.

Coordinates: x right, y down. Angles in degrees at public APIs. Matrices are
(a,b,c,d,e,f) in SVG column-vector convention. Ribbons are approximations.
"""
import math

EPS=1e-10

def pt(v):
    if len(v)!=2 or not all(type(x) in (int,float) and math.isfinite(x) for x in v):
        raise ValueError("Expected finite 2D point")
    return tuple(float(x) for x in v)

def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def mul(a,s): return (a[0]*s,a[1]*s)
def dot(a,b): return a[0]*b[0]+a[1]*b[1]
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def norm(a): return math.hypot(*a)
def unit(a):
    n=norm(a)
    if n<=EPS: raise ValueError("Undefined direction")
    return mul(a,1/n)
def lerp(a,b,t): return add(mul(a,1-t),mul(b,t))

def fmt(x,precision=5):
    if not math.isfinite(x): raise ValueError("Nonfinite coordinate")
    if type(precision) is not int or not 0<=precision<=12:raise ValueError("Precision 0..12")
    z=f"{x:.{precision}f}"
    if precision:z=z.rstrip("0").rstrip(".")
    return "0" if z in ("","-0") else z

def path_string(commands,precision=5):
    return " ".join(str(c[0])+(" "+" ".join(fmt(x,precision) for x in c[1:]) if len(c)>1 else "") for c in commands)

def identity(): return (1.,0.,0.,1.,0.,0.)
def matrix(m):
    if len(m)!=6 or not all(type(x) in (int,float) and math.isfinite(x) for x in m):raise ValueError("Expected finite SVG matrix")
    return tuple(float(x) for x in m)
def translate(x,y): return matrix((1,0,0,1,x,y))
def scale(x,y=None): return matrix((x,0,0,x if y is None else y,0,0))
def multiply(m,n):
    a,b,c,d,e,f=matrix(m);g,h,i,j,k,l=matrix(n)
    return (a*g+c*h,b*g+d*h,a*i+c*j,b*i+d*j,a*k+c*l+e,b*k+d*l+f)
def compose(*matrices):
    m=identity()
    for n in matrices:m=multiply(m,n)
    return m
def apply(m,p):
    a,b,c,d,e,f=matrix(m);x,y=pt(p)
    return (a*x+c*y+e,b*x+d*y+f)
def inverse(m):
    a,b,c,d,e,f=matrix(m);det=a*d-b*c
    if abs(det)<=EPS:raise ValueError("Singular transform")
    return (d/det,-b/det,-c/det,a/det,(c*f-d*e)/det,(b*e-a*f)/det)
def rotation(degrees,pivot=(0,0)):
    t=math.radians(degrees);x,y=pt(pivot);c,s=math.cos(t),math.sin(t)
    return compose(translate(x,y),(c,s,-s,c,0,0),translate(-x,-y))
def viewbox_matrix(source,destination,fit="meet",align=(.5,.5)):
    sx,sy,sw,sh=source;dx,dy,dw,dh=destination
    if not all(math.isfinite(v) for v in (*source,*destination)) or min(sw,sh,dw,dh)<=0:raise ValueError("Positive finite rectangle required")
    ax,ay=pt(align)
    if not 0<=ax<=1 or not 0<=ay<=1:raise ValueError("Alignment must be 0..1")
    kx,ky=dw/sw,dh/sh
    if fit=="meet":kx=ky=min(kx,ky)
    elif fit=="slice":kx=ky=max(kx,ky)
    elif fit!="none":raise ValueError("Expected meet, slice or none")
    return (kx,0,0,ky,dx+(dw-sw*kx)*ax-sx*kx,dy+(dh-sh*ky)*ay-sy*ky)
def map_point(p,source,destination,fit="meet",align=(.5,.5)):
    return apply(viewbox_matrix(source,destination,fit,align),p)

def cubic(c,t):
    a,b,d,e=map(pt,c)
    if not 0<=t<=1:raise ValueError("t must be 0..1")
    return lerp(lerp(lerp(a,b,t),lerp(b,d,t),t),lerp(lerp(b,d,t),lerp(d,e,t),t),t)
def cubic_derivative(c,t):
    a,b,d,e=map(pt,c);u=1-t
    return mul(add(add(mul(sub(b,a),u*u),mul(sub(d,b),2*u*t)),mul(sub(e,d),t*t)),3)
def cubic_second(c,t):
    a,b,d,e=map(pt,c)
    return mul(lerp(add(sub(d,mul(b,2)),a),add(sub(e,mul(d,2)),b),t),6)
def signed_curvature(c,t):
    """Signed planar curvature in the stated y-down coordinate convention."""
    d=cubic_derivative(c,t);n=norm(d)
    if n<=EPS:return None
    return cross(d,cubic_second(c,t))/n**3
def curvature(c,t):
    k=signed_curvature(c,t)
    return None if k is None else abs(k)
def split_cubic(c,t):
    a,b,d,e=map(pt,c)
    if not 0<=t<=1:raise ValueError("t must be 0..1")
    ab,bd,de=lerp(a,b,t),lerp(b,d,t),lerp(d,e,t)
    u,v=lerp(ab,bd,t),lerp(bd,de,t);p=lerp(u,v,t)
    return (a,ab,u,p),(p,v,de,e)
def quadratic_to_cubic(a,b,c):
    a,b,c=pt(a),pt(b),pt(c)
    return (a,lerp(a,b,2/3),lerp(c,b,2/3),c)
def tangent_cubic(start,end,start_direction,end_direction,start_length,end_length):
    a,b=pt(start),pt(end)
    if min(start_length,end_length)<0 or not math.isfinite(start_length+end_length):raise ValueError("Invalid handle length")
    return (a,add(a,mul(unit(pt(start_direction)),start_length)),sub(b,mul(unit(pt(end_direction)),end_length)),b)
def join_metrics(left,right):
    if norm(sub(left[3],right[0]))>EPS:raise ValueError("Curves do not share anchor")
    a,b=cubic_derivative(left,1),cubic_derivative(right,0)
    if min(norm(a),norm(b))<=EPS:return {"angle_deg":None,"c1_delta":norm(sub(a,b)),"curvature_delta":None}
    angle=math.degrees(math.atan2(abs(cross(a,b)),dot(a,b)))
    return {"angle_deg":angle,"c1_delta":norm(sub(a,b)),"curvature_delta":abs(signed_curvature(left,1)-signed_curvature(right,0))}
def roots(a,b,c):
    if abs(a)<=EPS:return [] if abs(b)<=EPS else [-c/b]
    d=b*b-4*a*c
    if d<0:return []
    d=math.sqrt(d)
    q=-.5*(b+math.copysign(d,b))
    if abs(q)<=EPS:return [-b/(2*a)]
    return [q/a,c/q]
def cubic_bounds(c):
    c=tuple(map(pt,c));ts={0.,1.}
    for i in (0,1):
        p,q,r,s=[v[i] for v in c]
        for t in roots(-p+3*q-3*r+s,2*(p-2*q+r),q-p):
            if 0<t<1:ts.add(t)
    ps=[cubic(c,t) for t in ts]
    return (min(p[0] for p in ps),min(p[1] for p in ps),max(p[0] for p in ps),max(p[1] for p in ps))
def curve_commands(c,move=True):
    return ([["M",*c[0]]] if move else [])+[["C",*c[1],*c[2],*c[3]]]
def chord_parameters(points):
    ps=list(map(pt,points))
    if len(ps)<2:raise ValueError("At least two points")
    ls=[0.]
    for a,b in zip(ps,ps[1:]):ls.append(ls[-1]+norm(sub(b,a)))
    if ls[-1]<=EPS:raise ValueError("Degenerate samples")
    return [v/ls[-1] for v in ls]
def fit_cubic(points,start_direction,end_direction):
    """Fixed endpoint least squares; residual is at chord parameter, not nearest distance."""
    ps=list(map(pt,points));ts=chord_parameters(ps)
    a,b=ps[0],ps[-1];u,v=unit(pt(start_direction)),unit(pt(end_direction))
    if norm(sub(b,a))<=EPS:raise ValueError("Split closed contour into open fitting runs with distinct endpoints")
    aa=ab=bb=ar=br=0.
    for p,t in zip(ps,ts):
        h=1-t;k0=h**3;k1=3*h*h*t;k2=3*h*t*t;k3=t**3
        x=mul(u,k1);y=mul(v,-k2)
        res=sub(p,add(mul(a,k0+k1),mul(b,k2+k3)))
        aa+=dot(x,x);ab+=dot(x,y);bb+=dot(y,y);ar+=dot(x,res);br+=dot(y,res)
    det=aa*bb-ab*ab;default=norm(sub(b,a))/3
    l1,l2=default,default
    if abs(det)>EPS:
        l1=(ar*bb-br*ab)/det;l2=(br*aa-ar*ab)/det
        if min(l1,l2)<EPS:l1=l2=default
    c=tangent_cubic(a,b,u,v,l1,l2)
    errors=[norm(sub(cubic(c,t),p)) for t,p in zip(ts,ps)]
    return {"curve":c,"max_residual":max(errors),"worst_index":max(range(len(errors)),key=errors.__getitem__),"parameters":ts}
def smooth_points(points,closed=False,corners=(),tension=.85):
    """Chord-limited initial interpolant; explicit corners have separate one-sided tangents."""
    ps=list(map(pt,points));n=len(ps)
    if n<(3 if closed else 2) or n>4096 or not 0<=tension<=1.5:raise ValueError("Invalid point count/tension")
    if len(set(ps))!=n and closed and ps[0]==ps[-1]:raise ValueError("Do not repeat first vertex for closed path")
    corners=set(corners)
    if any(type(i) is not int or not 0<=i<n for i in corners):raise ValueError("Invalid corner index")
    def direction(i,forward):
        prev=(i-1)%n;nxt=(i+1)%n
        incoming=sub(ps[i],ps[prev]);outgoing=sub(ps[nxt],ps[i])
        if not closed and i==0:return unit(outgoing),norm(outgoing)
        if not closed and i==n-1:return unit(incoming),norm(incoming)
        a,b=unit(incoming),unit(outgoing)
        if i in corners or norm(add(a,b))<=EPS:
            return (b,norm(outgoing)) if forward else (a,norm(incoming))
        return unit(add(a,b)),min(norm(incoming),norm(outgoing))
    out=[["M",*ps[0]]]
    for i in range(n if closed else n-1):
        j=(i+1)%n;d=norm(sub(ps[j],ps[i]))
        if d<=EPS:raise ValueError("Adjacent duplicate landmarks")
        a,da=direction(i,True);b,db=direction(j,False)
        c=tangent_cubic(ps[i],ps[j],a,b,tension*min(da,d)/3,tension*min(db,d)/3)
        out.extend(curve_commands(c,False))
    if closed:out.append(["Z"])
    return out

def ellipse_point(center,radii,theta,rotation_deg=0):
    cx,cy=pt(center);rx,ry=pt(radii)
    if min(rx,ry)<=0:raise ValueError("Positive radii")
    p=(rx*math.cos(math.radians(theta)),ry*math.sin(math.radians(theta)))
    return add((cx,cy),apply(rotation(rotation_deg),p))
def arc_commands(center,radii,start,sweep,rotation_deg=0):
    rx,ry=pt(radii)
    if min(rx,ry)<=0 or not 0<abs(sweep)<=360 or not all(math.isfinite(v) for v in (start,sweep,rotation_deg)):raise ValueError("Invalid arc")
    n=math.ceil(abs(sweep)/180);step=sweep/n
    out=[["M",*ellipse_point(center,radii,start,rotation_deg)]]
    for i in range(1,n+1):
        p=ellipse_point(center,radii,start+i*step,rotation_deg)
        out.append(["A",rx,ry,rotation_deg,0,1 if step>0 else 0,*p])
    return out
def ellipse_cubics(center,radii,rotation_deg=0,start=0,sweep=360):
    rx,ry=pt(radii)
    if min(rx,ry)<=0 or not 0<abs(sweep)<=360:raise ValueError("Invalid ellipse arc")
    n=math.ceil(abs(sweep)/90);step=sweep/n;m=rotation(rotation_deg)
    def derivative(t):
        a=math.radians(t)
        return apply(m,(-rx*math.sin(a),ry*math.cos(a)))
    out=[]
    for i in range(n):
        a=start+i*step;b=a+step;k=4/3*math.tan(math.radians(step)/4)
        p,q=ellipse_point(center,radii,a,rotation_deg),ellipse_point(center,radii,b,rotation_deg)
        out.append((p,add(p,mul(derivative(a),k)),sub(q,mul(derivative(b),k)),q))
    return out

def sample_cubic(c,samples=64):
    if not 2<=samples<=4096:raise ValueError("samples 2..4096")
    return [cubic(c,i/samples) for i in range(samples+1)]
def segment_intersects(a,b,c,d):
    """Proper crossing or collinear contact, with tolerance; adjacent edges excluded by caller."""
    def orient(p,q,r):return cross(sub(q,p),sub(r,p))
    def on(p,q,r):return min(p[0],q[0])-EPS<=r[0]<=max(p[0],q[0])+EPS and min(p[1],q[1])-EPS<=r[1]<=max(p[1],q[1])+EPS
    x,y,z,w=orient(a,b,c),orient(a,b,d),orient(c,d,a),orient(c,d,b)
    if x*y<0 and z*w<0:return True
    return (abs(x)<=EPS and on(a,b,c)) or (abs(y)<=EPS and on(a,b,d)) or (abs(z)<=EPS and on(c,d,a)) or (abs(w)<=EPS and on(c,d,b))
def polyline_crossings(points,closed=False):
    ps=list(map(pt,points));n=len(ps) if closed else len(ps)-1;out=[]
    if n>2048:raise ValueError("Diagnostic sample limit")
    for i in range(n):
        for j in range(i+2,n):
            if closed and i==0 and j==n-1:continue
            if segment_intersects(ps[i],ps[(i+1)%len(ps)],ps[j],ps[(j+1)%len(ps)]):out.append((i,j))
    return out
def sampled_ribbon(c,widths,samples=24):
    """Approximate variable-width outline; returns path and diagnostic warnings."""
    if not 4<=samples<=128 or not 2<=len(widths)<=32 or any(not math.isfinite(w) or w<0 for w in widths):raise ValueError("Invalid ribbon width/samples")
    pts=sample_cubic(c,samples);ts=chord_parameters(pts);left=[];right=[];warnings=[]
    for i,(p,u) in enumerate(zip(pts,ts)):
        k=u*(len(widths)-1);j=min(int(k),len(widths)-2)
        w=(widths[j]*(1-(k-j))+widths[j+1]*(k-j))/2
        t=i/samples;d=cubic_derivative(c,t)
        if norm(d)<=EPS:raise ValueError("Ribbon centerline has zero derivative")
        v=unit(d);n=(-v[1],v[0]);left.append(add(p,mul(n,w)));right.append(sub(p,mul(n,w)))
        cur=curvature(c,t)
        if cur is not None and cur*w>=.85:warnings.append("Tight offset curvature: inspect/split/reduce width")
    outline=left+list(reversed(right))
    # Zero-width tips produce coincident consecutive points. Remove only these duplicates.
    clean=[]
    for p in outline:
        if not clean or norm(sub(p,clean[-1]))>EPS:clean.append(p)
    if norm(sub(clean[0],clean[-1]))<=EPS:clean.pop()
    if len(clean)<3:raise ValueError("Ribbon has no area")
    if polyline_crossings(clean,True):warnings.append("Sampled outline crosses itself")
    # Deliberate end caps: retain the turn at both side junctions.
    cap_corners={0,len(left)-1}
    if widths[-1]>EPS:cap_corners.add(len(left))
    if widths[0]>EPS:cap_corners.add(len(clean)-1)
    cap_corners={i for i in cap_corners if i<len(clean)}
    commands=smooth_points(clean,closed=True,corners=cap_corners,tension=.75)
    return {"commands":commands,"warnings":list(dict.fromkeys(warnings)),"outline":clean}

def iso_project(p,origin=(0,0),scale_factor=1):
    x,y,z=p;ox,oy=pt(origin);s=scale_factor
    if not all(math.isfinite(v) for v in (x,y,z,s)) or s<=0:raise ValueError("Invalid projection")
    return (ox+s*math.sqrt(3)/2*(x-y),oy+s*.5*(x+y)-s*z)
def perspective_project(p,origin=(0,0),focal=1):
    x,y,z=p;ox,oy=pt(origin)
    if z<=EPS or focal<=0 or not all(math.isfinite(v) for v in (x,y,z,focal)):raise ValueError("Point must lie in front of camera")
    return (ox+focal*x/z,oy-focal*y/z)
def hex_rgb(c):
    if not isinstance(c,str) or not c.startswith("#") or len(c) not in (4,7):raise ValueError("Use #RGB or #RRGGBB")
    s=c[1:];s="".join(x*2 for x in s) if len(s)==3 else s
    try:return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
    except ValueError:raise ValueError("Invalid hex color") from None
def luminance(c):
    def lin(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
    r,g,b=map(lin,hex_rgb(c))
    return .2126*r+.7152*g+.0722*b
def contrast_ratio(a,b):
    lo,hi=sorted((luminance(a),luminance(b)))
    return (hi+.05)/(lo+.05)
