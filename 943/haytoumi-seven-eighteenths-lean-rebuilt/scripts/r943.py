# r(n) = #ordered (a,b), a+b=n, a,b powerful (0 and 1 powerful, as in FC's Nat.Powerful)
import numpy as np, sys, math
N=int(sys.argv[1])
def powerful_by_factor(M):
    # route A: smallest-prime-factor sieve, all exponents >=2
    spf=np.zeros(M+1,dtype=np.int32)
    for p in range(2,M+1):
        if spf[p]==0:
            spf[p::p][spf[p::p]==0]=p
    out=[0,1]
    for m in range(2,M+1):
        x=m; ok=True
        while x>1:
            p=spf[x]; e=0
            while x%p==0: x//=p; e+=1
            if e<2: ok=False;break
        if ok: out.append(m)
    return out
def powerful_by_param(M):
    # route B: x^2 y^3, y squarefree
    s=set([0])
    y=1
    while y**3<=M:
        if all(y%(p*p) for p in range(2,int(y**0.5)+1)):
            x=1
            while x*x*y**3<=M: s.add(x*x*y**3); x+=1
        y+=1
    return sorted(s)
if N<=10**6:
    A=powerful_by_factor(N); B=powerful_by_param(N)
    print("routes agree:",A==B,len(A))
    # negative control: drop the squarefree condition -> duplicates, set still same; instead check 12 not powerful, 72 powerful
    assert 72 in B and 12 not in B and 1 in B and 0 in B
P=np.array(powerful_by_param(N),dtype=np.int64)
print("powerful <=N incl 0:",len(P), " zeta(3/2)/zeta(3)*sqrt(N)=",2.1732543*math.sqrt(N))
r=np.zeros(N+1,dtype=np.uint16)
for a in P:
    sub=P[P<=N-a]
    r[a+sub]+=1
# brute control on small n
def brute(n,S): return sum(1 for a in range(n+1) if a in S and (n-a) in S)
S=set(P[P<=2000].tolist())
assert all(brute(n,S)==r[n] for n in range(2001)), "control fail"
print("r(0..10)",r[:11].tolist(), "r(2000)",r[2000])
best=0
for k in range(1,int(math.log10(N))+1):
    lo,hi=10**(k-1),10**k
    seg=r[lo:hi+1]; i=int(seg.argmax())+lo
    print(f"n<=1e{k}: max r={r[i]} at n={i};  r/n^(7/18)={r[i]/i**(7/18):.4f}; log r/log n={math.log(max(r[i],1))/math.log(i):.4f}")
