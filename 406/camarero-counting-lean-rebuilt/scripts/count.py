import sys, time
def tern_clean_full(m):
    while m:
        m,r=divmod(m,3)
        if r==2: return False
    return True
# (1) N(X) for u=1, X up to 1e5: 3-adic prefix filter (lowest K digits via pow mod 3^K), then full check of survivors
K=40; M=3**K
def low_clean(v,k):
    for _ in range(k):
        v,r=divmod(v,3)
        if r==2: return False
    return True
X=100000; t=time.time(); surv=[]; full=[]
for n in range(X):
    if low_clean(pow(2,n,M), K):
        surv.append(n)
        if tern_clean_full(2**n): full.append(n)
print("u=1 exponents n<1e5 with 2^n digit-{0,1}:", full, " prefix survivors:", len(surv), f"({time.time()-t:.1f}s)")
# control: naive full check of every n<3000 gives the same set restricted
naive=[n for n in range(3000) if tern_clean_full(2**n)]
print("naive full check n<3000:", naive, " agrees:", naive==[n for n in full if n<3000])
print("negative controls (must be False):", [tern_clean_full(2**n) for n in (1,3,15)], " 2^15 base3 has 2:", '2' in __import__('numpy').base_repr(2**15,3))
import math
beta=0.577164551998456
for Xc in (2,3,9,100,1000,10000,100000):
    Nc=sum(1 for n in full if n<Xc)
    print(f"X={Xc:6d}  N(X)={Nc}  200X^beta={200*Xc**beta:.1f}  1*X^beta={Xc**beta:.2f}  N<=1*X^beta? {Nc<=Xc**beta}")
# (2) adversarial multiplier: M_K(X) = max over units u mod 3^K of #{n<X : u*2^n mod 3^K has digits in {0,1}}
def dfs_max(X,K):
    P=3**K; pw=[pow(2,n,P) for n in range(X)]; t2=[p%3 for p in pw]
    best=[0]; nodes=[0]
    def rec(k,vals,alive):
        nodes[0]+=1
        if len(alive)<=best[0]: return
        if k==K: best[0]=len(alive); return
        for t in ((1,) if k==0 else (0,1,2)):
            add=t*3**k
            nv={}; na=[]
            for n in alive:
                v=(vals[n]+add*pw[n])%P
                if (v//3**k)%3<=1: nv[n]=v; na.append(n)
            rec(k+1,nv,na)
    rec(0,{n:0 for n in range(X)},list(range(X)))
    return best[0],nodes[0]
def brute_max(X,K):
    P=3**K; b=0
    for u in range(P):
        if u%3==0: continue
        c=sum(1 for n in range(X) if all(d<=1 for d in digits(u*pow(2,n,P)%P,K)))
        b=max(b,c)
    return b
def digits(v,K):
    out=[]
    for _ in range(K): v,r=divmod(v,3); out.append(r)
    return out
for (Xb,Kb) in ((9,6),(12,7),(27,7)):
    print("control DFS vs brute force", Xb,Kb, dfs_max(Xb,Kb)[0], brute_max(Xb,Kb))
for Xs in (9,27,81,243):
    row=[]
    for Ks in (10,16,22,28):
        t=time.time(); b,nd=dfs_max(Xs,Ks); row.append(f"K={Ks}:{b}({nd} nodes,{time.time()-t:.0f}s)")
        if time.time()-t>120: break
    print(f"X={Xs}: max_u count upper bounds", ' '.join(row), f" X^beta={Xs**beta:.2f} 2X^a0={2*Xs**0.630929753571457:.2f}")
    sys.stdout.flush()
