# K2 tests: (a) the Salo-Torma count |B(A)|=|A| (eq. count), (b) an exact implementation
# of the pruning in Lemma 7.3 ("trim") on real sets S of integers in [1,B], checking every
# structural output and the per-step counting bound, (c) controls that must fail.
import random, math, itertools, sys
from fractions import Fraction
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)

def Bset(A):
    """A: set of tuples (same length). Return dict b -> True for b in B(A)."""
    if not A: return set()
    l = len(next(iter(A)))
    if l == 0: return {()}
    by = {}
    for t in A: by.setdefault(t[0], set()).add(t[1:])
    cnt = {}
    for c, sub in by.items():
        for bp in Bset(sub): cnt[bp] = cnt.get(bp, 0) + 1
    return {(b1,) + bp for bp, m in cnt.items() for b1 in range(1, m + 1)}

def realize(A, b):
    """A subset of A realizing b (exactly b_j choices after every occurring prefix)."""
    if len(b) == 0: return {()}
    by = {}
    for t in A: by.setdefault(t[0], set()).add(t[1:])
    good = [c for c, sub in sorted(by.items()) if b[1:] in Bset(sub)]
    assert len(good) >= b[0]
    out = set()
    for c in good[:b[0]]:
        for r in realize(by[c], b[1:]): out.add((c,) + r)
    return out

def branching_ok(E, b):
    """check E has exactly b_j choices at coordinate j after every occurring prefix"""
    for j in range(len(b)):
        pre = {}
        for t in E: pre.setdefault(t[:j], set()).add(t[j])
        if any(len(v) != b[j] for v in pre.values()): return False
    return True

# (a) count identity on random sets
for trial in range(300):
    l = random.randint(1, 4); q = random.randint(2, 4)
    univ = list(itertools.product(range(q), repeat=l))
    A = set(random.sample(univ, random.randint(1, len(univ))))
    BA = Bset(A)
    assert len(BA) == len(A), (A, BA)
    for b in random.sample(sorted(BA), min(3, len(BA))):
        assert branching_ok(realize(A, b), b)
print("count identity |B(A)|=|A|: 300 random sets OK; realizing subsets verified")
# control (a): a wrong notion (b_j = #distinct j-th coords given SOME prefix) must break the count
bad = 0
for trial in range(200):
    l = 2; q = 3
    univ = list(itertools.product(range(q), repeat=l))
    A = set(random.sample(univ, random.randint(2, len(univ))))
    some = set()
    for b1 in range(1, q + 1):
        for b2 in range(1, q + 1):
            firsts = {t[0] for t in A}
            if len(firsts) >= b1 and any(len({t[1] for t in A if t[0] == c}) >= b2 for c in firsts):
                some.add((b1, b2))
    if len(some) != len(A): bad += 1
print("control (a): 'some prefix' variant violates the count in", bad, "of 200 sets (must be >0)")
assert bad > 0

# (b) Lemma trim engine
def digits(s, p, l):
    return tuple((s // p**i) % p for i in range(l))

def H(p): return sum(Fraction(1, i) for i in range(1, p + 1))

def trim(S, fac, delta):
    primes = sorted(fac)               # increasing
    vec = {s: tuple(digits(s % (math.prod(q**fac[q] for q in primes)), p, fac[p]) for p in primes) for s in S}
    A = set(vec.values()); assert len(A) == len(S)
    bound = Fraction(len(S)); data = {}
    for idx in range(len(primes) - 1, -1, -1):
        p = primes[idx]; l = fac[p]
        Ax = {}
        for v in A: Ax.setdefault(v[:idx], set()).add(v[idx])
        Bx = {x: Bset(Ax[x]) for x in Ax}
        allb = set().union(*Bx.values())
        X = {b: [x for x in Ax if b in Bx[x]] for b in allb}
        # identity: sum_b |X_b| = |A|
        assert sum(len(v) for v in X.values()) == len(A)
        b = max(sorted(allb), key=lambda bb: (len(X[bb]) * math.prod(bb), bb))
        assert Fraction(len(X[b]) * math.prod(b)) >= Fraction(len(A)) / H(p)**l
        sub = {x: realize(Ax[x], b) for x in X[b]}
        # minimising u
        vals = [math.prod(b[:u]) / p**((1 - delta) * u) for u in range(l + 1)]
        u = min(range(l + 1), key=lambda k: (vals[k], k))
        for j in range(1, l - u + 1):
            assert math.prod(b[u:u + j]) >= p**((1 - delta) * j) * (1 - 1e-12)
        step_bound = bound / (H(p) * p)**l
        if u <= l / 2:
            cnt = {}
            for x in X[b]:
                for t in {t[:u] for t in sub[x]}: cnt.setdefault(t, []).append(x)
            fixed = max(sorted(cnt), key=lambda t: len(cnt[t]))
            keep = cnt[fixed]
            assert len(keep) >= len(X[b]) * math.prod(Fraction(bi, p) for bi in b[:u])
            data[p] = ('R', u, fixed, b, {x: {t for t in sub[x] if t[:u] == fixed} for x in keep})
            A = set(keep)
        else:
            assert math.prod(Fraction(bi, p) for bi in b) <= Fraction(1) * p**(-delta * l / 2) + 1e-12
            step_bound *= Fraction(p**(delta * l / 2)).limit_denominator(10**9)
            data[p] = ('D', None, None, b, sub)
            A = set(X[b])
        assert len(A) >= step_bound * (1 - Fraction(1, 10**6)), (len(A), float(step_bound))
        bound = step_bound
    assert A == {()}
    # reverse construction
    cur = [()]
    for idx, p in enumerate(primes):
        kind, u, fixed, b, sub = data[p]; nxt = []
        for x in cur:
            if kind == 'R': nxt += [x + (t,) for t in sorted(sub[x])]
            else: nxt.append(x + (sorted(sub[x])[0],))
        cur = nxt
    inv = {v: s for s, v in vec.items()}
    Sp = [inv[v] for v in cur]
    U = math.prod(p**data[p][1] for p in primes if data[p][0] == 'R')
    M = math.prod(p**(fac[p] - data[p][1]) for p in primes if data[p][0] == 'R')
    return Sp, U, M, data, primes

def check_E(Sp, U, M, data, primes, fac, delta):
    a0 = Sp[0]
    assert all((s - a0) % U == 0 for s in Sp), "not one class mod U"
    E = [((s - a0) // U) % M for s in Sp]
    assert len(set(E)) == len(E)
    ret = [p for p in primes if data[p][0] == 'R']
    # digit vectors of E (retained primes increasing, digits LS first)
    vecs = [tuple(d for p in ret for d in digits(e % p**(fac[p] - data[p][1]), p, fac[p] - data[p][1])) for e in E]
    pos = 0; ok = True
    for p in ret:
        k = fac[p] - data[p][1]; bt = data[p][3][data[p][1]:]
        for j in range(k):
            pre = {}
            for v in vecs: pre.setdefault(v[:pos + j], set()).add(v[pos + j])
            if any(len(c) != bt[j] for c in pre.values()): ok = False
        for j in range(1, k + 1):
            if math.prod(bt[:j]) < p**((1 - delta) * j) * (1 - 1e-12): ok = False
        pos += k
    return ok, E, vecs

runs = 0
for (fac, frac, delta) in [({2: 5, 3: 3, 5: 2}, 0.93, 0.5), ({2: 4, 3: 2, 5: 2, 7: 1}, 0.9, 0.6),
                           ({3: 3, 5: 2, 7: 1}, 0.95, 0.4), ({2: 6, 3: 4}, 0.9, 0.5), ({5: 2, 7: 2}, 0.92, 0.5)]:
    Bv = math.prod(p**e for p, e in fac.items())
    for rep in range(6):
        size = int(Bv**frac)
        # structured S (clustered in few classes) half the time, to force discards/fixing
        if rep % 2:
            pool = [s for s in range(1, Bv + 1) if s % 4 in (1,)] if 2 in fac else [s for s in range(1, Bv + 1) if s % 3 == 1]
            S = random.sample(pool, min(size, len(pool)))
        else:
            S = random.sample(range(1, Bv + 1), size)
        Sp, U, M, data, primes = trim(S, fac, delta)
        assert Bv % (U * M) == 0
        ok, E, vecs = check_E(Sp, U, M, data, primes, fac, delta)
        assert ok, "branching/prefix property failed"
        disc = sum(fac[p] * math.log(p) for p in primes if data[p][0] == 'D')
        lhs_bound = (2 / delta) * (sum(fac[p] * math.log(H(p) * p) for p in primes) - math.log(len(S)))
        assert disc <= lhs_bound + 1e-9
        runs += 1
        if rep == 1: print(f"B={Bv} |S|={len(S)} delta={delta}: U={U} M={M} |S'|={len(Sp)} kinds={ {p: data[p][0]+str(data[p][1]) for p in primes} } disc_log={disc:.2f}<= {lhs_bound:.2f}")
print("Lemma trim engine:", runs, "runs; all structural checks and per-step bounds hold")

# control (b): drop one element of S' -> the branching checker must flag it (instrument can go red)
fac = {2: 5, 3: 3, 5: 2}; Bv = 2**5 * 27 * 25
S = random.sample(range(1, Bv + 1), int(Bv**0.93))
Sp, U, M, data, primes = trim(S, fac, 0.5)
ok, E, vecs = check_E(Sp[1:], U, M, data, primes, fac, 0.5)
print("control (b): checker on S' minus one element says ok =", ok, "(must be False when |S'|>1)", "|S'|=", len(Sp))
assert (not ok) or len(Sp) == 1
