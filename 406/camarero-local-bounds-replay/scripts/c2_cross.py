# Seat C: independent small-scale cross-check of the submitter's frontier program.
# Own semantics: deepest depth k such that some unit u mod 3^k has >= c exponents n in [0,W) with u*2^n mod 3^k
# having all k digits in {0,1}.  (Max over all starts a is the same as max over units u, since 2 generates units.)
import subprocess, sys, math
def deepest(X,c,Kmax):
    P=3**Kmax; pw=[pow(2,n,P) for n in range(X)]
    best=[0]
    def rec(k,vals,alive):
        if len(alive)<c: return
        if k>best[0]: best[0]=k
        if k==Kmax: return
        add=3**k
        for t in ((1,) if k==0 else (0,1,2)):
            nv={}; na=[]
            for n in alive:
                v=(vals[n]+t*add*pw[n])%P
                if (v//add)%3<=1: nv[n]=v; na.append(n)
            rec(k+1,nv,na)
    rec(0,{n:0 for n in range(X)},list(range(X)))
    return best[0]
def frontier_leaves(W,c,H):
    B=(W-1)//2; K=1
    while 3**(K-1)<B: K+=1
    D=max(K,min(H,K+3)); D=min(D,H)
    out=subprocess.run(['nice','-n','19','./frontier',str(K),str(B),str(c),str(D),str(H),'1'],capture_output=True,text=True,timeout=600)
    if out.returncode: return f"ERR {out.stderr.strip()[:80]}"
    return sum(1 for l in out.stdout.splitlines() if l.startswith('leaf'))
for W,c in ((81,3),(243,3),(243,4),(729,4),(2187,4),(2187,5)):
    d=deepest(W,c,40)
    if d>=40: print(W,c,"deepest >= 40 (no threshold within 40)"); continue
    r=[(H,frontier_leaves(W,c,H)) for H in (d-1,d,d+1) if H>=1]
    print(f"W={W} c={c}: own DFS says max>=c up to width {d}, fails at {d+1}; frontier leaves at H=(d-1,d,d+1): {r}")
    sys.stdout.flush()
