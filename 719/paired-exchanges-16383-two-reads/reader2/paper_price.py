from mpmath import mp, mpf, log, ceil
mp.dps=50
k=2**15; r=k-1
p=mpf('1.247')/k
w2=mpf('3.75')/k**2; w3=mpf('7.5')/k**3; w4=mpf('3.47')/k**4
A=mpf(17); th=mpf('0.54'); S0=mpf('1.123e-7')
def parts(t):
    x=t**5; h=w2/(2*x); j=w3/(3*x); l=w4/(4*x); s=S0/t**2
    delta=24*h/s; zeta=3*j/s**2
    ok5 = (A*h**2<=th*s) and (A*j**2<=th*s**3) and (A*l**2<=th*s**5) and 0<s<1
    z0c=(1-th/4-16*k*h)/2
    R0=2*(1+3*s)*max(h,j/s,l/s**2)*(1+delta/th)
    Q1c=6*(k+4)*h
    Kc=R0+Q1c+18*j/s+7*s*delta+(8*h/th)*18*j/s+Q1c*delta/(2*th)+18*j/(s*th)*(delta+zeta)
    D=z0c-1/A-Kc
    # C-dependent parts of z0 - K0: -1/C*(1) [z0], -8s/C, -9/(2C), -(8h/th)*6k/C, -(9/(2C))delta/(2th)
    J=1+8*s+mpf(9)/2+48*k*h/th+9*delta/(4*th)
    return D,J,ok5,s
tab=[(0.58,0.65,0.3477,13.56,0.570),(0.65,0.80,0.3601,11.22,1.039),(0.80,1,0.3691,8.57,1.116),(1,1.4,0.3720,7.08,1.683),(1.4,2,0.3731,6.08,1.784),(2,4,0.3734,5.71,3.466),(4,1000,0.3735,5.54,27.608)]
tot=mpf(0.58)**5
for a,b,d,j0,c0 in tab:
    a=mpf(a);b=mpf(b)
    D,J,ok5,s=parts(a)
    # also sample inside interval for monotonic sanity
    mon=all(parts(a*(b/a)**(mpf(i)/20))[0]>=D*(1-mpf(10)**-12) and parts(a*(b/a)**(mpf(i)/20))[1]<=J*(1+mpf(10)**-12) for i in range(21))
    print(float(a),float(b),'D(a)=%.5f (claim >%s) J(a)=%.4f (claim <=%s) ok5=%s mono=%s 5log=%.4f (c0=%s)'%(D,d,J,j0,ok5,mon,5*log(b/a),c0))
    # recompute integral contribution with claimed d,j0,c0 AND with my own D,J
    dd=mpf(d); 
    tot+= 5*k*S0/dd*(a**-2-b**-2)+p*mpf(j0)/dd*mpf(c0)
print('integral bound',tot)
Y=mpf(1000); X=Y**5; Cs=22; Ls=16000000
D,J,ok5,s=parts(Y)
print('trunc check D-J/C*>2k S0 L*/Y^2:',D-J/Cs, 2*k*S0*Ls/Y**2)
trunc=(4*Cs*p+mpf(k)/Ls)/mpf('0.99'); print('trunc cost',trunc)
fin=k-(k-6)*p+trunc+tot
print('final', k-fin, ' vs 1.002 ; extra: -(1.247) + ... ', (k-6)*p-trunc-tot)
# rho nonincreasing check at breaks: rho(x)=2kS0/d x^-7/5 + p j0/d /x ; at b of interval i vs a of next
for n in range(len(tab)-1):
    a,b,d,j0,c0=tab[n]; a2,b2,d2,j02,c02=tab[n+1]
    xb=mpf(b)**5
    f=lambda d,j0: 2*k*S0/mpf(d)*xb**(-mpf(7)/5)+p*mpf(j0)/mpf(d)/xb
    print('break',b,'rho left',float(f(d,j0)),'right',float(f(d2,j02)))
