# Check (6): min over shifts s of sum_{m=s+1}^{s+N} w_r(m) >= R_r(N) for all primes r<=N<=NMAX.
# Exact integers (weights scaled by 2^SC). Shifts: all s in [0,S) plus windows near T targeted smooth X up to 1e15.
import numpy as np, sys, math
NMAX=int(sys.argv[1]); S=int(sys.argv[2]); NEG=len(sys.argv)>3; SC=52
def primes_upto(n):
    s=np.ones(n+1,bool); s[:2]=False
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=False
    return [int(p) for p in np.nonzero(s)[0]]
P=primes_upto(NMAX)
lpf=np.zeros(NMAX+1,np.int64)
for p in P: lpf[p::p]=p
lpf[1]=1
X=set()
for a in range(0,50):
  for b in range(0,25):
    for c in range(0,12):
      v=2**a*3**b*5**c
      if 10**6<v<10**15: X.add(v)
lcm=1
for k in range(1,36): lcm=lcm*k//math.gcd(lcm,k)
X=sorted(X)[::25]+[t*lcm for t in range(1,40) if t*lcm<9*10**18//1000]
X=[x for x in X if x<4*10**15]
T=np.array([np.arange(x-NMAX,x+NMAX+1) for x in X],dtype=np.int64)
L=S+NMAX+2
om=np.zeros(L,np.int64); omT=np.zeros(T.shape,np.int64)
added=0; worst=(9e9,0,0); bad=0; checked=0; negfail=0
for r in P:
    for q in [q for q in P if added<=P.index(q)<P.index(r)]:
        pk=q
        while pk<=4*10**15:
            if pk<L: om[pk::pk]+=1
            omT+= (T%pk==0)
            pk*=q
        added+=1
    w=np.zeros(L,np.int64); w[1:]=np.left_shift(np.int64(1),np.maximum(SC-om[1:],0)); w[1:][om[1:]>SC]=0
    pre=np.concatenate([[0],np.cumsum(w[1:])])
    wT=np.left_shift(np.int64(1),np.maximum(SC-omT,0)); wT[omT>SC]=0
    preT=np.concatenate([np.zeros((len(T),1),np.int64),np.cumsum(wT,axis=1)],axis=1)
    sel=(lpf[1:]>=r) if not NEG else np.ones(NMAX,bool)   # NEG: unsifted F_r(N) -- should fail
    Rpre=np.concatenate([[0],np.cumsum(np.where(sel,w[1:NMAX+1],0))])
    for N in range(r,NMAX+1):
        mn=min(int((pre[N:N+S]-pre[:S]).min()), int((preT[:,N:]-preT[:,:-N]).min()))
        marg=(mn-int(Rpre[N]))/2**SC; checked+=1
        if marg<0:
            bad+=1
            if bad<=3: print("violation r",r,"N",N,"margin",marg)
        if marg<worst[0]: worst=(marg,r,N)
print("NEG" if NEG else "POS","NMAX",NMAX,"S",S,"targets",len(T),"pairs",checked,"violations",bad,"min margin",worst)
