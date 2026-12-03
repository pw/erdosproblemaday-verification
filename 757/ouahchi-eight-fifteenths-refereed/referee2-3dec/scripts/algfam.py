#!/usr/bin/env python3
"""Seat D: structured adversarial families, with an EXACT certificate over all edge-subsets.
For a linear F7-free base system P on point set X, and each t, CP-SAT computes
   M(t) = min { 3|V(E')| + 4|E'| : E' subset of E(P), tau(E') >= t }
encoding tau(E') >= t explicitly: for EVERY (t-1)-subset S of X, some chosen edge misses S.
Since c >= 1, every sub-hypergraph E' of P has phi(E') >= M(tau(E')) + 2 - 15 tau(E'), so
   LB(P) = min_t  M(t) + 2 - 15 t   >= 0   certifies the theorem on ALL 2^|E(P)| sub-hypergraphs.
Base systems: STS(13) (both classes), STS(15) (PG(3,2) + random), circulants on Z_v (v<=16, one and two
orbits), AG(2,3) minus a point; F7 copies are destroyed by a MAXIMUM F7-free edge subset (CP-SAT,
several random optima).  Control: the same certificate on AG(2,3) itself (contains F7) must go negative."""
import itertools, random, sys, collections, time
from ortools.sat.python import cp_model
from pynauty import Graph, certificate

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
TLIM = 120
T0 = time.time()

def f7_copies(E):
    edges = set(frozenset(e) for e in E)
    inc = collections.defaultdict(list)
    for e in edges:
        for v in e:
            inc[v].append(e)
    out = set()
    for x, L in inc.items():
        for three in itertools.combinations(L, 3):
            arms = [tuple(e - {x}) for e in three]
            for bits in range(4):
                s = frozenset(arms[k][(bits >> k) & 1] for k in range(3))
                sc = frozenset(arms[k][1 - ((bits >> k) & 1)] for k in range(3))
                if s in edges and sc in edges:
                    out.add(frozenset(three) | {s, sc})
    return out

def linear(E):
    seen = set()
    for e in E:
        for p in itertools.combinations(sorted(e), 2):
            if p in seen:
                return False
            seen.add(p)
    return True

def solve(model, secs=120):
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 2
    s.parameters.random_seed = rng.randint(0, 10**6)
    st = s.Solve(model)
    return s, st

def max_f7_free(E, tries=3):
    cps = f7_copies(E)
    if not cps:
        return [list(E)]
    idx = {frozenset(e): i for i, e in enumerate(E)}
    outs = []
    for _ in range(tries):
        md = cp_model.CpModel(); y = [md.NewBoolVar("y%d" % i) for i in range(len(E))]
        for cp in cps:
            md.Add(sum(y[idx[e]] for e in cp) <= 4)
        w = [1000 + rng.randint(0, 9) for _ in E]
        md.Maximize(sum(wi * yi for wi, yi in zip(w, y)))
        s, st = solve(md, 60)
        assert st == cp_model.OPTIMAL
        outs.append([E[i] for i in range(len(E)) if s.Value(y[i])])
    return outs

def tau_exact(E):
    if not E:
        return 0
    X = sorted({v for e in E for v in e})
    md = cp_model.CpModel(); z = {v: md.NewBoolVar("z%d" % v) for v in X}
    for e in E:
        md.AddBoolOr([z[v] for v in e])
    md.Minimize(sum(z.values()))
    s, st = solve(md, 60); assert st == cp_model.OPTIMAL
    return int(round(s.ObjectiveValue()))

def comps(E):
    par = {}
    def f(a):
        par.setdefault(a, a)
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for a, b, c in E:
        par[f(a)] = f(b); par[f(a)] = f(c)
    return len({f(v) for e in E for v in e})

def phi(E):
    n = len({v for e in E for v in e})
    return 3 * n + 4 * len(E) + 2 * comps(E) - 15 * tau_exact(E)

def certificate_LB(E):
    """returns (LB, t*, optimiser) over all edge subsets of E"""
    X = sorted({v for e in E for v in e})
    tP = tau_exact(E)
    per = []
    for t in range(1, tP + 1):
        md = cp_model.CpModel()
        y = [md.NewBoolVar("y%d" % i) for i in range(len(E))]
        z = {v: md.NewBoolVar("z%d" % v) for v in X}
        for i, e in enumerate(E):
            for v in e:
                md.AddImplication(y[i], z[v])
        for v in X:
            md.AddBoolOr([y[i] for i, e in enumerate(E) if v in e] + [z[v].Not()])
        for S in itertools.combinations(X, t - 1):
            Ss = set(S)
            miss = [y[i] for i, e in enumerate(E) if not (Ss & set(e))]
            md.AddBoolOr(miss)
        # connectivity of the chosen sub-hypergraph: single-commodity flow on the incidence graph
        BIG = len(X)
        root = {v: md.NewBoolVar("r%d" % v) for v in X}
        md.AddExactlyOne(root.values())
        for v in X:
            md.AddImplication(root[v], z[v])
        sup = {v: md.NewIntVar(0, BIG, "s%d" % v) for v in X}
        for v in X:
            md.Add(sup[v] == 0).OnlyEnforceIf(root[v].Not())
        md.Add(sum(sup.values()) == sum(z.values()))
        fin = collections.defaultdict(list); fout = collections.defaultdict(list)
        for i, e in enumerate(E):
            for v in e:
                a = md.NewIntVar(0, BIG, "a%d_%d" % (i, v)); b = md.NewIntVar(0, BIG, "b%d_%d" % (i, v))
                md.Add(a == 0).OnlyEnforceIf(y[i].Not()); md.Add(b == 0).OnlyEnforceIf(y[i].Not())
                fout[("v", v)].append(a); fin[("e", i)].append(a)     # v -> e
                fout[("e", i)].append(b); fin[("v", v)].append(b)     # e -> v
        for v in X:
            md.Add(sum(fin[("v", v)]) + sup[v] == sum(fout[("v", v)]) + z[v])
        for i in range(len(E)):
            md.Add(sum(fin[("e", i)]) == sum(fout[("e", i)]))
        md.Minimize(3 * sum(z.values()) + 4 * sum(y))
        s, st = solve(md, TLIM)
        if st == cp_model.INFEASIBLE:
            continue          # no connected sub-hypergraph with tau >= t
        assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE), st
        import math
        M = int(round(s.ObjectiveValue())) if st == cp_model.OPTIMAL else math.ceil(s.BestObjectiveBound() - 1e-6)
        if st != cp_model.OPTIMAL:
            print("    (t=%d not proved optimal; using bound %d, incumbent %d)" % (t, M, int(round(s.ObjectiveValue()))), flush=True)
        opt = [E[i] for i in range(len(E)) if s.Value(y[i])]
        val = M + 2 - 15 * t
        per.append((val, t, st == cp_model.OPTIMAL, opt))
    allv = min(per, key=lambda r: r[0])
    nt = [r for r in per if r[1] >= 2]
    nontriv = min(nt, key=lambda r: r[0]) if nt else None
    return allv, nontriv, per

def canon(E):
    X = sorted({v for e in E for v in e}); ix = {v: i for i, v in enumerate(X)}; k = len(X)
    adj = {k + i: [ix[v] for v in e] for i, e in enumerate(E)}
    return certificate(Graph(k + len(E), adjacency_dict=adj, vertex_coloring=[set(range(k)), set(range(k, k + len(E)))]))

def random_sts(v):
    """Stinson's hill-climbing"""
    while True:
        blocks = set(); pairblock = {}
        live = {x: set(range(v)) - {x} for x in range(v)}
        need = v * (v - 1) // 6; steps = 0
        while len(blocks) < need and steps < 200000:
            steps += 1
            x = rng.choice([u for u in range(v) if live[u]])
            y, z = rng.sample(sorted(live[x]), 2)
            if z in live[y]:
                blocks.add(frozenset((x, y, z)))
                for a, b in ((x, y), (x, z), (y, z)):
                    live[a].discard(b); live[b].discard(a); pairblock[frozenset((a, b))] = frozenset((x, y, z))
            else:
                old = pairblock[frozenset((y, z))]; w = next(iter(old - {y, z}))
                blocks.discard(old)
                for a, b in ((y, w), (z, w)):
                    live[a].add(b); live[b].add(a); del pairblock[frozenset((a, b))]
                del pairblock[frozenset((y, z))]
                blocks.add(frozenset((x, y, z)))
                for a, b in ((x, y), (x, z)):
                    live[a].discard(b); live[b].discard(a); pairblock[frozenset((a, b))] = frozenset((x, y, z))
                pairblock[frozenset((y, z))] = frozenset((x, y, z))
        if len(blocks) == need:
            return [tuple(sorted(b)) for b in blocks]

def circulant(v, diffsets):
    E = set()
    for D in diffsets:
        for i in range(v):
            E.add(tuple(sorted(((i + d) % v) for d in D)))
    return sorted(E)

results = []
def run(name, P, kill=True, tries=2):
    assert linear(P)
    subs = max_f7_free(P, tries) if kill else [P]
    for j, Q in enumerate(subs):
        if kill:
            assert not f7_copies(Q)
        allv, nt, per = certificate_LB(Q)
        lb, t = allv[0], allv[1]
        cert = all(r[2] for r in per)
        n = len({v for e in Q for v in e})
        s2 = ""
        if nt:
            ph = phi(nt[3])
            s2 = "  t>=2: min_t %d at t=%d (%s) incumbent phi=%d (n,m)=(%d,%d)" % (nt[0], nt[1], "exact" if nt[2] else "BOUND", ph, len({v for e in nt[3] for v in e}), len(nt[3]))
        print("%-24s sub%d n=%2d m=%2d tau=%d  LBconn=%3d [%s]%s  t=%.0fs" % (name, j, n, len(Q), tau_exact(Q), lb,
              "certified" if cert else "NOT all t proved", s2, time.time() - T0), flush=True)
        results.append((lb if cert else None, name, j, nt[3] if nt else None, nt[0] if nt else None))

# control: AG(2,3) contains F7; the certificate must go negative without the F7 kill
AG = []
pts = [(a, b) for a in range(3) for b in range(3)]; pid = {p: i for i, p in enumerate(pts)}
for p, q in itertools.combinations(pts, 2):
    r = ((-p[0] - q[0]) % 3, (-p[1] - q[1]) % 3)
    AG.append(tuple(sorted((pid[p], pid[q], pid[r]))))
AG = sorted(set(AG))
print("AG(2,3): %d lines, F7 copies %d" % (len(AG), len(f7_copies(AG))))
run("CONTROL AG(2,3) no kill", AG, kill=False)
run("AG(2,3) F7-killed", AG, kill=True, tries=3)
run("AG(2,3)-pt F7-killed", [e for e in AG if 0 not in e], kill=True, tries=3)
# Fano plane (F7-free, linear)
FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
run("Fano", FANO, kill=False)
# STS(13): cyclic + random until both classes seen
STS13 = {}
c13 = circulant(13, [(0, 1, 4), (0, 2, 7)])
STS13[canon(c13)] = c13
for _ in range(60):
    S = random_sts(13); STS13.setdefault(canon(S), S)
print("STS(13) iso classes found:", len(STS13))
for i, S in enumerate(STS13.values()):
    print("  STS(13)#%d F7 copies %d" % (i, len(f7_copies(S))))
    run("STS13#%d" % i, S, tries=3)
TLIM = 90
# circulants
seenc = set()
for v in range(7, 16):
    D1 = [(0, a, b) for a in range(1, v) for b in range(a + 1, v)]
    cands = [[d] for d in D1] + [[d, e] for d, e in itertools.combinations(D1, 2)]
    rng.shuffle(cands)
    for ds in cands[:300]:
        P = circulant(v, ds)
        if not linear(P) or len({x for e in P for x in e}) < v:
            continue
        k = canon(P)
        if k in seenc:
            continue
        seenc.add(k)
        run("circ Z%d %s" % (v, ds), P, tries=1)
TLIM = 120
# STS(15): PG(3,2) + random
PG = sorted({tuple(sorted((a - 1, b - 1, (a ^ b) - 1))) for a in range(1, 16) for b in range(1, 16) if a != b})
print("PG(3,2) F7 copies", len(f7_copies(PG)))
run("PG(3,2)", PG, tries=2)
seen15 = {canon(PG)}
for i in range(3):
    S = random_sts(15)
    k = canon(S)
    if k in seen15:
        continue
    seen15.add(k)
    run("STS15rand%d" % i, S, tries=1)
neg = [r for r in results if r[0] is not None and r[0] < 0]
print("\nSUMMARY: %d certified systems; negative LB in: %s" % (len(results), [(r[1], r[0]) for r in neg]))
nonctrl = [r for r in results if not r[1].startswith("CONTROL")]
print("uncertified (some t not proved):", [r[1] for r in nonctrl if r[0] is None])
print("min over t>=2 per system:", sorted((r[4], r[1]) for r in nonctrl if r[4] is not None)[:12])
mn = min(r[0] for r in nonctrl if r[0] is not None)
print("min LB over non-control F7-free systems:", mn)
for r in nonctrl:
    if r[0] == mn:
        print("   ", r[1], "sub", r[2], "optimiser", r[3])
print("certified systems:", sum(1 for r in nonctrl if r[0] is not None), "of", len(nonctrl))
