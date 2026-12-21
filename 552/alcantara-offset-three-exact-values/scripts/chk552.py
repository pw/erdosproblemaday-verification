# independent arithmetic check of PROOF.md sections 5, 6, 8 (graph-theoretic steps checked by hand separately)
from math import sqrt, isqrt, floor, ceil
from fractions import Fraction as Q
def thm1_interval(d):
    m=d-1; N=d*d-d+4; r=3
    u=sqrt(d); L=sqrt(m+r)
    smax=((2*d+7)+sqrt((2*d+7)**2+4*N*(d-7)))/2
    S0=u**3+u**2-3*u
    hmax=N*(6+L)/(d+L); H0=u**3+5*u**2
    ok=(smax<=S0+1e-9) and (hmax<=H0+1e-9)
    T=2*(N-S0)+4*H0
    Fup=-d+(2*S0-3*d)/(2*m)+3*(T-9*d)/(8*m*m)+135*N/(16*m*m*(m-3))
    Flo=-d-3*d/(2*m)-27*d/(8*m*(m-3))
    return ok,Flo/sqrt(m),Fup/sqrt(m),smax,S0,hmax,H0
bad=[];minmargin=9
cnt=0
for d in range(64,400001,2):
    k=isqrt(d)
    if k%2: continue                      # hypothesis: k even, k^2<=d<=(k+1)^2-5
    if d>(k+1)**2-5: continue
    cnt+=1
    ok,lo,up,*_=thm1_interval(d)
    # odd integers strictly between lo and up?
    a=floor(lo)+1
    odd=[x for x in range(a-2,a+4) if x%2 and lo<x<up]
    if not ok or odd: bad.append((d,ok,lo,up,odd))
print('Thm1: d tested',cnt,'failures',len(bad),bad[:5])
# show one sample
print(thm1_interval(64)[:3],thm1_interval(100)[:3])
# also the sanity that the hypothesis is needed: which even d>=64 are NOT excluded (contain an odd sigma)?
notex=[d for d in range(64,400,2) if not(isqrt(d)%2==0 and d<=(isqrt(d)+1)**2-5)]
live=0
for d in notex:
    ok,lo,up,*_=thm1_interval(d); 
    if any(x%2 and lo<x<up for x in range(floor(lo)-2,floor(up)+3)): live+=1
print('control: even d>=64 outside hypothesis where an odd sigma survives:',live,'of',len(notex))
# d=16 section
N=244;m=15;d=16
print('d16 lower',float(Q(-179,10)),'-5*sqrt15',-5*sqrt(15),' upper',float(Q(-1006487,86400)),'-3sqrt15',-3*sqrt(15))
Fl=-16-Q(48,30)-Q(27*16,8*15*12); Fu=-16+Q(136-48,30)+Q(3*(738-144),8*15**2)+Q(5*(680+12*N-432),16*15**3)+Q(35*81*N,128*15**3*12)
print(Fl,float(Fl),Fu,float(Fu),'in sigma:',float(Fl)/sqrt(15),float(Fu)/sqrt(15))
