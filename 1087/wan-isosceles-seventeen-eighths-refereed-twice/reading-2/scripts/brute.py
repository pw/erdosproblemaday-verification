# Brute-force checks of the combinatorial lemmas in Wan's 17/8 manuscript on small integer configurations.
import sys, math, itertools, random
from fractions import Fraction as Fr
from math import gcd
from collections import defaultdict

def norm_line(a,b,c):
    g = gcd(gcd(abs(a),abs(b)),abs(c)) or 1
    a,b,c = a//g,b//g,c//g
    if a<0 or (a==0 and b<0): a,b,c=-a,-b,-c
    return (a,b,c)
def bisector(p,q):   # 2(q-p).x = |q|^2-|p|^2
    return norm_line(2*(q[0]-p[0]), 2*(q[1]-p[1]), q[0]**2+q[1]**2-p[0]**2-p[1]**2)
def on_line(L,p): return L[0]*p[0]+L[1]*p[1]==L[2]
def line_through(p,q): return norm_line(q[1]-p[1], p[0]-q[0], (q[1]-p[1])*p[0]+(p[0]-q[0])*p[1])
def circle_through(p,q,r):   # (cx,cy,r2) as Fractions, None if collinear
    ax,ay=p; bx,by=q; cx,cy=r
    d = 2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    if d==0: return None
    ux = Fr((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by), d)
    uy = Fr((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax), d)
    return (ux,uy,(ax-ux)**2+(ay-uy)**2)

def analyse(P, Ts=(2,3,4), bad_bound=False):
    n=len(P); out={}
    # pinned circles
    circ=defaultdict(list)
    for a in P:
        for p in P:
            if p!=a: circ[(a,(p[0]-a[0])**2+(p[1]-a[1])**2)].append(p)
    I1=sum(len(v)*(len(v)-1)//2 for v in circ.values())
    # bisector form
    w=defaultdict(int)
    for p,q in itertools.combinations(P,2): w[bisector(p,q)]+=1
    k={L:sum(on_line(L,a) for a in P) for L in w}
    I2=sum(w[L]*k[L] for L in w)
    out['I_identity']=(I1==I2)
    out['I_bogus_identity_fails']=(I1!=sum(w[L]*(k[L]+1) for L in w)) # negative control
    # dyadic classes: I_S <= S*F
    okS=True
    for S in [1,2,4,8,16,32,64]:
        cls=[v for v in circ.values() if S<=len(v)<2*S]
        F=sum(len(v) for v in cls); IS=sum(len(v)*(len(v)-1)//2 for v in cls)
        okS &= IS<=S*F
    out['IS_le_SF']=okS
    # arcs on circles with >=3 points
    arcs=[]  # (center, r2, p, q, short)
    for (a,r2),pts in circ.items():
        if len(pts)<3: continue
        pts=sorted(pts,key=lambda p: math.atan2(p[1]-a[1],p[0]-a[0]))
        for i in range(len(pts)):
            p,q=pts[i],pts[(i+1)%len(pts)]
            u=(p[0]-a[0],p[1]-a[1]); v=(q[0]-a[0],q[1]-a[1])
            cr=u[0]*v[1]-u[1]*v[0]
            arcs.append((a,r2,p,q,cr>0, len(pts)))
    nlong=defaultdict(int)
    for A in arcs:
        if not A[4]: nlong[(A[0],A[1])]+=1
    out['at_most_one_long_arc_per_circle']= all(c<=1 for c in nlong.values())
    short=[A for A in arcs if A[4]]
    r=defaultdict(int)
    for A in short: r[frozenset((A[2],A[3]))]+=1
    out['r_le_k']=all(r[e]<=sum(on_line(bisector(*tuple(e)),a) for a in P) for e in r)
    per=defaultdict(int)
    for A in short: per[(A[0],A[1],bisector(A[2],A[3]))]+=1
    out['le2_short_arcs_per_circle_per_bisector']=max(per.values(),default=0)<=2
    out['max_short_arcs_per_circle_per_bisector']=max(per.values(),default=0)
    # supported vertex positions vs 2A^2 + A  (Q = P, one cell)
    Pset=set(P)
    for T in Ts:
        lines=defaultdict(set); circles=defaultdict(set)
        for p,q in itertools.combinations(P,2):
            L=line_through(p,q); lines[L].update((p,q))
        for p,q,s in itertools.combinations(P,3):
            c=circle_through(p,q,s)
            if c is not None: circles[c].update((p,q,s))
        carriers=[frozenset(v) for v in lines.values() if len(v)>T]+[frozenset(v) for v in circles.values() if len(v)>T]
        Asum=sum(len(c) for c in carriers)
        def supported(p,q): return any(p in c and q in c for c in carriers)
        V=0
        for (a,r2),pts in circ.items():
            if len(pts)<3: continue
            pts=sorted(pts,key=lambda p: math.atan2(p[1]-a[1],p[0]-a[0]))
            m=len(pts)
            for i in range(m):
                p,q,s=pts[i-1],pts[i],pts[(i+1)%m]
                if supported(p,q) and supported(q,s): V+=1
        bound = Asum if bad_bound else 2*Asum*Asum+Asum
        out[f'T{T}']=(V,Asum,V<=bound)
    out['n']=n; out['I']=I1
    return out

def lattice(a,b): return [(x,y) for x in range(a) for y in range(b)]
def rings(rs):
    P={(0,0)}
    for r2 in rs:
        R=int(math.isqrt(r2))+1
        for x in range(-R,R+1):
            for y in range(-R,R+1):
                if x*x+y*y==r2: P.add((x,y))
    return sorted(P)
random.seed(1087)
configs={
 'lattice5x5':lattice(5,5),
 'lattice7x7':lattice(7,7),
 'lattice6x9':lattice(6,9),
 'rings_25_50_65':rings([25,50,65]),          # many points on few circles around one apex
 'rings_325':rings([325,1105][:1]),
 'random30':sorted({(random.randrange(40),random.randrange(40)) for _ in range(30)}),
 'collinear+circle':sorted(set([(x,0) for x in range(-6,7)]+[(x,y) for x in range(-6,7) for y in range(-6,7) if x*x+y*y==25])),
}
mode = sys.argv[1] if len(sys.argv)>1 else 'real'
for name,P in configs.items():
    res=analyse(P, bad_bound=(mode=='negctl'))
    print(name, res, flush=True)
