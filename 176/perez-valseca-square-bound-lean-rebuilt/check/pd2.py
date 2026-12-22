import numpy as np, scipy.sparse as sp, sys, time
from pd import params
def build(k):
    n=k*k; h=(k+1)//2
    (b,c,e,w),short=params(k); assert not short
    rows=[];cols=[];P=0
    for d in range(1,k+1):
        for a in range(0,n-(k-1)*d):
            pass
    # vectorised: for each d, starts a=0..n-(k-1)d-1
    R=[];C=[];col=0
    for d in range(1,k+1):
        m=n-(k-1)*d
        a=np.arange(m)
        for j in range(k):
            R.append(a+j*d); C.append(col+np.arange(m))
        col+=m
    # B column
    a0=np.zeros(1,dtype=np.int64)
    for j in range(k):
        R.append(np.array([j*(k+1)])); C.append(np.array([col]))
    ncol=col+1
    U=sp.csr_matrix((np.ones(sum(len(r) for r in R)),(np.concatenate(R),np.concatenate(C))),shape=(n,ncol))
    wts=np.ones(ncol)*2.0; wts[-1]=float(w)
    Q=(U@sp.diags(wts)@U.T).toarray()
    v=np.array([min(i+1+e,b,n-i+e)+(c if i%h==0 else 0) for i in range(n)],dtype=float)
    assert int(v.sum())==k**3+k+w+1
    Q[np.diag_indices(n)]-=v
    return Q
for k in map(int,sys.argv[1:]):
    t=time.time(); Q=build(k); ev=np.linalg.eigvalsh(Q); print("k",k,"n",k*k,"min eig",ev[0],"secs",round(time.time()-t),flush=True)
