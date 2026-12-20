# Independent recomputation of ewr8qv (paired exchanges, 8bccbc3) constants from the paper text.
from mpmath import mp, mpf, binomial, log, exp
import sys
mp.dps=60
k=mpf(sys.argv[1]) if len(sys.argv)>1 else mpf(32768)
q=mpf(13367); N=mpf(35800000000); r=k-1
hz=[mpf(1),mpf(1),mpf(1)/2,mpf(5)/18*mpf(37)/36,mpf(1)/4,mpf(1)/16,mpf(1)/32]
def g(n,j):
    return sum(hz[d]*binomial(n,d)*q**(-d)*(1-1/q)**(n-d) for d in range(j,7))
P1=(1-binomial(r,2)/N)*(1-1/(q-1)-N/q**3)*g(r,0)/q
print("(1) k*Pprelim =",k*P1, ">1.2473?",k*P1>mpf('1.2473'))
rhs2=k*(k-1)/(8*q**2)*(g(r-1,1)**2+(r-1)/q**2)
print("(2) k^4 w4 =",rhs2/binomial(k,4)*k**4)
p=mpf('1.247')/k
print("k^2*3p/r=",3*p/r*k**2," k^3*3p/C(r,2)=",3*p/binomial(r,2)*k**3)
w2=mpf('3.75')/k**2; w3=mpf('7.5')/k**3; w4=mpf('3.47')/k**4
A=mpf(17); th=mpf('0.54'); S0=mpf('1.123e-7')
def DJ(t):
    x=t**5; h=w2/(2*x); j=w3/(3*x); l=w4/(4*x); s=S0/t**2
    de=24*h/s; ze=3*j/s**2
    R0=2*(1+3*s)*max(h,j/s,l/s**2)*(1+de/th)
    D=(1-th/4-16*k*h)/2-1/A-(R0+6*(k+4)*h+18*j/s+7*s*de+8*h/th*18*j/s+6*(k+4)*h*de/(2*th)+18*j/(s*th)*(de+ze))
    J=1+8*s+mpf(9)/2+48*k*h/th+9*de/(4*th)
    return D,J,h,j,l,s
t=mpf('0.58'); D,J,h,j,l,s=DJ(t)
print("(5):",A*h**2<=th*s, A*j**2<=th*s**3, A*l**2<=th*s**5, " ratios",A*h**2/(th*s),A*j**2/(th*s**3),A*l**2/(th*s**5))
tab=[('0.58','0.65','0.3477','13.56','0.570'),('0.65','0.80','0.3601','11.22','1.039'),('0.80','1','0.3691','8.57','1.116'),('1','1.4','0.3720','7.08','1.683'),('1.4','2','0.3731','6.08','1.784'),('2','4','0.3734','5.71','3.466'),('4','1000','0.3735','5.54','27.608')]
tot=mpf('0.58')**5; prev=None
for a,b,d,j0,c0 in tab:
    a,b,d,j0,c0=map(mpf,(a,b,d,j0,c0))
    D,J,_,_,_,_=DJ(a)
    ok=(D>d, J<=j0, 5*log(b/a)<c0)
    C=(2*k*(S0/a**2)/p+j0)/d   # C at left endpoint (largest s)
    rho_a=2*k*S0/d*(a**5)**(-mpf(7)/5)+p*j0/d/a**5
    rho_b=2*k*S0/d*(b**5)**(-mpf(7)/5)+p*j0/d/b**5
    print(f"[{a},{b}) D={float(D):.6f} J={float(J):.4f} 5log={float(5*log(b/a)):.4f} ok={ok} rho(a)={float(rho_a):.5f} rho(b-)={float(rho_b):.6f}")
    tot+=5*k*S0/d*(a**-2-b**-2)+p*j0/d*c0
print("integral bound",tot," <0.239197?",tot<mpf('0.239197'))
Y=mpf(1000); D,J,_,_,_,_=DJ(Y); Cs=22; Ls=mpf(16000000)
print("trunc:",D-J/Cs, ">", 2*k*S0*Ls/Y**2, D-J/Cs>2*k*S0*Ls/Y**2)
tc=(4*Cs*p+k/Ls)/mpf('0.99'); print("trunc cost",tc, tc<mpf('0.005452'))
fin=-mpf('1.247')+6*p+mpf('0.005452')+mpf('0.239197'); print("final excess",fin, fin< -mpf('1.002'))
fin2=-k*P1+6*p+tc+tot; print("final using actual values", fin2)
