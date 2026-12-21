from fractions import Fraction as Fr
from math import comb, isqrt
import sympy as sp
# --- d=16 endpoint, exact rationals ---
d,m,r=16,15,3; N=d*m+1+r; assert N==244 and N==228+16
b=lambda i: Fr(comb(2*i,i),4**i)
# (5): s^2-(2d+7)s-N(d-7)<=0
smax=max(s for s in range(0,N+1) if s*s-(2*d+7)*s-N*(d-7)<=0); print("s max from (5):",smax)
# triangles: N*d-2s divisible by 6
smod=[s for s in range(smax+1) if (N*d-2*s)%6==0]; print("s<=",max(smod),"(N*d mod 6 =",N*d%6,")")
s=max(smod)
# h: largest integer a with a <= N(6+L)/(d+L), L^2=18  <=> a(d+L) <= N(6+L) <=> L(a-N) <= 6N-a*d
def ok(a,c): # a <= N(c+L)/(d+L), L=sqrt18, exact
    lhs=c*N-a*d; # need L*(a-N) <= lhs ; a<=N so left side <=0
    if lhs>=0: return True
    return 18*(a-N)**2 >= lhs*lhs
h=max(a for a in range(N+1) if ok(a,6)); print("h<=",h)
# p+h+z<=369: brute force over all p in [124,N-?], z: mixing ineq z(16p-6N)^2<=18p(N-p)(N-z)
worst=0
for p in range(0,N+1):
    for z in range(0,min(h,p)+1):
        if z>0 and 16*p>6*N and z*(16*p-6*N)**2>18*p*(N-p)*(N-z): continue
        worst=max(worst,p+min(h,p)+z) if z<=min(h,p) else worst
print("max p+h+z allowed (p<=N, z<=h<=p):",worst)
pp=sp.symbols('p'); x=sp.symbols('x')
poly=sp.expand(((246-pp)*(16*pp-1464)**2-18*pp*(244-pp)*(pp-2)).subs(pp,x+124))
print("poly in x:",poly, " min over x in 0..120:",min(poly.subs(x,i) for i in range(121)))
T=2*worst if worst<=369 else None; T=738
trAD3=10*s+12*N
Fup=Fr(-d)+b(1)*(2*s-r*d)/m+b(2)*(T-d*r**2)/m**2+b(3)*(trAD3-d*r**3)/m**3+b(4)*N*r**4/(m**3*(m-r))
Flo=Fr(-d)-b(1)*r*d/m-b(2)*d*r**2/(m*(m-r))
print("Fup =",Fup,float(Fup)," paper -1006487/86400:",Fup==Fr(-1006487,86400))
print("Flo =",Flo,float(Flo))
print("Fup^2 > 9m ?",Fup**2>9*m, " Flo^2 < 25m ?",Flo**2<25*m)
import mpmath as mp; mp.mp.dps=40
print("sigma in (",mp.mpf(Flo.numerator)/Flo.denominator/mp.sqrt(15),",",mp.mpf(Fup.numerator)/Fup.denominator/mp.sqrt(15),")")
# --- Section 5 identities ---
u=sp.symbols('u',positive=True); dd=u**2; mm=dd-1; NN=dd*mm+4
S0=u**3+u**2-3*u; H0=u**3+5*u**2
q1=sp.expand((S0**2-(2*dd+7)*S0-NN*(dd-7)).subs(u,x+8)); print("q1:",q1)
q2=sp.expand(u*(H0*(dd+u+1/u)-NN*(6+u+1/u))); print("q2:",q2)
mid=-dd+(2*S0-3*dd)/(2*mm)+sp.Rational(3)*(2*(NN-S0)+4*H0-9*dd)/(8*mm**2)+135*NN/(16*mm**2*(mm-3))
rhs=-dd+sp.Rational(1,2)+u-1/u
q3=sp.factor(sp.together((rhs-mid)*16*u*mm**2*(mm-3)))
print("q3 (x=u-8):",sp.expand(sp.expand(sp.numer(sp.together(q3)))/sp.denom(sp.together(q3)) ).subs(u,x+8).expand())
# also: is S0 above the vertex (2d+7)/2 for u>=8?
print("S0-(2d+7)/2 at x:",sp.expand((S0-(2*dd+7)/2).subs(u,x+8)))
# --- corollary list ---
L=[]
for a in range(4,25):
    q=2**a; k=isqrt(q)
    if k%2==0: 
        k2=k; ok1=(q==16) or (k2>=8 and k2*k2<=q<=(k2+1)**2-5)
        L.append((q,k,ok1,(q-1)**2+3,q*q-q+4))
print(L)
