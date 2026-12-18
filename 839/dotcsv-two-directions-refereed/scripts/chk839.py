from fractions import Fraction as Fr
from itertools import product
# u73rwx Theorem 1: weights, subadditivity, E values, pointwise D_i inequality
def cls(x): return min(x,5)-1
w2=[4,8,12,10,8]; w3=[3,3,3,6,6]
W2=lambda x:w2[cls(x)]; W3=lambda x:w3[cls(x)]
assert all(W(x+y)<=W(x)+W(y) for W in (W2,W3) for x in range(1,30) for y in range(1,30))
print("E values",[W2(h)+W3(h)-9 for h in (1,2,3,4,5,9)])
bad=0
for d0,d1,d2 in product(range(1,25),repeat=3):
    D=Fr(W2(d0+d1),2)+Fr(W3(d0+d1+d2),3)-5
    u=lambda d:1 if d>=2 else 0
    v=lambda d:min(2,max(0,d-2))
    rhs=3*u(d0)+3*u(d1)-4*u(d0)*u(d1)-v(d0)-v(d1)+(1 if (d0==1 and d1==1 and d2>=2) else 0)
    if D<rhs: bad+=1; print("FAIL",d0,d1,d2,D,rhs)
print("pointwise D_i inequality failures:",bad)
# E(n) per run length vs claimed run charge 6-4[I]+[T]
for g in range(2,12):
    run=g-1; E=W2(g)+W3(g)-9; ch=6-4*(run==1)+(run>=3)
    assert E<=ch,(g,E,ch)
print("run charge ok; 5U<=9W ->",Fr(9,14))
# Theorem 2/3 arithmetic
c=Fr(3*13,2)+5*13+4*11; print("thm2 scale charge",c/(576*32), Fr(257,36864), Fr(9,8)*(Fr(13,2)+13+11), Fr(549,16))
s=Fr(257,36864)*Fr(16,15); print("sum",s,Fr(257,34560), Fr(2,3)-s, Fr(22783,34560), float(Fr(22783,34560)), 3+Fr(549,16))
c3=Fr(27,2)+45+32; print("thm3",c3/(576*36),Fr(181,41472),Fr(10,9)*Fr(43,2),Fr(215,9), Fr(181,41472)*Fr(16,15), Fr(2,3)-Fr(181,38880), 3+Fr(215,9))
# 33/50 claim: |A∩[1,N]| <= (2/3-257/36864)N + 3R+549/16 ; need <= 33/50 N + 46
coef=Fr(2,3)-Fr(257,36864); gap=Fr(33,50)-coef; print("gap",gap, Fr(281,921600))
mx=max((3*(j+1)+Fr(549,16)-gap*16**j, j) for j in range(0,12)); print("max error over j",float(mx[0]),mx[1])
# worst case within each j: N=16^j smallest N with that R
for N in [1,15,16,255,256,4095,4096,65535,65536]:
    j=0
    while 16**(j+1)<=N: j+=1
    R=1+j; print(N, float(coef*N+3*R+Fr(549,16)-Fr(33,50)*N))
# 7beev2 Section 4 packets with p=3,d=8
p,d=3,8; P=p**d; L=1+2*p**(3*d//4); V=p**(d//4-1); g=lambda n:p*n+1
c0=2*p**(3*d//4-1)
ok=[a for a in range(0,3*V) if (g(a+c0)-L*g(a+(L-1)//2))%P==0]
print("packet starts mod V:",sorted(set(a%V for a in ok)), "c0",c0,"L",L,"V",V)
assert all(sum(g(n) for n in range(a,a+P))%P==0 for a in range(5))
# span sum identity behind (6)
import random
inv2=pow(2,-1,P)
for _ in range(2000):
    l=random.choice([1,L]); x=random.randrange(10**6); y=x+random.randrange(1,10**5); t=random.randrange(10**7)
    span=sum(g(n) for n in range(x-(l-1)//2,y+(l-1)//2+1)) if l==1 else (y-x+l)*(1+p*(x+y)*inv2)
    lhs=(y-x+l)*(1+p*(x+y)*inv2)%P
    # (span sum == l g(t)) <=> (6)
    e1=(lhs-l*(1+p*t))%P==0
    e6=(l*p*(t-y)-(y-x)*(1+p*(x+y-l)*inv2))%P==0
    assert e1==e6
print("(6) equivalence ok")
# 7beev2 Section 5 code: nonzero differences determine the pair
M0=40; e=lambda r:2*M0*M0*r+r*r
seen={}
for r1 in range(M0):
    for r2 in range(M0):
        dd=e(r1)-e(r2)
        if dd: assert dd not in seen or seen[dd]==(r1,r2); seen[dd]=(r1,r2)
print("code injective on nonzero diffs; max code",e(M0-1),"< D/8 =",32*M0**3//8)
