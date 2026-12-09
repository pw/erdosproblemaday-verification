# R573 independent rebuild (Python, own GF(p^h) model with a DIFFERENT irreducible polynomial when func=trace),
# from PARAMS lines printed by gen573; cycle detection by dense adjacency matrix: C3 iff trace(A^3)>0, C4 iff some
# off-diagonal entry of A^2 >= 2 (girth-5 test), counts compared with gen573.
import sys, itertools, numpy as np
def build_field(p, h, f=None):
    q = p**h
    if h == 1: return q, (lambda a,b:(a+b)%p), (lambda a,b:(a*b)%p)
    # pick an irreducible monic poly of degree h (no roots, h<=3); choose the LAST one found if f given as 'other'
    def has_root(c): return any(sum(c[i]*pow(r,i,p) for i in range(h+1))%p==0 for r in range(p))
    if f is None:
        cands=[list(c)+[1] for c in itertools.product(range(p),repeat=h) if not has_root(list(c)+[1])]
        f=cands[-1]
    def todig(x): return [(x//p**i)%p for i in range(h)]
    def fromdig(d): return sum(d[i]*p**i for i in range(h))
    def add(a,b): return fromdig([(x+y)%p for x,y in zip(todig(a),todig(b))])
    def mul(a,b):
        A,B=todig(a),todig(b); pr=[0]*(2*h-1)
        for i in range(h):
            for j in range(h): pr[i+j]=(pr[i+j]+A[i]*B[j])%p
        for d in range(2*h-2,h-1,-1):
            c=pr[d]
            if c:
                for i in range(h+1): pr[d-h+i]=(pr[d-h+i]-c*f[i])%p
        return fromdig(pr[:h])
    return q, add, mul
def run(line):
    t=line.split('|'); hd=list(map(int,t[0].split()[1:]))
    p,h,f0,f1,f2,func,c0,c1,c2,mode=hd
    I=list(map(int,t[1].split())); M=list(map(int,t[2].split())); J=set(map(int,t[3].split()))
    if func==0: q,add,mul=build_field(p,h)              # own polynomial
    else: q,add,mul=build_field(p,h,[f0,f1,f2,1][:h]+[1] if h>1 else None)
    A_=[[add(a,b) for b in range(q)] for a in range(q)]; M_=[[mul(a,b) for b in range(q)] for a in range(q)]
    neg=[next(b for b in range(q) if A_[a][b]==0) for a in range(q)]
    inv=[None]+[next(b for b in range(1,q) if M_[a][b]==1) for a in range(1,q)]
    if func==0:
        def frob(x):
            r=1
            for _ in range(p): r=M_[r][x]
            return r
        fun=[]
        for x in range(q):
            s,y=0,x
            for _ in range(h): s=A_[s][y]; y=frob(y)
            assert s<p; fun.append(s)
    else:
        cf=[c0,c1,c2][:h]; fun=[sum(cf[i]*((x//p**i)%p) for i in range(h))%p for x in range(q)]
    U=[v for v in range(1,q) if fun[v] in set(I)]
    roots=[a for a in range(1,q) if fun[inv[a]] not in J]
    types=[('R',a,None,None) for a in roots]
    for mu in M:
        for v in U:
            b=inv[M_[mu][v]]; types.append(('B',b,mu,v)); types.append(('C',neg[b],mu,v))
    n=len(types)*q; idx=lambda ti,x: ti*q+x
    A=np.zeros((n,n),dtype=np.int32)
    for i,(P,s,mu,v) in enumerate(types):
        for j,(P2,s2,mu2,v2) in enumerate(types):
            if P=='R' and P2!='R':
                for x in range(q):
                    y=A_[x][M_[s][s2]]; A[idx(i,x),idx(j,y)]=1; A[idx(j,y),idx(i,x)]=1
            elif P=='B' and P2=='C' and mu==mu2 and (mode==3 or fun[A_[v][v2]] in J):
                for y in range(q):
                    z=A_[y][M_[M_[mu][s]][s2]]; A[idx(i,y),idx(j,z)]=1; A[idx(j,z),idx(i,y)]=1
    e=int(A.sum())//2; A2=A@A; np.fill_diagonal(A2,0)
    tri=int(np.trace(A2@A)) if n<=3000 else int(((A2>0)&(A>0)).sum())
    c4=int((A2>=2).any())
    return f"indep n={n} e={e} C3={'yes' if tri>0 else 'no'} C4={'yes' if c4 else 'no'}"
for line in sys.stdin:
    if line.startswith('PARAMS'): print(run(line.strip()), flush=True)
    elif line.startswith('p='): print(line.strip()[:220])
    elif line.startswith('RESULT'): print(line.strip())
