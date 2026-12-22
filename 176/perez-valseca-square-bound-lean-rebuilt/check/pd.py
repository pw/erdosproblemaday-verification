import numpy as np, sys
from fractions import Fraction
def params(k):
    t={3:(5,3,0,2),5:(10,3,0,2),7:(18,13,1,4),9:(10,7,1,4)}
    if k in t: return t[k],True
    if 11<=k<=183: return (k-1,k,0,k-3),False
    if 185<=k<=201 or k==205: return (k-2,(3*k-1)//2,0,(3*k-13)//2),False
def build(k):
    n=k*k; h=(k+1)//2
    (b,c,e,w),short=params(k)
    G=np.zeros((n,n),dtype=object)
    Gi=np.zeros((n,n),dtype=np.int64)
    # A
    for d in range(1,k+1):
        for a in range(0,n-(k-1)*d):
            idx=[a+j*d for j in range(k)]
            for i in idx:
                for j in idx: Gi[i,j]+=1
    A=Gi.copy()
    Bm=np.zeros((n,n),dtype=np.int64)
    idx=[j*(k+1) for j in range(k)]
    assert idx[-1]<n
    for i in idx:
        for j in idx: Bm[i,j]+=1
    v=[min(i+1+e,b,n-i+e)+(c if i%h==0 else 0) for i in range(n)]
    M=sum(v)
    D=np.diag(np.array(v,dtype=np.int64))
    if short:
        P=k**3+k+w
        Q=M*(2*A+w*Bm)-P*D
    else:
        assert M==k**3+k+w+1,(M,k**3+k+w+1)
        Q=2*A+w*Bm-D
    return Q
def pd_exact(Q):
    n=Q.shape[0]
    # exact LDL via fractions on python ints (Bareiss-free: fraction elimination)
    M=[[Fraction(int(x)) for x in row] for row in Q]
    mn=None
    for j in range(n):
        p=M[j][j]
        if p<=0: return False,float(p),j
        if mn is None or p<mn: mn=p
        for i in range(j+1,n):
            if M[i][j]!=0:
                f=M[i][j]/p
                Mi=M[i];Mj=M[j]
                for l in range(j,n):
                    Mi[l]-=f*Mj[l]
    return True,float(mn),n
for k in ([int(x) for x in sys.argv[1:]] if __name__=="__main__" else []):
    Q=build(k)
    ev=np.linalg.eigvalsh(Q.astype(float))
    ok,mn,_=pd_exact(Q) if k<=11 else (None,None,None)
    print("k",k,"n",k*k,"min eig (float)",ev[0],"exact PD",ok,"min pivot",mn,flush=True)
