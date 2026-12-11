# erdos 2026-12-09: audit of kv2a92's K13 (C4,C6,C9) CNF. (a) shipped file == builder(13); (b) aux vars occur positively only in
# forward definition clauses; (c) emit builder(12) CNF for a SAT positive control.
import sys, collections
sys.path.insert(0, '/home/exedev/MathDyad/subs-1208/KR8/sandbox556'); import vrc
from pathlib import Path
nv, nc, F = vrc.parse_dimacs_cnf(Path('/home/exedev/MathDyad/subs-1208/KR8/run556b/drat_proofs_unrestricted/R_C4_C6_C9_K13_v2.cnf'))
B = vrc.build_unrestricted_cnf(13, ['C4','C6','C9'])
same = sorted(tuple(sorted(c)) for c in F) == sorted(tuple(sorted(c)) for c in B.clauses)
print('file vars', nv, 'clauses', nc, '| builder vars', B.next_var-1, 'clauses', len(B.clauses), '| identical clause multiset:', same)
NE = 3*13*12//2
pos = collections.Counter()
bad = 0
for c in F:
    p = [l for l in c if l > NE]
    if p:
        # a positive aux literal must be the ONLY positive literal, all others negative (a forward implication body -> z)
        if len(p) != 1 or any(l > 0 for l in c if l != p[0]): bad += 1
        pos[p[0]] += 1
print('aux vars', nv-NE, '| clauses with a positive aux literal', sum(pos.values()), '| of wrong shape', bad,
      '| aux vars never forced (never positive)', (nv-NE) - len(pos))
B12 = vrc.build_unrestricted_cnf(12, ['C4','C6','C9'])
with open('/home/exedev/MathDyad/subs-1209/A556/k12.cnf','w') as f:
    f.write(f'p cnf {B12.next_var-1} {len(B12.clauses)}\n')
    for c in B12.clauses: f.write(' '.join(map(str,c))+' 0\n')
print('k12 cnf written', B12.next_var-1, len(B12.clauses))
