# Independent exponent bookkeeping for Wan's 17/8 argument (exact rationals).
# Work with log_n of every quantity; S = n^lam, T = n^tau, ignore logs.
from fractions import Fraction as Fr
def energy_branch(lam, tau):
    # E << T n^2/D + n^{5/2}/D^2, D ~ S ; sum k^2 over R<=k<sqrt n << n^2/R ; R ~ F S^2/n^2
    # F <= 10 G, G^2 <= (n^2/R) E  => F^2 <= n^4/(F S^2) * E => F^3 <= n^4 S^-2 E
    E = max(tau + 2 - lam, Fr(5,2) - 2*lam)
    F = (4 - 2*lam + E) / 3
    return lam + F                  # exponent of S*F
def carrier_branch(lam, tau):
    # A_i << m^2/T^2 + m^3/T^{9/2} + m L ; m = n/S^2 ; F << sum_i A_i^2 <= (n/m) * A^2 (worst: all cells full)
    m = 1 - 2*lam
    A = max(2*m - 2*tau, 3*m - Fr(9,2)*tau, m)
    F = (1 - m) + 2*A               # (#cells = n/m) * A^2
    return lam + F
def best(lam):
    # choose tau to minimise max(energy, carrier); scan rationals, also the paper's tau
    tau_paper = max(Fr(6,13) - Fr(15,13)*lam, Fr(3,7) - Fr(27,28)*lam)
    vals = []
    for k in range(0, 2001):
        tau = Fr(k, 4000)
        vals.append((max(energy_branch(lam,tau), carrier_branch(lam,tau)), tau))
    return min(vals), (max(energy_branch(lam,tau_paper), carrier_branch(lam,tau_paper)), tau_paper)
worst = Fr(0)
for j in range(0, 33):
    lam = Fr(1,8) + (Fr(2,7) - Fr(1,8)) * Fr(j, 32)
    (b, t), (bp, tp) = best(lam)
    worst = max(worst, bp)
    if j % 4 == 0: print(f"lam={float(lam):.4f}  paper tau={float(tp):.4f} -> SF exp {float(bp):.5f} (energy {float(energy_branch(lam,tp)):.5f}, carrier {float(carrier_branch(lam,tp)):.5f}); grid-best {float(b):.5f}")
print("max over [1/8,2/7] with paper's tau:", worst, float(worst))
# Trivial range S < n^{1/8}: S F <= S n^2
print("trivial at lam=1/8:", Fr(2)+Fr(1,8))
# boundary check: energy-branch exponent at lam=1/8 must equal 17/8 exactly
print("energy branch at lam=1/8 (tau irrelevant if small):", energy_branch(Fr(1,8), Fr(0)))
# where does energy term n^{13/6} S^{-1/3} dominate tau term? need tau+2-lam <= 5/2-2lam  <=> tau <= 1/2 - lam
for lam in [Fr(1,8), Fr(1,6), Fr(1,4), Fr(2,7)]:
    tp = max(Fr(6,13) - Fr(15,13)*lam, Fr(3,7) - Fr(27,28)*lam)
    print("lam", lam, "tau", float(tp), "1/2-lam", float(Fr(1,2)-lam), "T-term dominates energy" if tp > Fr(1,2)-lam else "energy term dominates")
# R range: R ~ F S^2/n^2 must be in [2, sqrt n]; F<=n^2 -> R<=S^2; tail F<=2SC
for lam in [Fr(1,8), Fr(1,4), Fr(2,7)]:
    C = max(2-3*lam, 3-Fr(11,2)*lam, 1-lam); F = min(Fr(2), lam + C)
    print("lam", lam, "max log R =", float(F + 2*lam - 2), "<= 1/2 ?", F + 2*lam - 2 <= Fr(1,2))
