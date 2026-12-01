# Positive control for the search method (lo/hi window + filter), at a LOWERED threshold set by the
# known pair 7!6!|10! (ratio 3/ln 10), compared against a plain brute force over all a<=b<=n (no lo bound),
# n <= NC. Also records the best ratio r/ln n over n <= NC (brute force, independent of the binary bound).
import numpy as np, math
NC=600
def sieve(N):
    s=np.ones(N+1,dtype=bool); s[:2]=False
    for i in range(2,int(N**0.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0].tolist()
PR=sieve(NC)
L={}
for p in PR:
    v=np.zeros(NC+1,dtype=np.int64); pk=p
    while pk<=NC: v[pk::pk]+=1; pk*=p
    L[p]=np.cumsum(v)
def leg(p,m):
    t=0
    while m: m//=p; t+=m
    return t
C,E=10,3
brute=set(); best=(0,None); binviol=0
for n in range(2,NC+1):
    a=np.arange(1,n+1)
    bmax=np.full(n,n)
    for p in PR:
        if p>n: break
        Ln=L[p][:n+1]
        cap=Ln[n]-Ln[a]
        bm=np.searchsorted(Ln,cap,side='right')-1   # largest b with v_p(b!)<=cap (cap>=0 iff a<=n)
        bmax=np.minimum(bmax,bm)
    for ai,bi in zip(a.tolist(),bmax.tolist()):
        if bi<ai: continue
        r=ai+bi-n
        if r>0:
            if r/math.log(n)>best[0]: best=(r/math.log(n),(n,ai,bi))
            if 2**leg(2,r+1)>n+r+1: binviol+=1      # binary lemma must never be violated
        for bb in range(max(ai,n+1-ai),bi+1):
            rr=ai+bb-n
            if n**E<=C**rr: brute.add((n,rr,ai,bb))
def ok(x,y,n): return all(leg(p,x)+leg(p,y)<=leg(p,n) for p in PR if p<=n)
srch=set()
for r in range(1,60):
    lo=max(2,r,2**(leg(2,r+1)+1))  # MUTATION: bound doubled
    for n in range(lo,NC+1):
        if n**E>C**r: break
        for x in range(r,(n+r)//2+1):
            if ok(x,n+r-x,n): srch.add((n,r,x,n+r-x))
print("brute count",len(brute),"search count",len(srch),"equal:",brute==srch)
print("contains (10,3,6,7):",(10,3,6,7) in brute,(10,3,6,7) in srch)
print("first few",sorted(brute)[:10])
print("binary-lemma violations among maximal pairs:",binviol)
print("best r/ln n over 2<=n<=%d (maximal b per a):"%NC,best," vs 22/ln 524928 =",22/math.log(524928))
