# Independent recomputation of the marked-pairs price integral (Sections 9-18), own code, floats via mpmath.
from mpmath import mp, mpf, log, floor, ceil
mp.dps=40
k=mpf(16384); p=mpf('1.2518')/k
w2,w3,w4=mpf('3.76')/k**2,mpf('7.52')/k**3,mpf('3.66')/k**4
starts=[(-4,14,'.56'),(2,17,'.46'),(6,21,'.35'),(9,25,'.28'),(11,12,'.31'),(14,18,'.21'),(18,28,'.14'),(21,46,'.09')]
def par(e):
    A,th=None,None
    for e0,a,t in starts:
        if e>=e0: A,th=mpf(a),mpf(t)
    return A,th
def up21(v): return ceil(v*mpf(10)**21)/mpf(10)**21
def bisect(ok,lo=mpf('1e-30'),hi=mpf('1e30')):
    if not ok(hi): return None
    for _ in range(200):
        mid=(lo*hi)**0.5
        if ok(mid): hi=mid
        else: lo=mid
    return hi
def Yfor(e,x0):
    h,j,u=w2/(2*x0),w3/(3*x0),w4/(4*x0)
    if e<24:
        A,th=par(e); s=up21((2*A*u**2/th)**(mpf(1)/5))
        assert 2*A*h**2<=th*s and 2*A*j**2<=th*s**3 and 2*A*u**2<=th*s**5 and s<1
        z=1-th/4-16*k*h; B0=4*s*(4*p+k)
        def E0(Y):
            U=9*p/Y+12*(k+4)*h+36*j/s
            V=336*h+16*h/th*(9*k*p/(2*Y)+18*j/s)
            W=2/th*(5184*h**2/s+216*h*j/s**2+27*j**2/s**3)
            R0=4*(1+3*s)*max(h,j/s,u/s**2)*(1+24*h/(s*th))
            return U+V+W+R0
        if e<11:
            def ok(Y):
                z0=z-2*p/Y
                if A*z0<=1: return False
                C0=8*s*(1/Y+2*(k+1)*h)+8*h/th*B0/Y
                K=B0/Y+4*E0(Y)+42*s*k*p/Y+A*B0*C0/(3*Y)
                return 2*(z0-1/A)**2/z0>K
            return bisect(ok),'red'
        else:
            def ok(Y):
                z0=z-2*p/Y
                return A*z0>1 and z0-1/A>B0/Y+E0(Y)
            return bisect(ok),'ord'
    s=mpf(19)/10*(mpf(5)/4)**floor(mpf(e-24)/4)*up21((w4/x0)**(mpf(1)/3))
    assert s<=1
    first=(max(w2*s**-1,w3*s**-2,w4*s**-3)+12*w2/s+4*k*w2)/x0
    if first>=1: return None,'single'
    return (4*p+k*s)/(1-first),'single'
cost={'red':0,'ord':0,'single':0}; runmin=mpf('inf'); bad=0
for e in range(-4,72):
    for i in range(64,128):
        x0=mpf(2)**e*i/64; x1=mpf(2)**e*(i+1)/64
        Y,kind=Yfor(e,x0)
        if Y is None: bad+=1; Y=mpf('inf')
        runmin=min(runmin,Y)
        # integral of min(1,runmin/x) over [x0,x1]
        c=runmin
        if c>=x1: I=x1-x0
        elif c<=x0: I=c*log(x1/x0)
        else: I=(c-x0)+c*log(x1/c)
        cost[kind]+=I
print('intervals without certificate',bad)
for kk,v in cost.items(): print(kk,float(v))
tot=sum(cost.values())+mpf(1)/16+mpf('0.0025025863754')
print('total incl 1/16 and truncation',float(tot),' saving k*(k-6)p/k - tot =',float((k-6)*p-tot))
