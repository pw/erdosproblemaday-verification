# Independent recomputation of the supplement's price from the formulas in the text (not from budget.py).
from mpmath import mp, mpf, ceil, floor, log, binomial
mp.dps = 60
k=16384; r=k-1
p=mpf('1.2518')/k
w2=mpf('3.76')/k**2; w3=mpf('7.52')/k**3; w4=mpf('3.66')/k**4
# ---- Lemma 5 numbers
N=6160000000; q=6563
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
print('q prime',isprime(q))
h8=[mpf(1),mpf(1),mpf(1)/2,mpf(185)/648,mpf(1)/4,mpf(9)/64,mpf(9)/64,mpf(1)/64,mpf(1)/128]
def g(n,j):
    return sum(h8[d]*binomial(n,d)*mpf(q)**(-d)*(1-mpf(1)/q)**(n-d) for d in range(j,9))
lhs3=(1-binomial(r,2)/N)*(1-mpf(1)/(q-1)-mpf(N)/q**3)*g(r,0)/q
print('k*marginal >=',lhs3*k, ' need >',k*p)
m4=mpf(k)*(k-1)/(8*q**2*binomial(k,4))*(g(r-1,1)**2+mpf(r-1)/q**2)
print('k^4*4-moment <=',m4*k**4,' need <',k**4*w4)
# other moments: 3p/r etc
print('k^2 * 3p/r',k**2*3*p/r,'<=3.76?  k^3*3p/C(r,2)',k**3*3*p/binomial(r,2))
# ---- price
def tab(e):
    starts=[-4,2,6,9,11,14,18,21]
    A=[14,17,21,25,12,18,28,46]; th=['.56','.46','.35','.28','.31','.21','.14','.09']
    idx=max(i for i,s in enumerate(starts) if e>=s)
    return mpf(A[idx]),mpf(th[idx])
U9=mpf(10)**-21
def rup(x): return ceil(x/U9)*U9
def stuff(e,i):
    x0=mpf(2)**e*i/64
    A,th=tab(e)
    h=w2/(2*x0); j=w3/(3*x0); u=w4/(4*x0)
    if e<24:
        s=rup((2*A*u**2/th)**(mpf(1)/5))
    else:
        s=mpf(19)/10*(mpf(5)/4)**int((e-24)//4)*rup((w4/x0)**(mpf(1)/3))
    return x0,A,th,h,j,u,s
def Yof(e,i):
    x0,A,th,h,j,u,s=stuff(e,i)
    # (8)
    ok8 = (2*A*h**2<=th*s) and (2*A*j**2<=th*s**3) and (2*A*u**2<=th*s**5)
    B0=4*s*(4*p+k)
    if e<24:
        z=1-th/4-16*k*h
        U0=12*(k+4)*h+36*j/s
        V0=336*h+16*h/th*18*j/s
        W=2/th*(5184*h**2/s+216*h*j/s**2+27*j**2/s**3)
        R0=4*(1+3*s)*max(h,j/s,u/s**2)*(1+24*h/(s*th))
        import os; F=mpf(os.environ.get("FAC","1")); D0=F*(U0+V0+W+R0)
        D1=F*(9+72*k*h/th)*p
        if e<11:
            d=2*z-4/A+2/A**2-4*D0
            c=4*p+B0+4*D1+42*s*k*p+(A*B0/3)*16*s*(k+1)*h
            qq=(A*B0/3)*(8*s+8*h*B0/th)
            Y=c/d+qq/c
            if not(d>0): ok8=False
        else:
            Y=(2*p+B0+D1)/(z-1/A-D0)
            if not(z-1/A-D0>0): ok8=False
            # A z0>1 check
        Y=ceil(Y*10**13)/mpf(10)**13 if Y>0 else None
        if Y is None: ok8=False
        return x0,Y,ok8,(A,th,s)
    else:
        first=(max(w2*s**-1,w3*s**-2,w4*s**-3)+12*w2/s+4*k*w2)/x0
        Y=(4*p+k*s)/(1-first)
        Y=ceil(Y*10**13)/mpf(10)**13
        return x0,Y,ok8 and first<1,(A,th,s)
# classify and integrate
runmin=None
tot={'red':mpf(0),'ord':mpf(0),'single':mpf(0)}
cnt={'red':0,'ord':0,'single':0}
bad=[]
n=0
cost=mpf(0)
for e in range(-4,72):
    for i in range(64,128):
        x0,Y,ok,par=Yof(e,i)
        n+=1
        if not ok: bad.append((e,i))
        runmin=Y if runmin is None else min(runmin,Y)
        c=runmin*(mpf(1)/i+mpf(1)/(i+1))/2
        # attribute by test used (e<11: red/(18), 11..23: ordinary (16), >=24 single (6))
        key='red' if e<11 else ('ord' if e<24 else 'single')
        tot[key]+=c; cnt[key]+=1
print('intervals',n,cnt,'bad',len(bad),bad[:5])
print({a:str(b)[:12] for a,b in tot.items()})
trunc=mpf(1000)/999*(22*p+mpf(k)/20000000)
print('trunc',trunc)
total=mpf(1)/16+sum(tot.values())+trunc
print('total',total, ' final saving (k-... ) :',(k-6)*p-total)
