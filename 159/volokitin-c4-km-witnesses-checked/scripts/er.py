# Build ER_q polarity graphs myself (q=3,4,5,7,8,9), controls, and ER-derived graphs.
import sys, os, itertools, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g6 import g6_decode, write_mat
R = os.path.expanduser('~/MathDyad/subs-1211/R159/')
def field(q):
    # returns (elements list, add, mul) ; prime q or q in {4,8,9}
    if q in (2,3,5,7,11,13):
        return list(range(q)), (lambda a,b:(a+b)%q), (lambda a,b:(a*b)%q)
    if q in (4,8):
        k = {4:2, 8:3}[q]; poly = {4:0b111, 8:0b1011}[q]
        def mul(a,b):
            r=0
            for i in range(k):
                if (b>>i)&1: r ^= a<<i
            for i in range(2*k-2, k-1, -1):
                if (r>>i)&1: r ^= poly<<(i-k)
            return r
        return list(range(q)), (lambda a,b:a^b), mul
    if q == 9:  # GF(3)[i]/(i^2+1)
        els=[(a,b) for a in range(3) for b in range(3)]
        enc=lambda t:t[0]+3*t[1]; dec=lambda x:(x%3,x//3)
        add=lambda x,y: enc(((dec(x)[0]+dec(y)[0])%3,(dec(x)[1]+dec(y)[1])%3))
        def mul(x,y):
            a,b=dec(x); c,d=dec(y); return enc(((a*c-b*d)%3,(a*d+b*c)%3))
        return list(range(9)), add, mul
def ER(q):
    F, add, mul = field(q)
    pts=[]
    for v in itertools.product(F, repeat=3):
        if v==(0,0,0): continue
        # normalise: first nonzero coordinate = 1
        fz=[c for c in v if c][0]
        if fz==1: pts.append(v)
    assert len(pts)==q*q+q+1
    n=len(pts); A=[[0]*n for _ in range(n)]
    dot=lambda x,y: add(add(mul(x[0],y[0]),mul(x[1],y[1])),mul(x[2],y[2]))
    for i in range(n):
        for j in range(i+1,n):
            if dot(pts[i],pts[j])==0: A[i][j]=A[j][i]=1
    absl=[i for i in range(n) if dot(pts[i],pts[i])==0]
    return A, pts, absl
def induced(A, keep):
    return [[A[i][j] for j in keep] for i in keep]
def mis(A, tag):
    p = R+'mats/'+tag+'.mat'; write_mat(A, p)
    out = subprocess.run(['bash','-c',f'ulimit -v 8000000; exec timeout 1800 nice -n 19 {R}scripts/mis < {p}'],capture_output=True,text=True).stdout
    l1,l2 = out.strip().split('\n')[:2]
    return l1.split(' C4free=')[1], int(l2.split('alpha=')[1].split()[0]), l1.split()[1], l1.split()[2]
if __name__=='__main__':
    res={}
    for q in (3,4,5,7,8,9):
        A,pts,absl=ER(q); c4,a,e,d=mis(A,f'ER{q}')
        print(f'ER_{q}: n={len(A)} {e} {d} abs={len(absl)} C4free={c4} alpha={a}', flush=True)
        res[q]=(A,pts,absl)
    # ER_q minus closed neighbourhood of one vertex of each type
    for q in (7,8,9):
        A,pts,absl=res[q]; n=len(A)
        seen=set()
        for v in range(n):
            typ=('abs' if v in absl else 'nonabs', sum(A[v][w] for w in absl))
            if typ in seen: continue
            seen.add(typ)
            keep=[w for w in range(n) if w!=v and not A[v][w]]
            B=induced(A,keep); c4,a,e,d=mis(B,f'ER{q}_minusN_{v}')
            print(f'ER_{q} - N[v], v type {typ}: n={len(B)} {e} {d} C4free={c4} alpha={a}', flush=True)
