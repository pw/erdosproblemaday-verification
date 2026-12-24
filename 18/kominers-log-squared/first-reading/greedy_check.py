# Lemma (greedy): for #n | A | n!, consecutive divisors of A have ratio <= 2, and greedy uses <= 1+floor(log2 u) distinct divisors.
import itertools, math, random
from sympy import primerange, factorint
def divs(fac):
    ds=[1]
    for p,e in fac.items(): ds=[d*p**k for d in ds for k in range(e+1)]
    return sorted(ds)
worst=0; count=0
for n in range(2,17):
    ps=list(primerange(2,n+1)); vf=factorint(math.factorial(n))
    for exps in itertools.product(*[range(1,vf[p]+1) for p in ps]):
        fac=dict(zip(ps,exps)); ds=divs(fac); A=ds[-1]; count+=1
        r=max(b/a for a,b in zip(ds,ds[1:])) if len(ds)>1 else 1
        worst=max(worst,r)
        assert r<=2, (n,fac,r)
        for _ in range(30):
            u=random.randint(1,A); x=u; used=[]
            while x:
                import bisect
                d=ds[bisect.bisect_right(ds,x)-1]; used.append(d); x-=d
            assert len(set(used))==len(used) and len(used)<=1+int(math.log2(u)), (A,u,used)
print("families checked:",count,"max consecutive-divisor ratio:",worst)
# negative control: A = n! with the prime 7 removed (n=8): 2-density can fail
fac={2:7,3:2,5:1}; ds=divs(fac); print("control A=2^7*3^2*5 (no 7) max ratio", max(b/a for a,b in zip(ds,ds[1:])))
fac={2:1,3:1,5:1,7:1}; ds=divs(fac); print("control A=210 max ratio", max(b/a for a,b in zip(ds,ds[1:])))
fac={2:1,5:1}; ds=divs(fac); print("control A=10 max ratio", max(b/a for a,b in zip(ds,ds[1:])))
