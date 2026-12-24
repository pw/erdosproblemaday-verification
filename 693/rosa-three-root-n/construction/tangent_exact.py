# Exact-arithmetic test of the tangent-rounding construction (section 1 of Rosa's gaps.md):
# for x in [n, n^2] find b,d with n<d<2n and |bd-x| < 1.5 sqrt(n). Main-seat check.
import random, math
from fractions import Fraction as F
from math import isqrt
random.seed(20261224)
def ceil_sqrt(t):            # t Fraction >= 0 -> ceil(sqrt(t))
    s=isqrt(t.numerator//t.denominator)
    if F(s*s) < t: s+=1
    return s
def construct(n,x):
    Q=F(n*n)/x
    if Q <= F(1,2)*math.sqrt(n):   # float compare is fine away from the boundary; both branches are checked anyway
        q=math.ceil(F(3,2)*Q)
        s=ceil_sqrt(4*q*x); D=s*s-4*q*x
        u=(s+math.sqrt(D))/(2*q)
        best=None
        for b in (math.floor(u),math.ceil(u)):
            d=s-q*b
            e=abs(b*d-x)
            if best is None or abs(u-b)<abs(u-best[0]): best=(b,d,e)
        return ('tangent',)+best
    y=x/n; b=math.ceil(y/2); t=x/b
    cands=[c for c in (math.floor(t),math.ceil(t),math.floor(t)-1,math.ceil(t)+1) if n<c<2*n]
    d=min(cands,key=lambda c:abs(c-t))
    return ('near',b,d,abs(b*d-x))
worst=0; bad=0; N=0
for it in range(60000):
    n=random.choice([random.randint(256,5000),random.randint(256,10**6),random.randint(256,10**12)])
    x=F(random.randint(n*2**20,n*n*2**20),2**20)
    kind,b,d,e=construct(n,x); N+=1
    r=float(e)/math.sqrt(n)
    if not (n<d<2*n) or r>=1.5 or b<1: bad+=1; print('BAD',n,x,kind,b,d,r)
    worst=max(worst,r)
# the 2n^2 tail (q=2 extension): x in (n^2, 5n^2/4]
for it in range(20000):
    n=random.randint(256,10**9); x=F(random.randint(n*n*2**10,(5*n*n//4)*2**10),2**10)
    q=2; s=ceil_sqrt(4*q*x); D=s*s-4*q*x; u=(s+math.sqrt(D))/(2*q)
    b=round(u); d=s-q*b; e=abs(b*d-x); r=float(e)/math.sqrt(n); N+=1
    if not (n<d<2*n) or r>=1.5: bad+=1; print('BADtail',n,x,b,d,r)
    worst=max(worst,r)
print('tests',N,'bad',bad,'worst error / sqrt(n)',round(worst,4))
