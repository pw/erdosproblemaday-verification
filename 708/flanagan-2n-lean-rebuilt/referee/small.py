# Own route for §3.1: B_r(N) >= R_r(N), all primes r<=N<=2500. Incremental in prime cutoff, float64; R from definition.
import numpy as np
NM=2500
isp=np.ones(NM+1,bool); isp[:2]=False
for i in range(2,51):
    if isp[i]: isp[i*i::i]=False
P=[int(p) for p in np.nonzero(isp)[0]]
lpf=np.zeros(NM+1,int)
for p in P: lpf[p::p]=p
lpf[1]=1
Ns=np.arange(NM+1)
U=Ns.astype(float).copy(); Bun=Ns.astype(float).copy()   # cutoff r=2: no primes below
om=np.zeros(NM+1,int)
cnt=0; worst=(9,0,0); bad=0; negbad=0
for r in P:
    Bc=np.maximum(Bun,0); Bc[0]=0
    w=0.5**om[1:]; 
    R=np.concatenate([[0],np.cumsum(np.where(lpf[1:]>=r,w,0))])
    F=np.concatenate([[0],np.cumsum(w)])
    Nr=np.arange(r,NM+1)
    m=Bc[Nr]-R[Nr]; cnt+=len(Nr)
    k=np.argmin(m)
    if m[k]<worst[0]: worst=(m[k],r,int(Nr[k]))
    bad+=int((m< -1e-9).sum()); negbad+=int((Bc[Nr]-F[Nr]< -1e-9).sum())  # negative control: unsifted F
    # add prime r to the cutoff
    p=r; newU=U.copy(); newB=Bun.copy(); j=1
    while True:
        pj=p**j
        h=Ns//pj; l=-(-Ns//pj)
        newU-= 0.5**j*Bc[h]
        newB-= 0.5**j*U[np.maximum(l,0)]
        if pj>=NM: 
            newB-= 0.5**j   # remaining tail j'>j: sum 2^-j' * U(1)=1  -> 2^-j
            break
        j+=1
    newU[0]=0; newB[0]=0
    U,Bun=newU,newB
    pk=p
    while pk<=NM: om[pk::pk]+=1; pk*=p
print("cuts",cnt,"violations",bad,"min margin B-R",worst,"| negative control (B vs unsifted F) violations",negbad)
