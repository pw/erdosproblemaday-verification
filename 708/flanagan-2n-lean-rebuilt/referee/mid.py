from fractions import Fraction as Fr
import numpy as np
# --- C_p(H) table for p>=5 (only q=2,3 enter), exact
def w3(m):
    e=0
    while m%2==0: m//=2; e+=1
    return Fr(1,2**e)
def F3(u): return sum((w3(m) for m in range(1,u+1)),Fr(0))
def G3(u): return sum((w3(m) for m in range(1,u+1) if all(c in '' for c in '') and (lambda x:(x & (x-1))==0)(m)),Fr(0))  # 3-smooth = powers of 2
def R3(u): return F3(u)-G3(u)
def B3(u):
    if u==0: return Fr(0)
    s=Fr(u); i=1
    while 2**i<2*u+2:
        s-=Fr(-(-u//2**i),2**i); i+=1
    s-=Fr(1,2**(i-1))  # tail sum_{j>=i} 2^-j * 1
    return max(Fr(0),s)
def R2(u): return Fr(max(0,u-1))
def C(H):
    c=Fr(0); i=1
    while 2**i<=H+1: c+=Fr(1,2**i)*(Fr((H+1)//2**i)-R2(H//2**i)); i+=1
    i=1
    while 3**i<=H+1: c+=Fr(1,2**i)*(B3((H+1)//3**i)-R3(H//3**i)); i+=1
    return c
print("C table H=3..9:",[str(C(H)) for H in range(3,10)])
print("min C(H) for 10<=H<=3000:",min(C(H) for H in range(10,3001)))
# check B3 against brute min over intervals (lower bound property) for small u
bad=0
for u in range(1,60):
    mn=min(sum((w3(m) for m in range(s+1,s+u+1)),Fr(0)) for s in range(0,4096))
    if B3(u)>mn: bad+=1
print("B3 lower-bound violations (u<60, shifts<4096):",bad)
# --- §3.3 chord check and (12), 2500<N<=2e6, by Omega sieve
X=2_000_000
Om=np.zeros(X+1,np.int64); isp=np.ones(X+1,bool); isp[:2]=False
for i in range(2,int(X**.5)+1):
    if isp[i]: isp[i*i::i]=False
for p in np.nonzero(isp)[0]:
    pk=int(p)
    while pk<=X: Om[pk::pk]+=1; pk*=int(p)
cumOm=np.cumsum(Om); pi=np.cumsum(isp)
N=np.arange(2501,X+1)
pN=pi[N]; p2=pi[N//2]; p3=pi[N//3]
ok12=(2*pi[N//5] >= pi[N//4]+pi[N//10])
print("(12) failures in (2500,2e6]:",int((~ok12).sum()))
res=[]
for a,b in [(3,2),(2,1)]:
    pa=pi[N//a]; pb=pi[N//b]
    # T exact as rational: T2 = 2T integer
    T2=2*(pN-pa)+ ((p2-p3) if a==3 else 0)
    D=N-pb; V=cumOm[N]-(pN-pb)
    good=np.zeros(len(N),bool)
    for k in range(1,7):
        good|= 2*((k+2)*D-V) >= (2**(k+1))*T2
    res.append(int((~good).sum()))
print("chord failures (a,b)=(3,2),(2,1):",res)
# negative control: replace T by 2T, must fail somewhere
T2=2*(pN-pi[N//2]); D=N-pN; V=cumOm[N]
good=np.zeros(len(N),bool)
for k in range(1,7): good|= 2*((k+2)*D-V) >= (2**(k+1))*T2*4
print("negative control (T x4, no prime discount) failures:",int((~good).sum()))
