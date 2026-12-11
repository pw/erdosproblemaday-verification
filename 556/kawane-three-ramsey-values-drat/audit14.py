# erdos 2026-12-11: independent audit of kv2a92 v3's K14 (C4, C6, K4-e) CNF (R(C4,C6,K4-e) <= 14).
# Variable map (from the file's own builder, cross-checked by (a)): edge (u<v) in row-major order, var = 3*eid + colour + 1.
# (a) file clause multiset == his builder(14) (the builder whose symmetry breaking was proved sound on 12-08)
# (b) OUR OWN enumeration: every C4 in colour 0 and every K4-e in colour 2 is an all-negative clause of the file
# (c) OUR OWN semantic check: every 6-cycle of K14 coloured 1 is refuted by unit propagation over the file's clauses
# (d) no over-constraint: every all-negative edge-only clause in colours 0/2 IS a C4 / K4-e; every clause on C6 aux
#     variables is either a forward definition (3 negated colour-1 edges forming a path s-a-b-u, + one positive aux)
#     or a pair (-z1, -z2) whose every pair of defining paths forms a 6-cycle.
import sys, itertools, collections
sys.path.insert(0, '/home/exedev/MathDyad/subs-1208/KR8/sandbox556'); import vrc
from pathlib import Path
CNF = Path(sys.argv[1]); n = 14
nv, nc, F = vrc.parse_dimacs_cnf(CNF)
print('file: vars', nv, 'clauses', nc, len(F))
# (a)
B = vrc.build_unrestricted_cnf(n, ['C4', 'C6', 'K4e'])
same = collections.Counter(tuple(sorted(c)) for c in F) == collections.Counter(tuple(sorted(c)) for c in B.clauses)
print('(a) identical clause multiset to builder(14,[C4,C6,K4e]):', same, '| builder vars', B.next_var - 1)
E = [(u, v) for u in range(n) for v in range(u + 1, n)]; eid = {e: i for i, e in enumerate(E)}
NE = len(E)
def var(u, v, c): return 3 * eid[(min(u, v), max(u, v))] + c + 1
def evc(x):  # edge-var -> (u, v, colour)
    i, c = divmod(x - 1, 3); return E[i] + (c,)
Fs = set(tuple(sorted(c)) for c in F)
# (b)
miss = 0; cnt = 0
for q in itertools.combinations(range(n), 4):
    a, b, c, d = q
    for cyc in [(a, b, c, d), (a, b, d, c), (a, c, b, d)]:
        cl = tuple(sorted(-var(cyc[i], cyc[(i + 1) % 4], 0) for i in range(4))); cnt += 1
        if cl not in Fs: miss += 1
    es = list(itertools.combinations(q, 2))
    for skip in range(6):
        cl = tuple(sorted(-var(u, v, 2) for j, (u, v) in enumerate(es) if j != skip)); cnt += 1
        if cl not in Fs: miss += 1
print('(b) own C4(colour0)+K4-e(colour2) clauses enumerated', cnt, 'missing from file', miss)
# index clauses
byneg = collections.defaultdict(list)
for k, c in enumerate(F):
    for l in c:
        if l < 0: byneg[-l].append(k)
def refuted(true_edges):
    # Horn forward chaining (linear-time unit propagation for clauses with <= 1 positive literal) from the given
    # true edge literals; True iff some clause becomes all-false. Clauses with 2+ positive literals never fire.
    T = set(true_edges); need = {}; queue = list(T)
    while queue:
        x = queue.pop()
        for k in byneg[x]:
            if k not in need: need[k] = sum(1 for l in F[k] if l < 0)
            need[k] -= 1
            if need[k] == 0:
                pos = [l for l in F[k] if l > 0]
                if not pos: return True
                if len(pos) == 1 and pos[0] not in T: T.add(pos[0]); queue.append(pos[0])
    return False
# (c) every 6-cycle in colour 1
c6 = 0; notref = 0
for S in itertools.combinations(range(n), 6):
    s0 = S[0]; rest = S[1:]
    for p in itertools.permutations(rest):
        if p[0] > p[-1]: continue  # each cycle once (fix s0, direction)
        cyc = (s0,) + p; c6 += 1
        if not refuted([var(cyc[i], cyc[(i + 1) % 6], 1) for i in range(6)]): notref += 1
print('(c) 6-cycles', c6, '(expected', 3003 * 60, ') not refuted by unit propagation:', notref)
# positive control for (c): a 5-cycle and a path P6 in colour 1 must NOT be refuted (C5/P6 are allowed in colour 1)
print('    control: C5 refuted?', refuted([var(i, (i + 1) % 5, 1) for i in range(5)]),
      '| P6 refuted?', refuted([var(i, i + 1, 1) for i in range(5)]),
      '| C4 in colour 1 refuted?', refuted([var(i, (i + 1) % 4, 1) for i in range(4)]))
# (d) over-constraint
auxdef = collections.defaultdict(list); bad = collections.Counter(); kinds = collections.Counter()
Bsb = vrc.RamseyCNF(n); Bsb.add_alo_amo(); Bsb.add_lex_min_and_degree_sb(); sbset = collections.Counter(tuple(sorted(c)) for c in Bsb.clauses)
sbmax = Bsb.next_var - 1  # aux vars used by symmetry breaking are <= sbmax
rest = collections.Counter(tuple(sorted(c)) for c in F); rest.subtract(sbset)
assert min(rest.values()) >= 0, 'file lacks some SB/ALO/AMO clause'
rest = [c for c, m in rest.items() for _ in range(m)]
print('(d) clauses beyond ALO/AMO + symmetry breaking:', len(rest), '| SB aux vars up to', sbmax)
pairs = []
for c in rest:
    aux = [l for l in c if abs(l) > NE * 3]
    if not aux:
        if any(l > 0 for l in c): bad['positive edge-only'] += 1; continue
        ed = [evc(-l) for l in c]; cols = {e[2] for e in ed}
        if len(cols) != 1: bad['mixed colour'] += 1; continue
        col = cols.pop(); vs = set(x for e in ed for x in e[:2]); deg = collections.Counter(x for e in ed for x in e[:2])
        if col == 0 and len(c) == 4 and len(vs) == 4 and set(deg.values()) == {2}: kinds['C4'] += 1
        elif col == 2 and len(c) == 5 and len(vs) == 4: kinds['K4-e'] += 1
        else: bad['edge clause not a forbidden graph'] += 1
    elif any(abs(l) <= sbmax for l in aux): bad['touches SB aux'] += 1
    elif len(aux) == 1 and aux[0] > 0 and len(c) == 4 and all(l < 0 for l in c if l != aux[0]):
        ed = [evc(-l) for l in c if l != aux[0]]
        if any(e[2] != 1 for e in ed): bad['def wrong colour'] += 1; continue
        # must be a path of length 3: find endpoints (degree-1 vertices)
        deg = collections.Counter(x for e in ed for x in e[:2])
        if sorted(deg.values()) != [1, 1, 2, 2]: bad['def not a P3 path'] += 1; continue
        auxdef[aux[0]].append(ed); kinds['C6 def'] += 1
    elif len(aux) == 2 and len(c) == 2 and all(l < 0 for l in c): pairs.append((-c[0], -c[1])); kinds['C6 pair'] += 1
    else: bad['other aux clause'] += 1
def path_vertices(ed):
    deg = collections.Counter(x for e in ed for x in e[:2]); ends = sorted(x for x in deg if deg[x] == 1)
    return set(deg), tuple(ends)
for z1, z2 in pairs:
    for p1 in auxdef[z1]:
        for p2 in auxdef[z2]:
            v1, e1 = path_vertices(p1); v2, e2 = path_vertices(p2)
            if not (e1 == e2 and len(v1 | v2) == 6): bad['pair not a 6-cycle'] += 1
    if not auxdef[z1] or not auxdef[z2]: bad['pair on undefined aux'] += 1
print('    kinds', dict(kinds), '| problems', dict(bad) or 'none')
