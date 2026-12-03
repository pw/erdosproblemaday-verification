"""Seat A: exhaustive slope/offset inflation maxima for the paper's mu_2 (mod 16) and mu_3 (mod 9).
Prints the true max inflation at each modulus and tests the Lean caps; controls included."""
from fractions import Fraction as F
from math import gcd
nu4 = {0: F(0), 1: F(1, 16), 2: F(2, 16), 3: F(1, 16)}
nu16 = {y: F(1, 16) for y in range(16)}; nu16[0] = F(0); nu16[8] = F(2, 16)
mu2 = {(k, l): nu4[(k + 3 * l) % 4] * nu16[(14 * k + l) % 16] for k in range(16) for l in range(16)}
nu3 = {x: (F(0) if x % 3 == 0 else F(1, 6)) for x in range(9)}
nu9 = {y: (F(0) if y == 0 else (F(1, 6) if y % 3 == 0 else F(1, 9))) for y in range(9)}
mu3 = {(k, l): nu3[(k + 2 * l) % 9] * nu9[(k + 4 * l) % 9] for k in range(9) for l in range(9)}

def maxinfl(mu, r, mod):
    best, arg, n = F(0), None, 0
    for u in range(mod):
        for v in range(mod):
            if u % r == 0 and v % r == 0: continue
            n += 1
            mass = [F(0)] * mod
            for (k, l), w in mu.items(): mass[(u * k + v * l) % mod] += w
            m = mod * max(mass)
            if m > best: best, arg = m, (u, v, mass.index(max(mass)))
    return best, arg, n

caps = {(2, 2): F(1), (2, 4): F(2), (2, 8): F(2), (2, 16): F(2), (3, 3): F(3, 2), (3, 9): F(3, 2)}
tot = {2: 0, 3: 0}
for (r, mod), cap in caps.items():
    mu = mu2 if r == 2 else mu3
    best, arg, n = maxinfl(mu, r, mod); tot[r] += n
    print(f"r={r} mod={mod}: primitive pairs={n}, true max inflation={best} at (u,v,c)={arg}, Lean cap={cap}, ok={best <= cap}")
print('pair totals', tot)
# negative controls: a tighter cap must fail somewhere; a perturbed measure must break a cap
b4, _, _ = maxinfl(mu2, 2, 4); print('control: cap 1 at mod 4 would', 'FAIL (good)' if b4 > 1 else 'pass (bad control)')
pert = dict(mu2); moved = F(1, 256)
src = next(x for x, w in pert.items() if w > 0 and x[0] % 2 == 1); dst = next(x for x, w in pert.items() if w > 0 and x[0] % 2 == 0)
pert[src] -= moved; pert[dst] += moved
b2, _, _ = maxinfl(pert, 2, 2); print('control: perturbed mu2 mod-2 max inflation', b2, '-> cap 1', 'FAILS (good)' if b2 > 1 else 'passes (bad control)')
