"""D30K stage 1: fixed-point propagation of FINAL-SEARCH.md s3 rules (basic pass, U(q)=g) after width-1
exchanges.  Returns a reason string if the class is closed, else None.  Every rule is a consequence of a
Screened field (see report)."""
import itertools
from ex import Inst, popc, ftab, connected

def prefilter(I):
    n = I.n; rows = I.rows; rset = set(rows)
    allowed = set()
    for i in range(I.C):
        if popc(I.H[i]) == 1 and I.exch_fail([i]):
            continue
        allowed.add(I.cands[i])
    h = 51 if n <= 12 else 48
    ev = 1 if n % 2 == 0 else 0
    need = max(h, -(-21 * (n - ev) // ((n - 1) // 2)))
    changed = True
    while changed:
        changed = False
        present = rset | allowed
        # pair completions
        comp = {}
        for t in present:
            b = [x for x in range(n) if (t >> x) & 1]
            for a, c in ((b[0], b[1]), (b[0], b[2]), (b[1], b[2])):
                comp.setdefault((1 << a) | (1 << c), []).append(t)
        for pm, ts in comp.items():
            if len(ts) < 3:
                if any(t in rset for t in ts): return 'three(row pair)'
                for t in ts:
                    if t in allowed: allowed.discard(t); changed = True
        if changed: continue
        if len(comp) < need: return 'shadow count'
        sq = 0
        for x in range(n):
            bx = 1 << x
            ed = [t for t in present if t & bx]
            nb = {}
            req = set()
            for t in ed:
                o = t & ~bx
                ys = [y for y in range(n) if (o >> y) & 1]
                for y in ys: nb.setdefault(y, set()).add(o & ~(1 << y))
                if t in rset: req.update(ys)
            v = len(nb); g = len(ed); w = len(req)
            qs = [q for q in range(max(5, w), v + 1) if ftab(q) <= g]
            if not qs: return 'link floor'
            sq += max(qs)
            if max(qs) <= 6:
                qm = min(qs)
                for y, s in nb.items():
                    if len(s) < qm - 1:
                        if y in req: return 'clique degree'
                        for t in ed:
                            if (t >> y) & 1 and t in allowed: allowed.discard(t); changed = True
                if changed: break
            # |W|<=1 rule on full and residual links
            for resid in (False, True):
                adj = {}
                for t in ed:
                    if resid and t in rset: continue
                    o = t & ~bx
                    ys = [y for y in range(n) if (o >> y) & 1]
                    adj.setdefault(ys[0], set()).add(ys[1]); adj.setdefault(ys[1], set()).add(ys[0])
                for t in ed:
                    if resid and t in rset: continue
                    o = t & ~bx
                    j, k = [y for y in range(n) if (o >> y) & 1]
                    W = (adj[j] | adj[k]) - {j, k}
                    if len(W) <= 1:
                        if t in rset: return 'link reduction on row'
                        if t in allowed: allowed.discard(t); changed = True
                if changed: break
            if changed: break
        if changed: continue
        if sq < 2 * h: return 'sum of orders'
    return None
