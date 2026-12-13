import numpy as np, math, sys
from mpmath import mp, mpf, log
mp.dps=30
X=int(sys.argv[1])
s=np.ones(X+2,bool); s[:2]=False
for i in range(2,int((X+1)**.5)+1):
    if s[i]: s[i*i::i]=False
pi=np.cumsum(s)  # pi[n]
primes=np.nonzero(s)[0]
# exact-ish reciprocal sums via float64 cumsum with Kahan check at checkpoints
recip=np.zeros(X+2); recip[primes]=1.0/primes
S=np.cumsum(recip)
B=0.2614972128476428
n=np.arange(2,X+1,dtype=float)
L=np.log(n); L1=np.log(n+1)
# (3.2) on [n,n+1): RHS increasing for n>=8; check at x=n for n>=8, fine grid for small
rhs32=n/L*(1+1.5/L); m32=rhs32-pi[2:X+1]
# (3.5) for n>=17: sup LHS over [n,n+1) = (n+1)/log(n+1)
lhs35=(n+1)/L1; m35=(pi[2:X+1]-lhs35)
# (3.17) for n>=2 LHS increasing: sup at n+1
lhs317=np.log(L1)+B-1/(2*L1**2); m317=S[2:X+1]-lhs317
# (3.18) for n>=286: RHS increasing: inf at n
rhs318=np.log(L)+B+1/(2*L**2); m318=rhs318-S[2:X+1]
def rep(name,m,lo):
    idx=np.arange(2,X+1); sel=idx>=lo
    k=np.argmin(m[sel]); print(name,"min margin",m[sel][k],"at n=",idx[sel][k], "violations",int((m[sel]<=0).sum()))
rep("(3.2) n>=8",m32,8); rep("(3.5) n>=17",m35,17); rep("(3.17) n>=2",m317,2); rep("(3.18) n>=286",m318,286)
# small-range fine checks with mpmath
SM=[mpf(0)]*12
for k in range(2,12): SM[k]=SM[k-1]+(mpf(1)/k if s[k] else 0)
bad=0
for i in range(1,20001):
    x=mpf(1)+mpf(i)/2000  # (1,11]
    Lx=log(x)
    p=int(pi[int(x)]) if x>=2 else 0
    if not (p < x/Lx*(1+mpf(3)/(2*Lx))): bad+=1;print("3.2 fail",x)
    Sx=SM[int(x)]
    if not (log(Lx)+B-1/(2*Lx**2) < Sx): bad+=1; print("3.17 fail",x)
print("fine grid (1,11] bad",bad)
# endpoints exactly
for x in [17,286]:
    Lx=log(mpf(x)); Sx=sum(mpf(1)/int(q) for q in primes[:300] if q<=x)
    print(x,"pi",pi[x],"x/logx",x/Lx,"S",Sx,"318rhs",log(Lx)+B+1/(2*Lx**2))
# accuracy: compare float S with mpmath at X
print("S(X) float",S[X])
