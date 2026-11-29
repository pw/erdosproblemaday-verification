"""Emit tables for the C design search: Petersen cycles, per-vertex options with path-set bitmasks per ordered neighbour pair."""
import itertools, networkx as nx, sys
sys.argv=[sys.argv[0]]
exec(open('scripts/a_design_search.py').read().split("found=Counter()")[0])
order=list(range(10))
out=[]
opts={v:OPT[v] for v in P}
print(10, len(cycles))
for c in cycles: print(len(c),' '.join(map(str,c)))
for v in range(10):
    print(len(opts[v]))
    for name,size,f in opts[v]:
        row=[name.replace(' ',''),str(size)]
        for a in nbr[v]:
            for b in nbr[v]:
                if a!=b: row.append(f'{a} {b} {f(a,b)}')
        print(' '.join(row))
