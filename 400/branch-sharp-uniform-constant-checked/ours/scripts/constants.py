from mpmath import mp, mpf, log, findroot, diff
mp.dps=40
def H(*w): return -sum(x*log(x) for x in w)
L2,L3,L5=log(2),log(3),log(5)
print("3/ln12 =",3/log(12))
# version 1 (1.317 section) digit sets
e1=H(mpf('0.971'),mpf('0.029'))/L2+H(mpf('0.622'),mpf('0.265'),mpf('0.113'))/L3
print("entropy sum v1 =",e1,"(claim >1.0027)")
# version 2 (1.337 section)
e2=H(mpf('0.9632'),mpf('0.0368'))/L2+H(mpf('0.652'),mpf('0.251'),mpf('0.097'))/L3
print("entropy sum v2 =",e2,"(claim >1.0030)", " ternary cost mu =",mpf('0.251')+2*mpf('0.097'))
l,m,k,t,t0,t1=[mpf(x) for x in ('0.999','0.922','0.076','0.9995','0.0764','0.0762')]
q,mu=mpf('0.0368'),mpf('0.445')
C2=((1+l-t0)/2-q*(t-t0))/L2; C3=(1+m-t1-mu*(m-t0))/L3; C5=2*(1+k)/L5
print("v2: C2=",C2,"C3=",C3,"C5=",C5,"min=",min(C2,C3,C5))
print("v2 exponents: 1+t-(l+m+k)=",1+t-(l+m+k)," t-(m+k)=",t-(m+k)," 1-l=",1-l," t1-k=",t1-k," t0-t1=",t0-t1)
print("p>=7 coefficient 3/ln7 =",3/log(7))
# version 1 (1.317)
l,m,k,t,t0,t1=[mpf(x) for x in ('0.939','0.9388','0.0606','0.93865','0.0608','0.0607')]
C2=(1+l-t1)/(2*L2)-mpf('0.029')*(t-t0)/L2; C3=(1+m-t0-mpf('0.491')*(t-t0))/L3; C5=2*(1+k)/L5
print("v1: C2=",C2,"C3=",C3,"C5=",C5," det exponent l+k+m-1-t=",l+k+m-1-t)
# pure power constant
P=lambda z: log(1+z)/L2+log(1+z+z*z)/L3
c=lambda z: z*diff(P,z)
zs=findroot(lambda z: P(z)-c(z)*log(z)-1, mpf('0.15'))
print("z* =",zs," c(z*) =",c(zs))
# what if the binary costs at the 'v2' parameters are optimized: sanity of mu/q vs entropy
print("2/ln5=",2/L5)
