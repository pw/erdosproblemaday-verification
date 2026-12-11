# CNF: K4-free graph on N vertices in which every k-subset contains a triangle (i.e. alpha_tri <= k-1).
# UNSAT  <=>  f_{3,4}(N) >= k.  Optional sound symmetry breaking (Codish et al. sb_l, consecutive rows).
import sys, itertools
N=int(sys.argv[1]); k=int(sys.argv[2]); sb=sys.argv[3]=='sb'
e={}; nv=0
for i,j in itertools.combinations(range(N),2): nv+=1; e[(i,j)]=nv
E=lambda a,b: e[(min(a,b),max(a,b))]
cl=[]
for q in itertools.combinations(range(N),4): cl.append([-E(a,b) for a,b in itertools.combinations(q,2)])
t={}
for tr in itertools.combinations(range(N),3):
    nv+=1; t[tr]=nv
    for a,b in itertools.combinations(tr,2): cl.append([-nv, E(a,b)])
for S in itertools.combinations(range(N),k): cl.append([t[tr] for tr in itertools.combinations(S,3)])
if sb:
    for i in range(N-1):
        cols=[c for c in range(N) if c not in (i,i+1)]
        prev=None
        for c in cols:
            a,b=E(i,c),E(i+1,c)
            # constraint: prefix-equal -> a <= b
            cl.append(([-prev] if prev else [])+[-a,b])
            nv+=1; q=nv   # q <-> prev & (a<->b)
            if prev: cl.append([-q,prev])
            cl.append([-q,-a,b]); cl.append([-q,a,-b])
            cl.append(([-prev] if prev else [])+[a,b,q]); cl.append(([-prev] if prev else [])+[-a,-b,q])
            prev=q
print(f'p cnf {nv} {len(cl)}'); print('\n'.join(' '.join(map(str,c))+' 0' for c in cl))
