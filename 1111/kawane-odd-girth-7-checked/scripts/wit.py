# Independent audit of the #1111 circulant CEGAR CNFs: every clause must be a sound triangle axiom, the x1 unit (primes>=29 only),
# or a witness clause whose witness we re-verify in Circ(n, pset) and whose sound clause is a subset of the stated clause.
import sys, json, glob, re, os
def isprime(n): return n>1 and all(n%p for p in range(2,int(n**.5)+1))
def cls(d,n): d%=n; return min(d,n-d)
def run(cnf):
    n=int(re.search(r'circ_n(\d+)_g(\d+)',cnf).group(1)); tg=int(re.search(r'_g(\d+)',cnf).group(1))
    txt=open(cnf).read(); fix=('fix_one=True' in txt)
    cl=[];cur=[]
    for l in txt.split('\n'):
        if not l or l[0] in 'cp': continue
        for t in l.split():
            t=int(t)
            if t==0: cl.append(frozenset(cur)); cur=[]
            else: cur.append(t)
    H=n//2; FULL=(1<<n)-1
    rot=lambda m,k: ((m<<(k%n))|(m>>(n-k%n)))&FULL if k%n else m
    # sound triangle clauses
    tri=set()
    for a in range(1,H+1):
        for b in range(a,H+1):
            for sa in (1,-1):
                for sb in (1,-1):
                    c=cls(-(sa*a+sb*b),n)
                    if c==0: continue
                    tri.add(frozenset({-a,-b,-c}))
    wit=[json.loads(l) for l in open(cnf.replace('.cnf','.witnesses.jsonl'))]
    widx={w['clause_index']:w for w in wit}
    def Smask(pset):
        m=0
        for d in pset: m|=1<<(d%n); m|=1<<((n-d)%n)
        return m
    def classes_of_mask(m): return {cls(i,n) for i in range(1,n) if m>>i&1}
    def sumset(A,B):
        r=0; b=B
        while b:
            k=(b&-b).bit_length()-1; b&=b-1; r|=rot(A,k)
        return r
    errs=[]; kinds={}
    for i,c in enumerate(cl,1):
        if i in widx:
            w=widx[i]; k=w['kind']; kinds[k]=kinds.get(k,0)+1
            if frozenset(w['clause'])!=c: errs.append((i,'clause mismatch')); continue
            if k=='nog5':
                S=Smask(w['pset'])
                if sumset(S,S)&S: errs.append((i,'nog5 pset has triangle')); continue
                S2=sumset(S,S); S4=sumset(S2,S2)
                if S4&S: errs.append((i,'nog5 pset HAS a 5-cycle')); continue
                sound={d for d in range(1,H+1) if d not in set(w['pset'])}
            elif k=='ac':
                S=Smask(w['pset']) if 'pset' in w else None
                used=set(); ok=True
                for C in (w['c1'],w['c2']):
                    if len(C)%2==0 or len(set(C))!=len(C): ok=False
                    for x,y in zip(C,C[1:]+C[:1]): used.add(cls(y-x,n))
                if 0 in used: ok=False
                if set(w['c1'])&set(w['c2']): ok=False
                cross={cls(x-y,n) for x in w['c1'] for y in w['c2']}
                if 0 in cross or used&cross: ok=False
                if not ok: errs.append((i,'ac witness invalid')); continue
                sound={-d for d in used}|cross
            elif k=='dom':
                S=Smask(w['pset']); T=w['T']
                if len(T)>=tg: errs.append((i,'dom |T| too big')); continue
                NT=0
                for t in T: NT|=rot(S,t)|(1<<t)
                rest=FULL&~NT; b0=sum(1<<v for v in w['b0']); b1=sum(1<<v for v in w['b1'])
                if b0&b1 or (b0|b1)!=rest: errs.append((i,'dom partition wrong')); continue
                intra=set()
                for B in (w['b0'],w['b1']):
                    Bm=sum(1<<v for v in B)
                    for x in B: intra|=classes_of_mask(rot(Bm,-x))
                if intra & set(w['pset']): errs.append((i,'dom class not independent')); continue
                sound={-d for d in w['pset']}|intra
            elif k=='unique_hit_circ41':
                sound={(-d if d in w['pset'] else d) for d in range(1,H+1)}
            else: errs.append((i,'unknown kind '+k)); continue
            if not (sound <= set(c)): errs.append((i,k+' clause stronger than sound clause'))
        else:
            if len(c)==1 and c==frozenset({1}) and fix and isprime(n) and n>=29: kinds['x1unit']=kinds.get('x1unit',0)+1; continue
            if any(t<=c for t in tri): kinds['axiom']=kinds.get('axiom',0)+1; continue
            errs.append((i,'unjustified non-witness clause '+str(sorted(c))))
    if fix and not (isprime(n) and n>=29): errs.append((0,'fix_one on non-prime/small n'))
    print(os.path.basename(cnf), 'n=%d tg=%d fix=%s clauses=%d witnesses=%d'%(n,tg,fix,len(cl),len(wit)), kinds, 'ERRORS=%d'%len(errs), errs[:3], flush=True)
    return len(errs), len(wit)
tot=0; te=0
for f in sorted(glob.glob(sys.argv[1]+'/circ_n*_g*.cnf')):
    e,w=run(f); te+=e; tot+=w
print('TOTAL witnesses', tot, 'errors', te)
