from math import sqrt,floor
# d=16 polynomial: (246-p)(16p-1464)^2 - 18p(244-p)(p-2) >0 for integer 124<=p<=244
print('d16 poly min over p:',min((246-p)*(16*p-1464)**2-18*p*(244-p)*(p-2) for p in range(124,245)))
# also direct: reproduce s,h bounds
N=244;d=16;L=sqrt(18)
print('smax',((2*d+7)+sqrt((2*d+7)**2+4*N*(d-7)))/2,'hmax',N*(6+L)/(d+L))
# Theorem 2: m even >=100, r=5
bad=[];cnt=0
for m in range(100,400001,2):
    sm=sqrt(m)
    j=floor(sm/4)  # candidates j with 2j+12/sm < sm/2 < 2j+1-12/sm
    hyp=any(2*jj+12/sm< sm/2 <2*jj+1-12/sm for jj in range(max(0,int(sm/4)-2),int(sm/4)+3))
    if not hyp: continue
    cnt+=1
    N=m*m+m+6; d=m+1; L=sqrt(m+5)
    s=min(N*(3+L)/(d+L), m**1.5+5*m)
    Tmax=20*N; Tmin=0
    # F = -m/2-3+1/(2m)+s/m+3(T-25d)/(8m^2)+E,  |E|<=625N/(16 m^2 (m-5))
    E=625*N/(16*m*m*(m-5))
    Fup=-m/2-3+1/(2*m)+s/m+3*(Tmax-25*d)/(8*m*m)+E
    Flo=-m/2-3+1/(2*m)+0+3*(0-25*d)/(8*m*m)-E
    lo,up=Flo/sm,Fup/sm
    odd=[x for x in range(floor(lo)-2,floor(up)+3) if x%2 and lo<x<up]
    if odd: bad.append((m,lo,up,odd))
print('Thm2 m tested',cnt,'failures',len(bad),bad[:3])
print('relative density check Thm1 over d<=10^6 even:',sum(1 for d in range(64,10**6,2) if __import__('math').isqrt(d)%2==0 and d<=(__import__('math').isqrt(d)+1)**2-5)/ (10**6/2))
