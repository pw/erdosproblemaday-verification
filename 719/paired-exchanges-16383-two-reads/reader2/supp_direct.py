# Direct (non-linearised) check of (16),(18),(6) at the certificate parameters, exact rational on decimals via mpmath 60 digits
exec(open('supp_price.py').read().split('# classify and integrate')[0].replace("print(","(lambda *a,**k:None)("))
from mpmath import mpf
def direct(e,i):
    x0,Y,ok,(A,th,s)=Yof(e,i)
    x0,A,th,h,j,u,s=stuff(e,i)
    B0=4*s*(4*p+k)
    z=1-th/4-16*k*h; z0=z-2*p/Y
    U=9*p/Y+12*(k+4)*h+36*j/s
    V=336*h+16*h/th*(9*k*p/(2*Y)+18*j/s)
    W=2/th*(5184*h**2/s+216*h*j/s**2+27*j**2/s**3)
    R0=4*(1+3*s)*max(h,j/s,u/s**2)*(1+24*h/(s*th))
    E0=U+V+W+R0
    C0=8*s*(1/Y+2*(k+1)*h)+8*h/th*B0/Y
    Ks=B0/Y+4*E0+42*s*k*p/Y+A*B0*C0/(3*Y)
    return x0,A,th,z0,E0,B0,Y,Ks
worst={'18':mpf(10),'16':mpf(10),'Az0':mpf(10)}
fails=[]
for e in range(-4,24):
    for i in range(64,128):
        x0,A,th,z0,E0,B0,Y,Ks=direct(e,i)
        if A*z0<=1: fails.append(('Az0',e,i))
        worst['Az0']=min(worst['Az0'],A*z0-1)
        if e<11:
            lhs=2*(z0-1/A)**2/z0; g=lhs-Ks; worst['18']=min(worst['18'],g/Ks)
            if g<=0: fails.append(('18',e,i))
        else:
            g=(z0-1/A)-(B0/Y+E0); worst['16']=min(worst['16'],g)
            if g<=0: fails.append(('16',e,i))
print('fails',fails[:5],len(fails)); print({a:float(b) for a,b in worst.items()})
# (6) direct for e>=24
mn=mpf(10)
for e in range(24,72):
    for i in range(64,128):
        x0,Y,ok,(A,th,s)=Yof(e,i)
        rhs=(max(w2*s**-1,w3*s**-2,w4*s**-3)+12*w2/s+4*k*w2)/x0+(4*p+k*s)/Y
        if not rhs<1: fails.append(('6',e,i))
        mn=min(mn,1-rhs)
print('(6) fails',len([f for f in fails if f[0]=='6']),'min slack',float(mn))
# halving Y control (a)
cnt=0
for e in (0,15,30):
    x0,A,th,z0,E0,B0,Y,Ks=direct(e,64)
print('done')
