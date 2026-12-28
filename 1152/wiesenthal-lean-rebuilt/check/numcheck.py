# JL21: independent checks of the manuscript's load-bearing arithmetic (exact rationals)
from fractions import Fraction as Fr
ok=True
# Sec 3: prod_{r=1}^b (1-(r+1)^-2) == (b+2)/(2b+2), and >= 1/2
for b in range(1,200):
    p=Fr(1)
    for r in range(1,b+1): p*=1-Fr(1,(r+1)**2)
    ok&= p==Fr(b+2,2*b+2) and p>=Fr(1,2)
# Sec 6: 1/a^2+1/(a+10) <= 1/a for a>=10 (sampled) ; b_i recursion bounds on a grid
for a in [Fr(10)+Fr(k,7) for k in range(0,500)]: ok&= 1/a**2+1/(a+10)<=1/a
for z in [Fr(k,997) for k in range(0,998)]:
    b=Fr(1)
    for i in range(0,6):
        a=4**i*z; ok&= (0<=b<=1) and (1-a<=b) and (a*b<=1)
        b=b*(1-a*b)
        b=Fr(b.numerator,b.denominator)
# Sec 7/8 constants: with L=8^{3Q}*4T*3Q, s<=3QM, m=M: s*8^s*(4T/L)^m <= s/(3Q) <= M < 2M
for Q in range(1,6):
  for T in [1,2,5]:
    L=Fr(8**(3*Q)*4*T*3*Q)
    for M in range(1,6):
      for s in range(1,3*Q*M+1):
        v=s*Fr(8)**s*(4*T/L)**M
        ok&= v<=Fr(s,3*Q)<=M<2*M
        k=2*M; ok&= 2*k + v < 3*k   # sec 8 after dividing by q^s
print("ALL_OK" if ok else "FAIL")
# negative control: a wrong product formula must fail
p=Fr(1)
for r in range(1,5): p*=1-Fr(1,(r+1)**2)
print("negctl", "FAILS_AS_EXPECTED" if p!=Fr(5,9) else "UNEXPECTED")
