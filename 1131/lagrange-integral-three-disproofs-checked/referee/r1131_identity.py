# Seat R: independent check of Rohan's Step 1 (root localisation) and Lemma (2 - I = C0 S0 + C2 S2), mpmath 60 digits.
import mpmath as mp, sympy as sp, sys
mp.mp.dps=60
def leg(m,x):
    if m<0: return mp.mpf(0)
    p0,p1=mp.mpf(1),x
    if m==0: return p0
    for k in range(1,m): p0,p1=p1,((2*k+1)*x*p1-k*p0)/(k+1)
    return p1
def dleg(m,x):  # derivative via (x^2-1)P_m' = m(xP_m - P_{m-1}); fallback at +-1
    if m<=0: return mp.mpf(0)
    if abs(abs(x)-1)<mp.mpf(10)**-50: return (x**(m+1))*m*(m+1)/2
    return m*(x*leg(m,x)-leg(m-1,x))/(x*x-1)
def legzeros(m):
    import numpy as np
    zs=sorted(mp.findroot(lambda t: leg(m,t), mp.mpf(float(g))) for g in np.polynomial.legendre.leggauss(m)[0])
    assert all(b-a>mp.mpf(10)**-20 for a,b in zip(zs,zs[1:])) and len(zs)==m
    return zs
def om(n,b,x): return leg(n,x)+(b-1)*leg(n-2,x)-b*leg(n-4,x)
def dom(n,b,x): return dleg(n,x)+(b-1)*dleg(n-2,x)-b*dleg(n-4,x)
def nodes(n,b):
    ys=legzeros(n-1)
    xs=[mp.mpf(-1)]
    for a,c in zip(ys[:-1],ys[1:]):
        fa,fc=om(n,b,a),om(n,b,c)
        assert fa*fc<0, ('no sign change',n,b)
        xs.append(mp.findroot(lambda t: om(n,b,t),(a,c),solver='anderson'))
    xs.append(mp.mpf(1)); return xs
def I_of(xs):
    n=len(xs); t,w=zip(*[(mp.mpf(a),mp.mpf(b)) for a,b in zip(*__import__('numpy').polynomial.legendre.leggauss(1))]) if False else (None,None)
    # Gauss-Legendre with n+2 points in mpmath (exact for degree 2n-2)
    m=n+2; T=[]; 
    for r in legzeros(m): T.append((r, 2/((1-r*r)*dleg(m,r)**2)))
    tot=mp.mpf(0)
    for t,w in T:
        s=mp.mpf(0)
        for k,xk in enumerate(xs):
            lk=mp.fprod([(t-xj)/(xk-xj) for j,xj in enumerate(xs) if j!=k]); s+=lk*lk
        tot+=w*s
    return tot
def C0(n,b): return (2*(1-b)*(2*n-1)+b*(2*n-1)*(2*n-3))/mp.mpf(n*(n-1)) - (b*(2*n-3)*(2*n-5)+2*b*(1-b)*(2*n-5))/mp.mpf((n-2)*(n-3))
def C2(n,b): return 6*b*(2*n-1)*(2*n-3)*(2*n-5)/mp.mpf(n*(n-1)*(n-2)*(n-3))
worst=0
for b in [mp.mpf(1)/9, mp.mpf('0.05'), mp.mpf('0.2'), mp.mpf(0)]:
    for n in range(5,15):
        xs=nodes(n,b); I=I_of(xs)
        S0=mp.fsum(1/dom(n,b,x)**2 for x in xs); S2=mp.fsum(x*x/dom(n,b,x)**2 for x in xs)
        lhs=2-I; rhs=C0(n,b)*S0+C2(n,b)*S2
        bad=C0(n,b)*S0+C2(n,b)*S2*mp.mpf('0.9')  # negative control: perturb C2 by 10%
        d=abs(lhs-rhs); worst=max(worst,d) if b!=0 else worst
        extra=('lobatto 2/(2n-1) diff %.1e'%float(abs(lhs-mp.mpf(2)/(2*n-1)))) if b==0 else ''
        print('b=%s n=%2d 2-I=%s |lhs-rhs|=%.2e negctl|lhs-bad|=%.2e n(2-I)=%s %s'%(mp.nstr(b,4),n,mp.nstr(lhs,20),float(d),float(abs(lhs-bad)),mp.nstr(n*lhs,10),extra),flush=True)
print('worst identity residual (b!=0):',mp.nstr(worst,5))
m=sp.Symbol('m'); bb=sp.Rational(1,9); nn=m+5
c0=sp.together(sp.simplify((2*(1-bb)*(2*nn-1)+bb*(2*nn-1)*(2*nn-3))/(nn*(nn-1)) - (bb*(2*nn-3)*(2*nn-5)+2*bb*(1-bb)*(2*nn-5))/((nn-2)*(nn-3))))
print('C0(m+5,1/9) =',sp.factor(c0))
print('arctan bound', sp.Rational(3,4)-sp.Rational(1,3)*sp.Rational(3,4)**3+sp.Rational(1,5)*sp.Rational(3,4)**5, 3-sp.Rational(73,24)*sp.Rational(3363,5120), 'c(1/9)=',mp.nstr(3-mp.mpf(73)/24*mp.atan(mp.mpf(3)/4),15))
