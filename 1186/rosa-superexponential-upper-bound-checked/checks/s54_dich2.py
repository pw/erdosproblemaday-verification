# independent toy test of section 2 (exact rationals): returns, order of t/h, s=1 => one coarse box, s>1 => box visits in one class mod s
from fractions import Fraction as F
from math import gcd, floor
from random import Random
from decimal import Decimal as Dc, getcontext
R=Random(54); D=2
def run(k,H,q,trials):
    lam=1
    for p in range(2,H+1):
        if all(p%r for r in range(2,p)):
            a=p
            while a*p<=k: a*=p
            lam*=a
    N=q**D; w=F(1,k**5*lam); G=F(1,k**3); ratio=1+F(1,k**4)
    getcontext().prec=90
    LR=(Dc(k**4+1)/Dc(k**4)).ln()
    def lab_y(z):
        c=floor(z/G); r=z/G-c; right=r>=F(1,2)
        dist=(1-r if right else r)*G
        v=dist*N+1
        t=(Dc(v.numerator).ln()-Dc(v.denominator).ln())/LR
        b=int(t)
        if right and abs(t-b)<Dc('1e-60') and b>0: b-=1
        return (c,right,b)
    cache={}
    def ratio_pow(b):
        if b not in cache: cache[b]=ratio**b
        return cache[b]
    cnt={'none':0,'conf':0,'rot':0}
    for _ in range(trials):
        h=R.randrange(1,k); t=[R.randrange(h) for _ in range(D)]
        if R.random()<0.4: t=[(h//gcd(h,lam))*R.randrange(gcd(h,lam))%h for _ in range(D)]
        e=[R.choice([-3,-1,0,1,2,7]) for _ in range(D)]
        c0=(q*t[0])//h+e[0]; c1=(q*t[1])//h+e[1]
        d=(c1*q+c0)%N
        if d==0: continue
        a=R.choice([0,-d,-3*d,R.randrange(N),R.randrange(N)])%N
        pts=[(a+j*d)%N for j in range(k)]
        x=[[F(n%q**i,q**i) for i in (1,2)] for n in pts]
        y=[[(lam*v)%1 for v in xx] for xx in x]
        B=[(tuple(floor(v/w) for v in x[j]),tuple(floor(y[j][i]/w*0) for i in range(D))) for j in range(k)]
        xw=[B[j][0] for j in range(k)]
        cand=[(j2-j1,j1) for j2 in range(k) for j1 in range(j2) if xw[j1]==xw[j2]]
        labs={}
        gaps=[]
        for g,j in cand:
            for m in (j,j+g):
                if m not in labs: labs[m]=(xw[m],tuple(lab_y(v) for v in y[m]))
            if labs[j]==labs[j+g]: gaps.append((g,j))
        if not gaps: cnt['none']+=1; continue
        g,j=min(gaps)
        u=[x[j+g][i]-x[j][i] for i in range(D)]
        tt=[]
        for i,qq in enumerate((q,q*q)):
            v=F(g*d,qq)-u[i]; assert v.denominator==1; tt.append(int(v)%g)
            assert y[j+g][i]-y[j][i]==lam*u[i]
        assert gcd(g,*tt)==1
        s=g//gcd(g,*[lam*z for z in tt]); assert s==1 or s>H
        box=[tuple(floor(v/G) for v in y[m]) for m in range(k)]
        if s==1: assert len(set(box))==1; cnt['conf']+=1
        else:
            assert all((m-n)%s==0 for m in range(k) for n in range(m) if box[m]==box[n]); cnt['rot']+=1
    print(k,H,lam,cnt)
run(12,3,2**61-1,1500); run(20,5,2**89-1,800)
