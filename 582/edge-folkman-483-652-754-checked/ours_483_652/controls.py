# Controls for fblock: K_n with Z_n rotation (free on edges for odd n), uniform w=1, d_e = n-2 (triangles per edge).
# K7 arrows (A = 3M + 10 I, lambda_min = 4 > 0) -> must PROVE; K5 does not arrow (A = 3M + 6I singular) -> must FAIL.
import sys, itertools; sys.path.insert(0, "/home/exedev/MathDyad/subs-1205/D582/ours"); import site; sys.path.append(site.getusersitepackages())
from fractions import Fraction as F
import fblock
for n, dsc in ((7, F(1)), (5, F(1)), (7, F("0.5")), (9, F(1))):
    V = range(n); edges = [frozenset(e) for e in itertools.combinations(V, 2)]
    tris = [frozenset(t) for t in itertools.combinations(V, 3)]
    pe = lambda ed, n=n: frozenset((z + 1) % n for z in ed)
    reps, idx = fblock.orbit_index(edges, pe, n)
    tw = {T: F(1) for T in tris}; dv = {E: F(n - 2) * dsc for E in edges}
    c = fblock.assemble(tw, dv, idx, n); C, Si, err = fblock.trig_table(n)
    res = [fblock.prove_block(n, len(reps), c, 10**12, C, Si, r) for r in range(n // 2 + 1)]
    ii = sum(dv.values()) <= 3 * sum(tw.values())
    print("K%d dscale %s: expected lambda_min(A) = 2n-10 + 2(n-2)(dscale-1) = %s; blocks PD %s, (ii) %s -> certified %s | %s" % (n, dsc, float(2*n-10+2*(n-2)*(dsc-1)), all(R["ok"] for R in res), ii, all(R["ok"] for R in res) and ii, [(R["r"], round(R["mu"], 6), R["ok"]) for R in res]))
