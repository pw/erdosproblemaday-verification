# Independent implementation of the section-1 construction of gaps.md (a8c943a), high-precision Decimal, not their integer code.
import random, sys
from decimal import Decimal as Dm, getcontext, ROUND_CEILING, ROUND_FLOOR
getcontext().prec=80
def wit(n,x):  # x a Decimal in [n, 5n^2/4]
    N=Dm(n); Q=N*N/x
    if Q> N.sqrt()/2:
        y=x/N; b=int((y/2).to_integral_value(ROUND_CEILING))
        c=x/b  # in [n,2n]; nearest integer strictly inside
        d=int(c.to_integral_value(ROUND_FLOOR)); cands=[e for e in (d-1,d,d+1,d+2) if n<e<2*n]
        d=min(cands,key=lambda e:abs(c-e)); 
    else:
        q=int((3*Q/2).to_integral_value(ROUND_CEILING)) if x<=N*N else 2
        s=int((2*(q*x).sqrt()).to_integral_value(ROUND_CEILING))
        Dd=s*s-4*q*x; u=(s+Dd.sqrt())/(2*q); b=int((u+Dm('0.5')).to_integral_value(ROUND_FLOOR)); d=s-q*b
    assert b>=1 and n<d<2*n, (n,x,b,d)
    return abs(b*d-x)/N.sqrt()
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
worst=0;cnt=0
for trial in range(200000):
    e=random.choice([3,4,5,6,8,12])
    n=random.randint(256,10**e)
    lo=n; hi=n*n*5//4 if random.random()<0.1 else n*n
    mode=random.random()
    if mode<0.3: x=Dm(random.randint(2*lo,2*hi))/2
    elif mode<0.6: x=Dm(random.randint(lo,min(hi,4*n*int(Dm(n).sqrt())+10)))  # small-x branch region
    else: x=Dm(random.randint(max(lo,3*n*n//4),hi))
    r=wit(n,x); cnt+=1
    if r>worst: worst=r; wx=(n,x)
print("trials",cnt,"worst |bd-x|/sqrt(n) =",worst,"at",wx)
assert worst<Dm('1.5')
# negative control: the algorithm must NOT give error < 0.5*sqrt(n)-ish everywhere: the paper's own sec.4 family
r=3; n=6*r*r; 
worsts=[]
for r in range(3,40):
    n=6*r*r; s=16*r*r+2; x=Dm(s*s-16*r*r)/8; worsts.append(wit(n,x))
print("sec4 family min ratio",min(worsts),"max",max(worsts))
