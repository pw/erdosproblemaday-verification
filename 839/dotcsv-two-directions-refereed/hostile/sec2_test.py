#!/usr/bin/env python3
"""Exact test of the Section 2 colouring lemma in submission 7beev2 (Erdos #839).

Colour residues u mod p^a (p = q^m, lambda = p*b0, b0 a unit) exactly as written:
  - interval index floor(8*rho_{j,s}(u)) for 0<=j<=a, 0<=s<=m, rho = {q^s lambda^j u / p^a}
  - the two moments  int_0^delta z^i sum_s f_{u,s}(z)^2 dz  (i=0,1), delta = 1/D0, exact (scaled to integers)
  - in FULL mode (m=1, q=p, D0=1): also v_{0,0}(u)
Then enumerate every monochromatic solution of U - V = lambda (W - V) mod p^a and check
U = V = W mod p^{floor(a/4)} (partial) or mod p^a (full).

Modes / controls:
  --nomoments   : drop the moments (negative control: violations expected)
  --D0 N        : override D0 (probe slack in the constant)
  --badlam      : build the colouring for lambda but test congruence with lambda' = lambda + p^(a-1)*... (control)
"""
import sys, math, argparse
from collections import defaultdict

ap = argparse.ArgumentParser()
ap.add_argument('--q', type=int, required=True)
ap.add_argument('--m', type=int, default=1)
ap.add_argument('--a', type=int, required=True)
ap.add_argument('--b0', type=int, default=1)
ap.add_argument('--full', action='store_true')
ap.add_argument('--nomoments', action='store_true')
ap.add_argument('--D0', type=int, default=0)
ap.add_argument('--target', type=int, default=0, help='override precision exponent tested')
args = ap.parse_args()

q, m, a, b0 = args.q, args.m, args.a, args.b0
p = q ** m
assert math.gcd(b0, p) == 1
lam = p * b0
pa = p ** a
if args.full:
    assert m == 1
    D0 = 1
else:
    D0 = args.D0 or math.ceil(2 ** 40 * (16 * m * q * q) ** (2.0 / a))
    if not args.D0:
        # exact ceil of 2^40 (16 m q^2)^(2/a): bump until D0^a >= 2^(40a) (16mq^2)^2
        while D0 ** a < 2 ** (40 * a) * (16 * m * q * q) ** 2:
            D0 += 1
        while D0 > 1 and (D0 - 1) ** a >= 2 ** (40 * a) * (16 * m * q * q) ** 2:
            D0 -= 1
prec = args.target or (a if args.full else a // 4)

lcm = 1
for k in range(1, 2 * a + 1):
    lcm = lcm * k // math.gcd(lcm, k)
SCALE = D0 ** (2 * a) * lcm  # moment * SCALE is an integer

lampow = [pow(lam, j, pa) for j in range(a + 1)]
qpow = [q ** s for s in range(m + 1)]

def colour(u):
    ivs = []
    digits = [[0] * a for _ in range(m)]  # digits[s][j]
    for j in range(a + 1):
        for s in range(m + 1):
            num = (qpow[s] * lampow[j] * u) % pa  # rho = num/pa
            ivs.append((8 * num) // pa)
            if s < m and j < a:
                digits[s][j] = (q * num) // pa
    col = [tuple(ivs)]
    if not args.nomoments:
        mom = [0, 0]
        for s in range(m):
            # f(z) = sum_j v_j z^(a-1-j): coefficient of z^k is v_{a-1-k}
            c = [digits[s][a - 1 - k] for k in range(a)]
            sq = [0] * (2 * a - 1)
            for k1 in range(a):
                if c[k1]:
                    for k2 in range(a):
                        sq[k1 + k2] += c[k1] * c[k2]
            for i in (0, 1):
                for k, e in enumerate(sq):
                    if e:
                        n = i + k + 1  # int_0^delta z^(n-1) = delta^n / n
                        mom[i] += e * D0 ** (2 * a - n) * (lcm // n)
        col.append(tuple(mom))
    if args.full:
        col.append(digits[0][0])
    return tuple(col)

classes = defaultdict(list)
col_of = {}
for u in range(pa):
    c = colour(u)
    col_of[u] = c
    classes[c].append(u)

ncol = len(classes)
mod = p ** prec
viol = 0
checked = 0
examples = []
for c, members in classes.items():
    mset = set(members)
    for V in members:
        for W in members:
            U = (V + lam * (W - V)) % pa
            if U in mset:
                checked += 1
                if not (U % mod == V % mod == W % mod):
                    viol += 1
                    if len(examples) < 5:
                        examples.append((U, V, W))
biggest = max(len(v) for v in classes.values())
print(f"q={q} m={m} p={p} a={a} b0={b0} full={args.full} nomoments={args.nomoments} D0={D0} "
      f"prec=p^{prec} residues={pa} colours_used={ncol} biggest_class={biggest} "
      f"mono_solutions={checked} violations={viol} examples={examples}")
sys.exit(1 if viol else 0)
