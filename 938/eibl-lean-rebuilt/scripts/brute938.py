# Independent: enumerate ALL powerful numbers <= LIM (a^2 b^3, b squarefree), scan consecutive 3-APs.
import sys, numpy as np
LIM=int(float(sys.argv[1]))
from math import isqrt
def icbrt(n):
    r=int(round(n**(1/3)))
    while r**3>n: r-=1
    while (r+1)**3<=n: r+=1
    return r
B=icbrt(LIM)
sqf=np.ones(B+1,dtype=bool); sqf[0]=False
p=2
while p*p<=B:
    sqf[p*p::p*p]=False; p+=1
chunks=[]
for b in np.nonzero(sqf)[0]:
    b=int(b); A=isqrt(LIM//(b**3))
    a=np.arange(1,A+1,dtype=np.int64)
    chunks.append(a*a*(b**3))
v=np.unique(np.concatenate(chunks))
d1=np.diff(v); ap=np.nonzero(d1[:-1]==d1[1:])[0]
print("powerful<=",LIM,":",len(v))
for i in ap: print(int(v[i]),int(v[i+1]),int(v[i+2]))
