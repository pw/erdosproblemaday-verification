# KX numeric realizability probe of ordinal colourings (evidence, not proof) + witness recount + Remark 1 check
import json, math, random, itertools, sys
import numpy as np
from scipy.optimize import least_squares
OUT='/home/exedev/MathDyad/subs-1211/KX/out/'; DL='/home/exedev/MathDyad/subs-1211/KX/dl132/'
def pairs(N): return [(i,j) for i in range(N) for j in range(i+1,N)]
def load(fn,N):
    P=pairs(N); return [{P[t]:int(l.split()[0][t]) for t in range(len(P))} for l in open(fn)]
def convex_ok(X):
    N=len(X); cr=[]; ang=0
    for i in range(N):
        a,b,c=X[i],X[(i+1)%N],X[(i+2)%N]
        u=b-a; v=c-b; cr.append(u[0]*v[1]-u[1]*v[0]); ang+=math.atan2(u[0]*v[1]-u[1]*v[0],u@v)
    s=np.sign(cr); return (all(s==s[0]) and min(abs(x) for x in cr)>1e-6 and abs(abs(ang)-2*math.pi)<1e-6)
def realize(c,N,D,tries=300,seed=0):
    P=pairs(N); rng=np.random.default_rng(seed)
    def F(z):
        X=z[:2*N].reshape(N,2); d=z[2*N:]
        r=[np.sum((X[i]-X[j])**2)-d[c[(i,j)]]**2 for (i,j) in P]
        r+= [X[0,0],X[0,1],X[1,1],d[D-1]-1.0]
        return np.array(r)
    best=None
    for t in range(tries):
        ang=np.sort(rng.uniform(0,2*np.pi,N)); X0=np.c_[np.cos(ang),np.sin(ang)]*0.55
        d0=np.sort(rng.uniform(0.2,1.0,D)); d0[-1]=1.0
        s=least_squares(F,np.r_[X0.ravel(),d0],xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=4000)
        X=s.x[:2*N].reshape(N,2); d=s.x[2*N:]; res=np.max(np.abs(F(s.x)))
        if res<1e-10 and np.min(np.diff(np.sort(np.abs(d))))>1e-5 and convex_ok(X):
            return True,res,np.abs(d)
        best=res if best is None else min(best,res)
    return False,best,None
def canon(c,N):
    best=None
    for r in range(N):
        for f in (1,-1):
            s=tuple(c[tuple(sorted(((f*i+r)%N,(f*j+r)%N)))] for (i,j) in pairs(N))
            if best is None or s<best: best=s
    return best
mode=sys.argv[1]
if mode=='hex':
    H=load(OUT+'ord_6_3.txt',6); orb={}
    for c in H: orb.setdefault(canon(c,6),c)
    for k,c in sorted(orb.items()):
        cnt=[0,0,0]
        for v in c.values(): cnt[v]+=1
        ok,res,d=realize(c,6,3)
        print('hex orbit profile',cnt,'realized:',ok,'best residual' if not ok else 'res',res, '' if d is None else np.round(d,6),flush=True)
if mode=='hep':
    for c in load(OUT+'ord_7_4_g3.txt',7):
        cnt=[0]*4
        for v in c.values(): cnt[v]+=1
        ok,res,d=realize(c,7,4)
        print('hep gap3 colouring profile',cnt,'realized:',ok,'best residual',res,flush=True)
    # positive control: R7 (3 colours) must be realised
    c={p:min(p[1]-p[0],7-(p[1]-p[0]))-1 for p in pairs(7)}
    print('positive control R7 colouring realized:',realize(c,7,3)[0])
    # negative-ish control: R8- has 4 distances but 3 diameter pairs; its colouring must be realised
    c={p:min(p[1]-p[0],8-(p[1]-p[0]))-1 for p in pairs(7)}
    print('positive control R8- colouring (4 colours) realized:',realize(c,7,4)[0])
if mode=='wit':
    import mpmath as mp
    W=json.load(open(DL+'sharp_convex_witnesses_n4_to_n20.json'))
    print('witness entries n =',[w['n'] for w in W])
    for w in W:
        X=[tuple(p) for p in w['coords']]; n=len(X); ds=sorted(math.dist(X[i],X[j]) for i in range(n) for j in range(i+1,n))
        lv=[]
        for x in ds:
            if lv and x-lv[-1][0]<1e-8: lv[-1][1]+=1
            else: lv.append([x,1])
        lv=lv[::-1]
        print(' n',n,'(json n',w['n'],') Delta',round(lv[0][0],8),'x',lv[0][1],' Delta2',round(lv[1][0],8),'x',lv[1][1],' next',round(lv[2][0],6) if len(lv)>2 else None,' convex',convex_ok(np.array(X)) if n>3 else None,' claims',w['mu_Delta'],w['mu_Delta_2'])
    # negative control: perturb one coordinate of the n=8 witness by 1e-4
    w=[w for w in W if w['n']==8][0]; X=[list(p) for p in w['coords']]; X[2][0]+=1e-4
    n=len(X); ds=sorted(math.dist(X[i],X[j]) for i in range(n) for j in range(i+1,n))
    m2=sum(1 for x in ds if abs(x-1.0)<1e-8); print('negative control: perturbed n=8 witness, count of distance-1 pairs',m2,'(was 9)')
if mode=='rem1':
    for n in range(5,13):
        a=(0.0,0.0); b=(math.sqrt(3),0.0); R=[a,(math.sqrt(3)/2,0.5),(math.sqrt(3)/2,-0.5),b]
        # arc of C(b,1) inside ear triangle Ta = conv(a, top, bottom): points b+(cos t, sin t) with t near pi
        k=n-4; ts=[math.pi+(-0.4+0.8*(i+1)/(k+1)) for i in range(k)]
        A=[(b[0]+math.cos(t),b[1]+math.sin(t)) for t in ts]
        def mu2(S):
            ds=sorted((math.dist(S[i],S[j]) for i in range(len(S)) for j in range(i+1,len(S))),reverse=True)
            D=ds[0]; muD=sum(1 for x in ds if abs(x-D)<1e-9); d2=max(x for x in ds if x<D-1e-9)
            return round(D,6),muD,round(d2,9),sum(1 for x in ds if abs(x-d2)<1e-9)
        S=R+A; r1=mu2(S)
        if k>=3:
            cen=(sum(p[0] for p in A[1:])/(k-1),sum(p[1] for p in A[1:])/(k-1)); r2=mu2(R+A[1:]+[cen])
        else: r2=None
        print(' Remark1 n',n,'two-layer (Delta,muDelta,Delta2,muDelta2)',r1,' with centroid',r2)
