# D_C(n) = #{d | n : sqrt n < d < sqrt n + C n^(1/4)}, exact integer arithmetic
import math,sys
from fractions import Fraction
def D(n,C):
    s=math.isqrt(n); out=[]
    # d > sqrt n  <=> d*d > n ; d < sqrt n + C n^(1/4)  <=> (d - sqrt n) < C n^(1/4); check with floats + margin, then exact via squaring
    hi=s+int(C*n**0.25)+2
    for d in range(s+1,hi+1):
        if n%d==0 and d*d>n:
            # (d-√n)^4 < C^4 n  checked numerically with high precision via Decimal
            from decimal import Decimal,getcontext; getcontext().prec=60
            x=Decimal(d)-Decimal(n).sqrt()
            if x**4 < Decimal(C)**4*n: out.append(d)
    return out
print("7560, C=5:",D(7560,5))            # positive control: paper's example, expect 5 divisors
print("7560, C=1:",D(7560,1))            # C=1 allows at most one divisor (FC docstring argument)
N=int(sys.argv[1]); C=int(sys.argv[2]); best=(0,0)
for n in range(2,N+1):
    k=len(D(n,C))
    if k>best[0]: best=(k,n); print("record",k,n,flush=True)
