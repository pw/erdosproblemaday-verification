import itertools, sys
def parts(total_max, maxpart=None):
    # all partitions (nonincreasing tuples of positive ints) with sum<=total_max
    out=[]
    def rec(prefix, remaining, mx):
        if prefix: out.append(tuple(prefix))
        for p in range(min(mx,remaining),0,-1):
            rec(prefix+[p], remaining-p, p)
    rec([], total_max, total_max)
    return out
def formula(n,m):
    s,t=len(n),len(m); L=0
    for k in range(2,s+t+1):
        L+=max(n[i-1]+m[k-i-1]-1 for i in range(1,s+1) if 1<=k-i<=t)
    return L
def all_pairs(Lmax):
    ps=parts(Lmax+1)  # n_1+..: L>= ... generous
    res={}
    for n in ps:
        for m in ps:
            if len(n)+len(m)-1>Lmax: continue
            L=formula(n,m)
            if L<=Lmax: res.setdefault(L,[]).append((n,m))
    return res
if __name__=="__main__":
    Lmax=int(sys.argv[1])
    res=all_pairs(Lmax)
    for L in sorted(res):
        print(L,len(res[L]))
        with open(f"pairs_L{L}.txt","w") as f:
            for n,m in res[L]: f.write(f"{len(n)} {' '.join(map(str,n))} {len(m)} {' '.join(map(str,m))}\n")
