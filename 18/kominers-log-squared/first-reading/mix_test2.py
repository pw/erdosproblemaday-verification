# Randomised test of Lemma (mix) of Kominers 2612.05754v1 on small moduli, exact expectations.
import random, itertools, math, sys
random.seed(int(sys.argv[1]))
def test(M, primes, s, supp):
    # primes: ordered list of (p,k) with prod p^k = M
    units=[c for c in range(M) if math.gcd(c,M)==1]
    E=[random.sample(range(M), random.randint(max(1,M*2//3),M)) for _ in range(s)]
    Csup=[random.sample(units, random.randint(1,min(supp,len(units)))) for _ in range(s)]
    Cw=[[random.random() for _ in cs] for cs in Csup]
    Cw=[[w/sum(ws) for w in ws] for ws in Cw]
    # exact E_C |sum C_i E_i| / M
    tot=0
    for combo in itertools.product(*[range(len(cs)) for cs in Csup]):
        pr=1; S={0}
        for i,j in enumerate(combo):
            pr*=Cw[i][j]; c=Csup[i][j]
            S={(x+c*e)%M for x in S for e in E[i]}
        tot+=pr*len(S)
    lhs=tot/M
    # alpha_i(D): max conditional prob of X_i mod D given coordinates at preceding primes
    def coord(x, idx): p,k=primes[idx]; return x % p**k
    err=0
    for idx,(p,k) in enumerate(primes):
        Hs=0
        for j in range(1,k+1):
            D=p**j; H=None
            vals=[]
            for i in range(s):
                groups={}
                for e in E[i]:
                    key=tuple(coord(e,t) for t in range(idx))
                    groups.setdefault(key,[]).append(e)
                a=max(max(sum(1 for e in g if e%D==v) for v in range(D))/len(g) for g in groups.values())
                rho=max(sum(w for c,w in zip(Csup[i],Cw[i]) if c%D==v) for v in range(D))
                vals.append((a,rho))
            H=D*vals[0][0]
            for a,rho in vals[1:]: H*=min(1,D*a*rho)
            Hs+=H
        err+=0.5*math.sqrt(Hs); werr=globals().setdefault('w',0)
        globals()['w']=werr+0.02*Hs
    we=globals()['w']; globals()['w']=0
    return lhs, 1-err, 1-we
viol=0; n=0; tight=1e9
for trial in range(300):
    M,primes=random.choice([(45,[(3,2),(5,1)]),(45,[(5,1),(3,2)]),(35,[(5,1),(7,1)]),(8,[(2,3)]),(27,[(3,3)]),(63,[(7,1),(3,2)])])
    s=random.randint(2,4)
    lhs,rhs,wrong=test(M,primes,s,6)
    if rhs>0: n+=1; tight=min(tight,lhs-rhs)
    if lhs < rhs-1e-12: viol+=1; print("VIOLATION",M,primes,s,lhs,rhs)
    if lhs < wrong-1e-12: globals().setdefault('wv',[0])[0]+=1
print("nonvacuous trials",n,"violations",viol,"min slack",round(tight,4),"wrong-bound violations",globals().get('wv',[0])[0])
