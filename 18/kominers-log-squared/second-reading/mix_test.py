# K2 tests: Lemma 3.1 ("mix") for prime-power and mixed moduli (as used in Section 8),
# the Fourier/Parseval step, the coset identity (7.1), and failing controls.
import random, math, itertools, sys
from fractions import Fraction
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 3)

def fac(M):
    f = {}; m = M; d = 2
    while d * d <= m:
        while m % d == 0: f[d] = f.get(d, 0) + 1; m //= d
        d += 1
    if m > 1: f[m] = f.get(m, 0) + 1
    return f

def alpha(E, M, order):
    """alpha(D) for D=p^j: max over earlier-prime coordinates and v of the conditional prob."""
    f = fac(M); out = {}
    for idx, p in enumerate(order):
        earlier = math.prod(q**f[q] for q in order[:idx])
        for j in range(1, f[p] + 1):
            D = p**j; groups = {}
            for x in E: groups.setdefault(x % earlier, []).append(x % D)
            best = 0
            for g in groups.values():
                for v in set(g): best = max(best, Fraction(g.count(v), len(g)))
            out[D] = best
    return out

def rho(W, M):
    f = fac(M); out = {}
    for p in f:
        for j in range(1, f[p] + 1):
            D = p**j; vals = [c % D for c in W]
            out[D] = max(Fraction(vals.count(v), len(vals)) for v in set(vals))
    return out

def bound(M, al, rh, s, toponly=False):
    f = fac(M); tot = 0.0
    for p, k in f.items():
        Hs = 0.0
        for j in (range(k, k + 1) if toponly else range(1, k + 1)):
            D = p**j
            h = D * al[0][D]
            for i in range(1, s): h *= min(1, D * al[i][D] * rh[i][D])
            Hs += float(h)
        tot += Hs**0.5
    return 1 - 0.5 * tot

def expected_size(M, Es, Ws):
    s = len(Es); tot = 0; cnt = 0
    for Cs in itertools.product(*Ws):
        cur = {0}
        for C, E in zip(Cs, Es): cur = {(a + C * x) % M for a in cur for x in E}
        tot += len(cur); cnt += 1
    return tot / cnt / M

viol = 0; viol_top = 0; tests = 0; tight = []
for trial in range(400):
    M = random.choice([8, 9, 16, 25, 27, 32, 49, 12, 18, 20, 36, 45, 50, 72, 75])
    units = [u for u in range(M) if math.gcd(u, M) == 1]
    s = random.choice([2, 3, 4])
    Es = [random.sample(range(M), random.randint(max(2, M // 3), M)) for _ in range(s)]
    if random.random() < 0.3:  # structured E: concentrated mod p
        p = min(fac(M)); Es = [[x for x in range(M) if x % p == 0][:random.randint(2, M // p)] for _ in range(s)]
    Ws = [random.sample(units, random.randint(1, min(len(units), 4 if s == 4 else 6))) for _ in range(s)]
    order = sorted(fac(M));
    if random.random() < 0.5: order = order[::-1]
    al = [alpha(E, M, order) for E in Es]; rh = [rho(W, M) for W in Ws]
    exact = expected_size(M, Es, Ws)
    b = bound(M, al, rh, s); bt = bound(M, al, rh, s, toponly=True)
    tests += 1
    if exact < b - 1e-12: viol += 1; print("VIOLATION", M, Es, Ws, exact, b)
    if exact < bt - 1e-12: viol_top += 1
    if b > 0: tight.append(exact - b)
print(f"Lemma mix: {tests} exact tests on prime-power/mixed moduli, violations = {viol} (must be 0); nontrivial bounds: {len(tight)}, min slack {min(tight) if tight else None}")
print(f"control: 'top level j=k only' false strengthening violated in {viol_top} tests (must be >0)")
# explicit control: M=p^2, E = multiples of p, C uniform on units, s=2: exact = 1/p, top-only bound ~ 1-0.5*sqrt(p/(p-1))
for p in (5, 7, 11):
    M = p*p; units = [u for u in range(M) if u % p]; Es = [[p*t for t in range(p)]]*2; Ws = [units]*2
    al = [alpha(E, M, [p]) for E in Es]; rh = [rho(W, M) for W in Ws]
    ex = expected_size(M, Es, Ws); print(f"  control p={p}: exact {ex:.3f}, true bound {bound(M,al,rh,2):.3f}, top-only bound {bound(M,al,rh,2,True):.3f}")
    assert ex >= bound(M, al, rh, 2) and ex < bound(M, al, rh, 2, True); viol_top += 1
assert viol == 0 and viol_top > 0

# Parseval step: E_C p^k sum_v (mu_C(v)-p^-k)^2 <= sum_j H_{p^j}  (exact, prime-power modulus, no conditioning)
worst = 0
for trial in range(300):
    p, k = random.choice([(2, 3), (2, 4), (3, 2), (3, 3), (5, 2), (7, 2)]); M = p**k
    units = [u for u in range(M) if u % p]
    s = random.choice([2, 3])
    Es = [random.sample(range(M), random.randint(1, M)) for _ in range(s)]
    Ws = [random.sample(units, random.randint(1, min(len(units), 5))) for _ in range(s)]
    al = [alpha(E, M, [p]) for E in Es]; rh = [rho(W, M) for W in Ws]
    lhs = 0; n = 0
    for Cs in itertools.product(*Ws):
        dist = {0: Fraction(1)}
        for C, E in zip(Cs, Es):
            nd = {}
            for a, pa in dist.items():
                for x in E: nd[(a + C * x) % M] = nd.get((a + C * x) % M, 0) + pa / len(E)
            dist = nd
        lhs += M * sum((dist.get(v, 0) - Fraction(1, M))**2 for v in range(M)); n += 1
    lhs /= n
    rhs = 0
    for j in range(1, k + 1):
        D = p**j; h = D * al[0][D]
        for i in range(1, s): h *= min(1, D * al[i][D] * rh[i][D])
        rhs += h
    assert lhs <= rhs, (p, k, Es, Ws, lhs, rhs)
    if rhs > 0: worst = max(worst, float(lhs / rhs))
print(f"Parseval step: 300 exact tests OK, max lhs/rhs = {worst:.3f}")

# coset identity (7.1)
bad_ctrl = 0
for trial in range(300):
    while True:
        D = random.choice([360, 720, 1080, 2520, 5040, 900, 1800])
        divs = [d for d in range(1, D + 1) if D % d == 0]
        M = random.choice(divs[1:]); U = random.choice([u for u in divs if D % (u * M) == 0])
        break
    Dp = D // M; assert Dp % U == 0
    a = random.randrange(U)
    Sigma = [a + U * t + U * M * random.randrange(5) for t in range(M)]  # image mod UM = a + U Z/UMZ
    lhs = {((Dp // U) * x) % D for x in Sigma}
    rhs = {((Dp // U) * a + Dp * t) % D for t in range(D // Dp)}
    assert lhs == rhs
    for r in random.sample(range(D), 5):
        w = (r - (Dp // U) * a) % Dp + Dp * random.randrange(3)
        assert any((w + (Dp // U) * x - r) % D == 0 for x in Sigma)
        w2 = w + 1  # wrong translate
        if Dp > 1 and not any((w2 + (Dp // U) * x - r) % D == 0 for x in Sigma): bad_ctrl += 1
print(f"coset identity (7.1): 300 random (D,M,U,a) OK; control (shifted w) misses r in {bad_ctrl} cases (must be >0)")
assert bad_ctrl > 0
