# t* = largest t with uR + wW - t D positive definite (float64, numpy), for the plus and minus blocks
import sys, numpy as np
k=int(sys.argv[1]); n=k*k; z=n//2
if k<11: raise SystemExit
b,e,c,term=k-1,0,k,k-3
raw=np.array([min(b,i+1+e,n-i+e)+(c if i%((k+1)//2)==0 else 0) for i in range(n)],float)
R=np.zeros((n,n))
for d in range(1,k+1):
    for a in range(0,n-(k-1)*d):
        idx=[a+r*d for r in range(k)]
        R[np.ix_(idx,idx)]+=1
Wv=np.array([1.0 if i%(k+1)==0 else 0 for i in range(n)])
A=2*R+term*np.outer(Wv,Wv)
s=1/np.sqrt(raw)
B=A*s[:,None]*s[None,:]
print(k, "t* =", np.linalg.eigvalsh(B)[0])
