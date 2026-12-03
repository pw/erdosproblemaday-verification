#!/usr/bin/env python3
"""Adversarial search for phi = 3n+4m+2 - 15 tau < 0 on connected linear F7-free 3-graphs.
Simulated annealing over edge add/delete moves. Own F7 test (centre-based, written
fresh), own exact tau (branch on an uncovered edge, with bound).
Usage: anneal757.py NMAX SECONDS SEED [--nof7]"""
import sys, random, itertools, time, math

NMAX, SECS, SEED = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
NOF7 = "--nof7" in sys.argv
rng = random.Random(SEED)

def tau(E):
    E = [frozenset(e) for e in E]
    best = [len({v for e in E for v in e})]
    def rec(rem, k):
        if k >= best[0]: return
        if not rem: best[0] = k; return
        # lower bound: greedy disjoint edges
        used = set(); lb = 0
        for e in rem:
            if not (e & used): used |= e; lb += 1
        if k + lb >= best[0]: return
        e = min(rem, key=lambda f: sum(1 for g in rem if g & f))
        for v in e:
            rec([f for f in rem if v not in f], k + 1)
    rec(E, 0)
    return best[0]

def has_F7_with(E, new):
    """does E+[new] contain F7 using edge new? (E assumed F7-free)"""
    S = set(map(frozenset, E)) | {frozenset(new)}
    inc = {}
    for e in S:
        for v in e: inc.setdefault(v, []).append(e)
    for x, lst in inc.items():
        if len(lst) < 3: continue
        for a, b, c in itertools.combinations(lst, 3):
            pa, pb, pc = [tuple(e - {x}) for e in (a, b, c)]
            for i in (0, 1):
                for j in (0, 1):
                    for k in (0, 1):
                        t1 = frozenset((pa[i], pb[j], pc[k]))
                        t2 = frozenset((pa[1-i], pb[1-j], pc[1-k]))
                        if t1 in S and t2 in S:
                            cfg = {a, b, c, t1, t2}
                            if frozenset(new) in cfg: return True
    return False

def connected(E):
    if not E: return True
    adj = {}
    for e in E:
        for v in e: adj.setdefault(v, set()).update(e)
    start = next(iter(adj)); seen = {start}; st = [start]
    while st:
        v = st.pop()
        for w in adj[v]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen) == len(adj)

def phi(E):
    n = len({v for e in E for v in e})
    return 3 * n + 4 * len(E) + 2 - 15 * tau(E)

def try_add(E):
    V = sorted({v for e in E for v in e})
    pairs = {p for e in E for p in itertools.combinations(sorted(e), 2)}
    for _ in range(50):
        k_old = rng.choice((1, 2, 2, 3, 3, 3))
        if len(V) + (3 - k_old) > NMAX or len(V) < k_old: continue
        olds = rng.sample(V, k_old)
        free = [v for v in range(NMAX) if v not in V]
        e = tuple(sorted(olds + free[:3 - k_old]))
        if any(p in pairs for p in itertools.combinations(e, 2)): continue
        if not NOF7 and has_F7_with(E, e): continue
        return E + [e]
    return None

def try_del(E):
    if len(E) <= 1: return None
    for _ in range(20):
        i = rng.randrange(len(E)); F = E[:i] + E[i+1:]
        if connected(F): return F
    return None

def relabel(E):
    V = sorted({v for e in E for v in e}); mp = {v: i for i, v in enumerate(V)}
    return [tuple(sorted(mp[v] for v in e)) for e in E]

t0 = time.time(); best = None; zeros = set(); evals = 0; restarts = 0
while time.time() - t0 < SECS:
    restarts += 1
    E = [(0, 1, 2)]; cur = phi(E); T = 3.0
    for step in range(4000):
        F = try_add(E) if rng.random() < 0.6 else try_del(E)
        if F is None: continue
        F = relabel(F); p = phi(F); evals += 1
        if p <= cur or rng.random() < math.exp(-(p - cur) / T):
            E, cur = F, p
        if best is None or cur < best[0]: best = (cur, len({v for e in E for v in e}), len(E), list(E))
        if cur == 0 and len(E) > 1: zeros.add((len({v for e in E for v in e}), len(E)))
        if cur < 0: print("VIOLATION", cur, E, flush=True)
        T = max(0.3, T * 0.999)
        if time.time() - t0 > SECS: break
print(f"NMAX={NMAX} seed={SEED} nof7={NOF7} restarts={restarts} evals={evals} best={best[:3]} edges={best[3]}")
print("phi=0 (n,m) seen:", sorted(zeros))
