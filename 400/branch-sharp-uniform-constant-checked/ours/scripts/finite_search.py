# Independent exhaustive search for Erdos #400 uniform constant (claim A finite part).
# Own route: integer bounds from scratch; NO row/window filter; pair test = small-prime numpy filter
# followed by an exact all-primes Legendre check on every survivor.
import numpy as np, math, sys, time
C=524928; E=22
def sieve(N):
    s=np.ones(N+1,dtype=bool); s[:2]=False
    for i in range(2,int(N**0.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0].tolist()
def leg(p,m):
    t=0
    while m: m//=p; t+=m
    return t
def iroot(x,k):  # floor(x**(1/k)) exact
    lo,hi=0,1
    while hi**k<=x: hi*=2
    while lo<hi-1:
        mid=(lo+hi)//2
        if mid**k<=x: lo=mid
        else: hi=mid
    return lo
RMAX=int(sys.argv[1]) if len(sys.argv)>1 else 1000
NMAX=525000
PR=sieve(NMAX)
SMALL=[p for p in PR if p<=61]
# v_p(m!) tables for small primes
L={}
for p in SMALL:
    v=np.zeros(NMAX+1,dtype=np.int32); pk=p
    while pk<=NMAX:
        v[pk::pk]+=1; pk*=p
    L[p]=np.cumsum(v,dtype=np.int64).astype(np.int32)
assert all(L[p][m]==leg(p,m) for p in SMALL for m in (0,1,10,999,524928))
def full_ok(a,b,n):
    if a>n or b>n: return False
    for p in PR:
        if p>n: break
        if leg(p,a)+leg(p,b)>leg(p,n): return False
    return True
ranges=[]; survivors=[]; t0=time.time(); total_pairs_nr=0; tested=0
for r in range(1,RMAX+1):
    v2=leg(2,r+1)
    lo=max(2,r,2**v2-(r+1))
    if lo**E>C**r: continue               # empty: every n>=lo has n^22 > C^r
    hi=iroot(C**r,E)                      # largest n with n^22 <= C^r
    ranges.append((r,lo,hi)); total_pairs_nr+=hi-lo+1
    for n in range(lo,hi+1):
        a=np.arange(r,(n+r)//2+1,dtype=np.int64); b=n+r-a
        for p in SMALL:
            if a.size==0: break
            m=(L[p][a]+L[p][b])<=L[p][n]
            a=a[m]; b=b[m]
        tested+= (n+r)//2+1-r
        for x,y in zip(a.tolist(),b.tolist()):
            if full_ok(x,y,n): survivors.append((n,r,x,y))
    print(f"r={r} n in [{lo},{hi}] done, survivors so far {survivors} t={time.time()-t0:.0f}s",flush=True)
print("RANGES",ranges)
print("TOTAL (n,r) pairs",total_pairs_nr,"pairs (n,a) tested",tested)
print("FULL SURVIVORS",survivors)
# tail sanity: for r in (RMAX, 5000], show lo>hi using exact ints (binary bound)
bad=[r for r in range(RMAX+1,5001) if max(2,r,2**leg(2,r+1)-(r+1))**E<=C**r]
print("tail r in (RMAX,5000] with lo<=hi:",bad)
