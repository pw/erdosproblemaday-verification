# brute force: count vertex subsets whose induced subgraph is a single cycle (connected, 2-regular), by size.
import sys, itertools
from collections import Counter
def circ(n,ds):
    adj=[0]*n
    for v in range(n):
        for d in ds:
            w=(v+d)%n; adj[v]|=1<<w; adj[w]|=1<<v
    return n,adj
def count(n,adj):
    C=Counter()
    for mask in range(1,1<<n):
        k=bin(mask).count('1')
        if k<3: continue
        ok=True; m=mask
        while m:
            v=(m&-m).bit_length()-1; m&=m-1
            if bin(adj[v]&mask).count('1')!=2: ok=False;break
        if not ok: continue
        # connected?
        start=(mask&-mask).bit_length()-1; seen=1<<start; fr=seen
        while fr:
            nb=0; f=fr
            while f:
                v=(f&-f).bit_length()-1; f&=f-1; nb|=adj[v]
            nb&=mask&~seen; seen|=nb; fr=nb
        if seen==mask: C[k]+=1
    return dict(sorted(C.items()))
for n,ds in [(13,[1,5]),(14,[1,4,7]),(16,[1,6]),(17,[1,4]),(18,[1,3,8])]:
    print(n,ds,count(*circ(n,ds)))
