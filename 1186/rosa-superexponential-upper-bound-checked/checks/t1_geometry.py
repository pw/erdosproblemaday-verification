"""Independent toy check of Rosa #1186 Sections 2 and 4 (HY referee seat, 23 Dec 2026).
Exact integer/Fraction arithmetic. Different prime, H and lambda from the author's check.py,
a different fine mesh (dyadic shells of N*rho+1, each cut into K^4 pieces; satisfies the
width bound k^-4(rho+1/N)), and starts deliberately placed next to coarse cuts.
Negative controls: (A) uniform fine mesh (no refinement near coarse cuts) must break the
's=1 => confined' claim; (B) key scale q/40 instead of q must break 'a key occurs <= 2 times'.
"""
import sys
from fractions import Fraction as F
from math import gcd, ceil
from random import Random
from collections import Counter

K, D, H = 7, 2, 3
Q = 1000000007            # prime > K > H
N = Q**D
LAM = 4 * 3               # prod over primes l<=H of l^floor(log K/log l) = 2^2*3^1
K3, K4 = K**3, K**4
WX = K**5 * LAM           # x-grid has WX equal intervals, width w = 1/WX
rng = Random(20261223)
MESH = sys.argv[1] if len(sys.argv) > 1 else "refined"
SCALE = F(Q) if (len(sys.argv) < 3) else F(Q, int(sys.argv[2]))
ADV = len(sys.argv) > 3 and sys.argv[3] == "adv"

def xs(n):  # x_i(n) in [0,1) exactly
    return [F(n % Q**i, Q**i) for i in range(1, D + 1)]

def ys(n):
    return [(LAM * v) % 1 for v in xs(n)]

def ylabel(y):
    """coarse index + fine index; y is a Fraction in [0,1)."""
    c = (y * K3).__floor__()
    r = y * K3 - c                     # position in coarse interval, in [0,1)
    if MESH == "uniform":
        return (c, (r * K4).__floor__())
    left = r < F(1, 2)
    rho = (r if left else 1 - r) / K3  # distance to the nearer coarse endpoint
    v = N * rho + 1                    # >= 1
    b = v.__floor__().bit_length() - 1
    sub = ((v - 2**b) * K4 / 2**b).__floor__()
    return (c, left, b, sub)

def label(n):
    return (tuple((v * WX).__floor__() for v in xs(n)), tuple(ylabel(v) for v in ys(n)))

def coarse(n):
    return tuple((v * K3).__floor__() for v in ys(n))

stats = Counter()
fails = Counter()

def check(a, d, Zrng):
    terms = [(a + j * d) % N for j in range(K)]
    assert len(set(terms)) == K
    L = [label(n) for n in terms]
    B = [coarse(n) for n in terms]
    confined = len(set(B)) == 1
    # distinctness of q*y in some coordinate by >= 1
    Y = [ys(n) for n in terms]
    for i in range(K):
        for j in range(i):
            assert max(abs(Y[i][c] - Y[j][c]) * Q for c in range(D)) >= 1
    pairs = [(j2 - j1, j1) for j2 in range(K) for j1 in range(j2) if L[j1] == L[j2]]
    if not pairs:
        stats["distinct"] += 1
        return
    h, j = min(pairs)
    X0, X1 = xs(terms[j]), xs(terms[j + h])
    u = [X1[c] - X0[c] for c in range(D)]
    assert all(abs(v) < F(1, WX) for v in u)
    xd = xs(d)
    t = []
    for c in range(D):
        val = h * xd[c] - u[c]
        assert val.denominator == 1
        t.append(int(val) % h)
    # y representative difference equals lambda*u
    Y0, Y1 = ys(terms[j]), ys(terms[j + h])
    assert all(Y1[c] - Y0[c] == LAM * u[c] for c in range(D))
    if gcd(h, *t) != 1:
        fails["order_t_over_h"] += 1
    s = h // gcd(h, *[LAM * v for v in t])
    if not (s == 1 or s > H):
        fails["s_dichotomy"] += 1
    if s == 1:
        stats["s=1 repeat"] += 1
        near = any(min((v * K3) % 1, 1 - (v * K3) % 1) / K3 <= K * abs(LAM * u[c] / h)
                   for v_list in [Y] for vv in v_list for c, v in enumerate(vv))
        if near:
            stats["s=1 repeat, path near a coarse cut"] += 1
        if not confined:
            fails["s=1 but not confined"] += 1
            return
        # band lemma with a random centre per box (one box here)
        if ADV:   # adversarial centre: on the line at the middle term, tiny offset
            Zs = [SCALE * Y[K // 2][c] + F(Zrng.randrange(1000), 10**6) for c in range(D)]
        else:
            Zs = [F(Zrng.randrange(Q * 2**20), 2**20) * SCALE / Q for _ in range(D)]
        bands = [(L[i], sum((SCALE * Y[i][c] - Zs[c]) ** 2 for c in range(D)).__floor__())
                 for i in range(K)]
        if max(Counter(bands).values()) > 2:
            fails["key occurs > 2 times on confined"] += 1
        stats["confined repeat, keys checked"] += 1
    else:
        stats["s>H repeat"] += 1
        if confined:
            fails["s>H but confined"] += 1
        for box in set(B):
            idx = [i for i in range(K) if B[i] == box]
            if any((i - idx[0]) % s for i in idx) or len(idx) > ceil(K / s):
                fails["box multiplicity / residue"] += 1

def main():
    Zrng = Random(7)
    inv = lambda h: pow(h, -1, N)
    for h in range(1, K):
        for E in [1, 2, 3, 5, 17, 100, 999, 4000, -1, -7, -300]:
            d = (E * inv(h)) % N
            # random starts
            for _ in range(6):
                check(rng.randrange(N), d, Zrng)
            # starts placed so coordinate 1 of y crosses a coarse cut during the progression
            step1 = ys(d)[0]
            step1 = step1 if step1 < F(1, 2) else step1 - 1
            for _ in range(6):
                c = rng.randrange(1, K3)
                m = rng.randrange(0, K)
                target = F(c, K3) - m * step1 - F(rng.randrange(0, 3), 1) * step1 / 2
                Yq = (target * Q).__floor__() % Q                  # y_1(a) = Yq/Q
                a1 = (Yq * pow(LAM, -1, Q)) % Q
                a = a1 + Q * rng.randrange(Q)
                check(a % N, d, Zrng)
    for _ in range(150):
        check(rng.randrange(N), rng.randrange(1, N), Zrng)
    print("MESH", MESH, "SCALE", SCALE, "ADV", ADV)
    print("stats", dict(stats))
    print("fails", dict(fails))

main()
