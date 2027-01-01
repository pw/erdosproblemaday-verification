#!/usr/bin/env python3
"""D30K own exclusion for FinalSearch (Erdos #719, u3qaa6), written from FINAL-SEARCH.md sections 1-5 at 9a569d9
and the Lean structure Screened (formal/TenDependencies.lean) only.  The author's search code was NOT opened.

Input: one packing per line, either graph6 incidence graph from nauty-genbg (points first, then 10 triples),
or a line of ten integers (bit masks).  Output per class: EXCL <why> | SURV | UNRES.

Constraint system (each item is a necessary condition of Screened B J rank; field named):
  domain   : B within triples of S = pts J (selected.spans), J subset of B (selected.maximum), every non-row
             shares two points with a row (candidates); n >= 11 (order).
  exch     : for packed N of candidates (|N|<=4): a<k forbidden; a=k: L disconnected, or E(L) < E(J)+d,
             or d=0, E(L)=E(J), c(L)<c(J) forbidden  (exchanges / PassesExchange; rank = position of c()).
  three    : d_xy = 0 or >= 3                    (links.three)
  floors   : q_x >= 5, m_x >= f(q_x)              (links.five, clique, k1, edges, large)
  clique   : q_x <= 6 -> link complete           (links.clique)
  dextra   : 7<=q_x<=10, vertex of link degree 3 -> m_x >= 2q_x+3   (links.degreeExtra)
  shadow   : |Q| >= h, balanced, |B| >= |Q|, n<=13 -> 4|Q| <= 3|B|   (graph.small/large/balanced/sum/short)
  lazy     : cuts (graph.cuts), covers by <=20 pairs (uncovered), 11-packings (number),
             NoLinkReduction 1 on full and residual links for matchings of size 1,2 (links.full/residual),
             width-4 exchanges.
"""
import sys, itertools, time
from pysat.solvers import Cadical153

# ---------------------------------------------------------------- basics
def g6_rows(line):
    s = line.strip()
    N = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        for k in range(5, -1, -1):
            bits.append((v >> k) & 1)
    adj = [[] for _ in range(N)]
    idx = 0
    for j in range(1, N):
        for i in range(j):
            if bits[idx]:
                adj[i].append(j); adj[j].append(i)
            idx += 1
    p = N - 10
    rows = []
    for t in range(p, N):
        nb = adj[t]
        assert len(nb) == 3 and all(x < p for x in nb), "bad incidence graph"
        rows.append(sum(1 << x for x in nb))
    return rows, p

def popc(x): return bin(x).count("1")

def pts_of(rows):
    s = 0
    for r in rows: s |= r
    return s

def energy(rows, n):
    e = 0
    for x in range(n):
        c = 0
        b = 1 << x
        for r in rows:
            if r & b: c += 1
        e += c * (c - 1) // 2
    return e

def connected(rows):
    k = len(rows)
    seen = 1; stack = [0]
    while stack:
        i = stack.pop()
        for j in range(k):
            if not (seen >> j) & 1 and rows[i] & rows[j]:
                seen |= 1 << j; stack.append(j)
    return seen == (1 << k) - 1

def relabel(rows):
    """map support to 0..n-1 (order preserving)"""
    S = pts_of(rows)
    pos = {}
    for x in range(64):
        if (S >> x) & 1: pos[x] = len(pos)
    out = []
    for r in rows:
        m = 0
        for x in range(64):
            if (r >> x) & 1: m |= 1 << pos[x]
        out.append(m)
    return out, len(pos)

def canon(rows):
    """c(P) of FINAL-SEARCH.md s1: rows in nondecreasing intersection-graph degree, lexicographically least
    tuple of row integers over tie orders and support bijections onto 0..n-1.  Exact level-by-level search
    with an ordered partition of the points (blocks occupy consecutive bit positions)."""
    rows, n = relabel(rows)
    k = len(rows)
    rdeg = [sum(1 for j in range(k) if j != i and rows[i] & rows[j]) for i in range(k)]
    states = {(0, (tuple(range(n)),))}
    prefix = []
    for level in range(k):
        best = None; nxt = set()
        for used, blocks in states:
            md = min(rdeg[i] for i in range(k) if not (used >> i) & 1)
            for i in range(k):
                if (used >> i) & 1 or rdeg[i] != md: continue
                u = rows[i]; val = 0; start = 0; nb = []
                for b in blocks:
                    ins = [x for x in b if (u >> x) & 1]
                    outs = [x for x in b if not (u >> x) & 1]
                    for t in range(len(ins)): val |= 1 << (start + t)
                    start += len(b)
                    if ins: nb.append(tuple(ins))
                    if outs: nb.append(tuple(outs))
                if best is None or val < best:
                    best = val; nxt = set()
                if val == best:
                    nxt.add((used | (1 << i), tuple(nb)))
        prefix.append(best); states = nxt
    return tuple(prefix)

# ---------------------------------------------------------------- per class setup
def ftab(q):
    if q < 5: return None
    return {5: 10, 6: 15, 7: 18, 8: 24, 9: 19, 10: 20, 11: 23, 12: 24}.get(q, (3 * q + 1) // 2)

class Inst:
    def __init__(self, rows, n):
        self.rows = rows; self.n = n
        self.EJ = energy(rows, n)
        self.cJ = None
        rset = set(rows)
        cands = []; H = []
        for a, b, c in itertools.combinations(range(n), 3):
            t = (1 << a) | (1 << b) | (1 << c)
            if t in rset: continue
            h = 0
            for i, r in enumerate(rows):
                if popc(t & r) >= 2: h |= 1 << i
            if h:
                cands.append(t); H.append(h)
        self.cands = cands; self.H = H
        self.C = len(cands)

    def cJv(self):
        if self.cJ is None: self.cJ = canon(self.rows)
        return self.cJ

    def exch_fail(self, N):
        """N: list of candidate indices, packed.  True iff PassesExchange fails (so the set is forbidden)."""
        k = len(N); R = 0
        for i in N: R |= self.H[i]
        a = popc(R)
        if a < k: return True
        if a > k: return False
        L = [self.rows[i] for i in range(10) if not (R >> i) & 1] + [self.cands[i] for i in N]
        if not connected(L): return True
        d = self.n - popc(pts_of(L))
        EL = energy(L, self.n)
        if EL < self.EJ + d: return True
        if d == 0 and EL == self.EJ:
            if canon(L) < self.cJv(): return True
        return False

def packed_ok(cands, N, t):
    for i in N:
        if popc(cands[i] & t) >= 2: return False
    return True

def gen_exchanges(I, kmax, skip_forb_sup=True, diag=False):
    """returns dict width -> list of forbidden sets (tuples of candidate indices)"""
    forb = {1: [], 2: [], 3: [], 4: []}
    fs1 = set(); fs2 = set(); fs3 = set()
    C = I.C
    for k in range(1, kmax + 1):
        def rec(start, N, R):
            if len(N) == k:
                if I.exch_fail(N):
                    forb[k].append(tuple(N))
                    if k == 1: fs1.add(N[0])
                    elif k == 2: fs2.add(tuple(N))
                    elif k == 3: fs3.add(tuple(N))
                return
            for j in range(start, C):
                if j in fs1: continue
                R2 = R | I.H[j]
                if popc(R2) > k: continue
                t = I.cands[j]
                if not packed_ok(I.cands, N, t): continue
                bad = False
                for i in N:
                    if (i, j) in fs2: bad = True; break
                if bad: continue
                if k == 4 and skip_forb_sup and len(N) == 3:
                    if (N[0], N[1], j) in fs3 or (N[0], N[2], j) in fs3 or (N[1], N[2], j) in fs3 or tuple(N) in fs3:
                        continue
                if k == 4 and skip_forb_sup and len(N) == 2 and tuple(N) + () in fs3:
                    pass
                rec(j + 1, N + [j], R2)
        rec(0, [], 0)
    return forb

# ---------------------------------------------------------------- CNF helpers
class CNF:
    def __init__(self):
        self.nv = 0; self.cl = []
        self.T = self.new(); self.cl.append([self.T])
    def new(self):
        self.nv += 1; return self.nv
    def tot(self, lits, cap=None):
        """unary count; returns list o with o[i] <-> (sum >= i), o[0]=T; exact both directions"""
        T = self.T
        if not lits: return [T]
        if len(lits) == 1: return [T, lits[0]]
        m = len(lits) // 2
        A = self.tot(lits[:m], cap); B = self.tot(lits[m:], cap)
        la, lb = len(A) - 1, len(B) - 1
        L = la + lb
        if cap is not None: L = min(L, cap)
        R = [T] + [self.new() for _ in range(L)]
        for i in range(la + 1):
            for j in range(lb + 1):
                s = i + j
                # A_i & B_j -> R_s
                if 1 <= s <= L:
                    c = [R[s]]
                    if i: c.append(-A[i])
                    if j: c.append(-B[j])
                    self.cl.append(c)
                # R_{s+1} -> A_{i+1} | B_{j+1}
                if s + 1 <= L:
                    c = [-R[s + 1]]
                    if i + 1 <= la: c.append(A[i + 1])
                    if j + 1 <= lb: c.append(B[j + 1])
                    self.cl.append(c)
        return R

def ge(o, k, T):
    """literal for (sum >= k); returns T, -T accordingly"""
    if k <= 0: return T
    if k >= len(o): return -T
    return o[k]

# ---------------------------------------------------------------- lazy separation
def max_pack_11(tri):
    """find 11 pairwise pair-disjoint triples among tri (list of masks), or None"""
    m = len(tri)
    if m < 11: return None
    conf = [0] * m
    for i in range(m):
        for j in range(m):
            if i != j and popc(tri[i] & tri[j]) >= 2: conf[i] |= 1 << j
    order = list(range(m))
    res = [None]
    def rec(cand, chosen):
        if len(chosen) == 11: res[0] = list(chosen); return True
        if len(chosen) + popc(cand) < 11: return False
        while cand:
            i = (cand & -cand).bit_length() - 1
            cand &= ~(1 << i)
            chosen.append(i)
            if rec(cand & ~conf[i], chosen): return True
            chosen.pop()
            if len(chosen) + popc(cand) < 11: return False
        return False
    rec((1 << m) - 1, [])
    return None if res[0] is None else [tri[i] for i in res[0]]

def pairs_of(t):
    b = [x for x in range(32) if (t >> x) & 1]
    return [(1 << b[0]) | (1 << b[1]), (1 << b[0]) | (1 << b[2]), (1 << b[1]) | (1 << b[2])]

def find_cover(tri, lim, nodecap=200000):
    """a set of <= lim pairs covering every triple in tri (pair subset of triple), or None if none exists,
    or 'CAP' if the search was cut off."""
    nodes = [0]
    best = [None]
    def lb(rem):
        # greedy pairwise pair-disjoint subfamily: each needs its own pair
        cnt = 0; used = []
        for t in rem:
            if all(popc(t & u) < 2 for u in used):
                used.append(t); cnt += 1
        return cnt
    def rec(rem, chosen):
        nodes[0] += 1
        if nodes[0] > nodecap: raise OverflowError
        if not rem: best[0] = list(chosen); return True
        if len(chosen) + lb(rem) > lim: return False
        # branch on the triple whose pairs cover most? pick first
        t = rem[0]
        ps = pairs_of(t)
        ps.sort(key=lambda p: -sum(1 for u in rem if u & p == p))
        for p in ps:
            chosen.append(p)
            if rec([u for u in rem if u & p != p], chosen): return True
            chosen.pop()
        return False
    try:
        ok = rec(list(tri), [])
    except OverflowError:
        return 'CAP'
    return best[0] if ok else None

def cut_violation(n, Qpairs):
    """some X with at most 20 pairs of Q internal; return X (bitmask) or None. Exhaustive (vertex n-1 fixed)."""
    import numpy as np
    M = 1 << (n - 1)
    ar = np.arange(M, dtype=np.uint32)
    bits = [((ar >> x) & 1).astype(np.uint8) for x in range(n - 1)] + [np.zeros(M, dtype=np.uint8)]
    cnt = np.zeros(M, dtype=np.uint16)
    for (a, b) in Qpairs:
        cnt += (bits[a] == bits[b])
    i = int(np.argmin(cnt))
    if cnt[i] <= 20: return i
    return None

def link_violation(n, x, edges_present, edges_possible_vars):
    """NoLinkReduction 1 for matchings of size 1,2 on the graph with present edge set (list of (y,z)).
    edges_possible_vars: dict (y,z) -> var or 'T' for constant true edges, over all possible edges.
    returns (M, W) violating, or None."""
    E = edges_present
    adj = {}
    for (y, z) in E:
        adj.setdefault(y, set()).add(z); adj.setdefault(z, set()).add(y)
    def check(M):
        V = set()
        for (y, z) in M: V.add(y); V.add(z)
        Ms = set(M)
        inc = [e for e in E if e not in Ms and (e[0] in V or e[1] in V)]
        verts = set()
        for e in inc: verts.add(e[0]); verts.add(e[1])
        for s in range(len(M) + 1):
            for W in itertools.combinations(sorted(verts), s):
                Ws = set(W)
                if all(e[0] in Ws or e[1] in Ws for e in inc):
                    return W
        return None
    for e in E:
        W = check([e])
        if W is not None: return ([e], W)
    for e, f in itertools.combinations(E, 2):
        if len({e[0], e[1], f[0], f[1]}) < 4: continue
        W = check([e, f])
        if W is not None: return ([e, f], W)
    return None

# ---------------------------------------------------------------- the per-class solve
def solve_class(rows, n, kmax_eager=3, lazy_w4=True, maxiter=3000, use_rank=True, weaken=None, fix=None):
    if n < 11: return ('EXCL', 'order')
    I = Inst(rows, n)
    if not use_rank: I.cJ = ()  # nothing is smaller than () -> rank test never fires
    cnf = CNF(); T = cnf.T
    bv = [cnf.new() for _ in range(I.C)]
    var_of = {t: bv[i] for i, t in enumerate(I.cands)}
    rset = set(rows)
    def lit_tri(t):
        if t in rset: return T
        v = var_of.get(t)
        return v if v is not None else -T
    # exchanges
    forb = gen_exchanges(I, kmax_eager)
    nfor = 0
    for k in forb:
        for N in forb[k]:
            cnf.cl.append([-bv[i] for i in N]); nfor += 1
    # pairs
    pv = {}; dtot = {}
    for x, y in itertools.combinations(range(n), 2):
        pm = (1 << x) | (1 << y)
        lits = []; const = 0
        for z in range(n):
            if z == x or z == y: continue
            l = lit_tri(pm | (1 << z))
            if l == T: const += 1
            elif l != -T: lits.append(l)
        if const == 0 and not lits:
            pv[(x, y)] = -T; continue
        o = cnf.tot(lits, cap=4)
        # shift by const
        def g(k, o=o, const=const):
            return ge(o, k - const, T)
        dtot[(x, y)] = g
        if const > 0:
            p = T
        else:
            p = o[1]
        pv[(x, y)] = p
        if not (weaken and 'three' in weaken):
            cnf.cl.append([-p, g(3)] if p != T else [g(3)])
    def P(a, b): return pv[(a, b)] if a < b else pv[(b, a)]
    # per point
    for x in range(n):
        plits = [P(x, y) for y in range(n) if y != x]
        plits_v = [l for l in plits if l not in (T, -T)]
        pc = sum(1 for l in plits if l == T)
        oq = cnf.tot(plits_v)
        Q = lambda k, oq=oq, pc=pc: ge(oq, k - pc, T)
        mlits = []; mc = 0
        for y, z in itertools.combinations([v for v in range(n) if v != x], 2):
            l = lit_tri((1 << x) | (1 << y) | (1 << z))
            if l == T: mc += 1
            elif l != -T: mlits.append(l)
        om = cnf.tot(mlits, cap=max(0, 32 - mc))
        Mx = lambda k, om=om, mc=mc: ge(om, k - mc, T)
        if weaken and 'nofloors' in weaken: continue
        cnf.cl.append([Q(5)])
        for q in range(5, n):
            f = ftab(q)
            if weaken and 'floors' in weaken: f = f - 3
            cnf.cl.append([-Q(q), Q(q + 1), Mx(f)])
        # clique when q_x <= 6
        others = [v for v in range(n) if v != x]
        for y, z in itertools.combinations(others, 2):
            l = lit_tri((1 << x) | (1 << y) | (1 << z))
            if l == T: continue
            cnf.cl.append([-P(x, y), -P(x, z), Q(7)] + ([l] if l != -T else []))
        # degreeExtra
        for y in others:
            g = dtot.get((min(x, y), max(x, y)))
            if g is None: continue
            for q in range(7, 11):
                cnf.cl.append([-P(x, y), g(4), -Q(q), Q(q + 1), Mx(2 * q + 3)])
    # shadow totals
    allp = [l for l in pv.values() if l not in (T, -T)]
    pcon = sum(1 for l in pv.values() if l == T)
    h = 51 if n <= 12 else 48
    ev = 1 if n % 2 == 0 else 0
    num = 21 * (n - ev); den = (n - 1) // 2
    need = max(h, -(-num // den))
    oQ = cnf.tot(allp, cap=max(0, need - pcon))
    QQ = lambda k: ge(oQ, k - pcon, T)
    if not (weaken and 'noshadow' in weaken): cnf.cl.append([QQ(need)])
    # graph.sum (|B| >= |Q|) and graph.short (n <= 13: 4|Q| <= 3|B|) are checked lazily on each model
    # clean clauses containing T / -T
    S = Cadical153()
    def add(c):
        cc = []
        for l in c:
            if l == T: return
            if l == -T: continue
            cc.append(l)
        S.add_clause(cc)
    S.add_clause([T])
    for c in cnf.cl:
        if c == [T]: continue
        add(c)
    stats = {'C': I.C, 'forb': nfor, 'iters': 0, 'lazy': {}}
    if fix is not None:
        for t, v in fix.items():
            if t in var_of: S.add_clause([var_of[t] if v else -var_of[t]])
    if weaken and 'nolazy' in weaken:
        r = S.solve(); S.delete(); return ('SURV' if r else 'EXCL', stats)
    for it in range(maxiter):
        stats['iters'] = it
        if not S.solve():
            S.delete(); return ('EXCL', stats)
        model = S.get_model()
        val = lambda l: (model[abs(l) - 1] > 0) == (l > 0) if l not in (T, -T) else (l == T)
        pres = [i for i in range(I.C) if model[bv[i] - 1] > 0]
        B = rows + [I.cands[i] for i in pres]
        added = 0
        # (a) width-4 exchanges among present candidates
        if lazy_w4 and kmax_eager < 4 and not (weaken and 'now4' in weaken):
            for k in range(kmax_eager + 1, 5):
                presset = pres
                def rec(start, N, R):
                    nonlocal added
                    if added >= 20: return
                    if len(N) == k:
                        if I.exch_fail(N):
                            S.add_clause([-bv[i] for i in N]); added += 1
                        return
                    for jj in range(start, len(presset)):
                        j = presset[jj]
                        R2 = R | I.H[j]
                        if popc(R2) > k: continue
                        if not packed_ok(I.cands, N, I.cands[j]): continue
                        rec(jj + 1, N + [j], R2)
                rec(0, [], 0)
            if added:
                stats['lazy']['w4'] = stats['lazy'].get('w4', 0) + added; continue
        # (a2) graph.sum / graph.short on the model
        nQ = sum(1 for l in pv.values() if val(l)); nB = len(B)
        if not (weaken and 'nosum' in weaken) and stats['lazy'].get('sum', 0) < 40 and (nB < nQ or (n <= 13 and 4 * nQ > 3 * nB)):
            c = [bv[i] for i in range(I.C) if model[bv[i] - 1] < 0] + [-l for l in pv.values() if l not in (T, -T) and val(l)]
            S.add_clause(c); stats['lazy']['sum'] = stats['lazy'].get('sum', 0) + 1; continue
        # (b) link matchings, full and residual
        for x in (range(n) if not (weaken and 'nolink' in weaken) else []):
            for resid in (False, True):
                Ep = []; poss = {}
                for y, z in itertools.combinations([v for v in range(n) if v != x], 2):
                    t = (1 << x) | (1 << y) | (1 << z)
                    if t in rset:
                        if resid: continue
                        poss[(y, z)] = T; Ep.append((y, z))
                    elif t in var_of:
                        poss[(y, z)] = var_of[t]
                        if model[var_of[t] - 1] > 0: Ep.append((y, z))
                vio = link_violation(n, x, Ep, poss)
                if vio is None: continue
                Mm, W = vio
                V = set(); Ws = set(W)
                for (y, z) in Mm: V.add(y); V.add(z)
                c = [-poss[e] for e in Mm if poss[e] != T]
                for e, l in poss.items():
                    if e in Mm: continue
                    if (e[0] in V or e[1] in V) and not (e[0] in Ws or e[1] in Ws):
                        if l == T: c = None; break
                        c.append(l)
                if c is None: continue  # cannot happen for a true violation
                S.add_clause(c); added += 1
        if added:
            stats['lazy']['link'] = stats['lazy'].get('link', 0) + added; continue
        # (c) eleven pair-disjoint triples
        pk = max_pack_11(B)
        if pk is not None:
            assert len(pk) == 11 and len(set(pk)) == 11 and all(popc(a & b) < 2 for a, b in itertools.combinations(pk, 2))
            c = [-var_of[t] for t in pk if t in var_of]
            S.add_clause(c); stats['lazy']['pack'] = stats['lazy'].get('pack', 0) + 1; continue
        # (d) cuts on the shadow
        Qp = [e for e, l in pv.items() if val(l)]
        X = cut_violation(n, Qp)
        if X is not None:
            side = lambda v: (X >> v) & 1 if v < n - 1 else 0
            assert sum(1 for (a, b) in Qp if side(a) == side(b)) <= 20
            c = [l for e, l in pv.items() if side(e[0]) == side(e[1]) and not val(l)]
            S.add_clause(c); stats['lazy']['cut'] = stats['lazy'].get('cut', 0) + 1; continue
        # (e) covers of B \ J by <= 20 pairs
        nonrows = [I.cands[i] for i in pres]
        cov = find_cover(nonrows, 20)
        if cov == 'CAP':
            S.delete(); stats['why'] = 'cover search cap'; return ('UNRES', stats)
        if cov is not None:
            assert len(cov) <= 20 and all(any(t & p == p for p in cov) for t in nonrows)
            c = [bv[i] for i in range(I.C) if not any((I.cands[i] & p) == p for p in cov)]
            S.add_clause(c); stats['lazy']['cover'] = stats['lazy'].get('cover', 0) + 1; continue
        S.delete(); stats['model'] = [I.cands[i] for i in pres]
        return ('SURV', stats)
    S.delete(); return ('UNRES', stats)

def read_line(line):
    s = line.split()
    if len(s) == 10 and all(w.isdigit() for w in s):
        rows = [int(w) for w in s]
        rows, n = relabel(rows)
        return rows, n
    return g6_rows(line)

if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('file'); ap.add_argument('--start', type=int, default=0); ap.add_argument('--step', type=int, default=1)
    ap.add_argument('--limit', type=int, default=10**9); ap.add_argument('--weaken', default=None)
    ap.add_argument('--norank', action='store_true'); ap.add_argument('--eager', type=int, default=3)
    a = ap.parse_args()
    with open(a.file) as fh:
        lines = fh.readlines()
    done = 0
    for li in range(a.start, len(lines), a.step):
        if done >= a.limit: break
        rows, n = read_line(lines[li])
        t0 = time.time()
        r, st = solve_class(rows, n, kmax_eager=a.eager, use_rank=not a.norank, weaken=a.weaken)
        dt = time.time() - t0
        info = st if isinstance(st, str) else {k: v for k, v in st.items() if k != 'model'}
        extra = ''
        if r == 'SURV': extra = ' MODEL ' + ' '.join(map(str, st['model']))
        print(f"{li} n={n} {r} {dt:.3f} {info}{extra}", flush=True)
        done += 1
