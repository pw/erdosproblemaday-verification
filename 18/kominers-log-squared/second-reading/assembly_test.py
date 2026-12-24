# K2: arithmetic of Sections 7-9 and the log log removal in Lemma 9.1.
import math
from fractions import Fraction as Fr
# Lemma 7.3 constants
d = Fr(1)  # delta factors out
disc = (2 / d) * (d / 8 + d / 20)
print("discarded share <= (2/delta)(delta/8+delta/20) =", disc, "(paper 7/20)")
print("log M >= (1-7/20)/2 log B =", (1 - disc) / 2, ">= 1/4:", (1 - disc) / 2 >= Fr(1, 4))
# Lemma 7.2: need (1-2eta) logB - O(L) >= (1-delta/20) logB with eta=delta/100: margin
print("Lemma 7.2 margin (delta/20 - delta/50)/delta =", Fr(1, 20) - Fr(1, 50))
# Section 8 H_D exponent: alpha=D^(-1+delta), rho=p^(-1/3) D^(-beta/6)=p^(-1/3)D^(-2 delta) (beta=12 delta)
# H_D = D*alpha * (D*alpha*rho)^9 = D^delta * (D^delta p^(-1/3) D^(-2delta))^9
expD = 1 + (-1) + 9 * (1 - 1 - 2)  # placeholder not used
eD = Fr(1) * 1 + 9 * (1 - 2)       # exponent of D^delta: 1 + 9*(1-2) = -8
ep = 9 * Fr(-1, 3)
print("H_D <= p^%s D^(%s delta)" % (ep, eD), "(paper p^-3 D^-8delta)")
# atom: geometric mean of D^(beta/3) and p^(2/3) -> D^(beta/6) p^(1/3); and D^(-1/2) <= p^(-1/3) D^(-beta/6) when p<=D, beta<=1
print("D<n case needs 1/2 >= 1/3 + beta/6 for beta<=1:", Fr(1, 2) >= Fr(1, 3) + Fr(1, 6))
# 10 copies: why 10? H needs prod over i=2..10 => 9 factors; p^-3 summable with sqrt -> p^-3/2. With 9 copies: p^(-8/3), sqrt p^(-4/3) still summable over p>=n^beta.
# log log removal: per step cost L*log(2/beta), beta = logD/(C0 n L), each step lowers logD by >= theta n/8.
def total(L, theta=0.01, C0=2.0, per_step=lambda L, b: L * math.log(2 / b)):
    # worst case: logD starts at n L (normalised: x = logD/n), steps of exactly theta/8, stop at C0 L^(2/3)
    x = L; tot = 0.0; steps = 0
    while x > C0 * L ** (2 / 3):
        b = x / (C0 * L); tot += per_step(L, b); x -= theta / 8; steps += 1
    return tot, steps
for L in [1e2, 1e3, 1e4]:
    t, s = total(L); t2, _ = total(L, per_step=lambda L, b: L * math.log(L))
    bound = (8 * 2.0 / 0.01) * (1 + math.log(2)) * L * L
    print(f"L={L:.0e}: steps={s}, sum L log(2/beta) / L^2 = {t/L**2:.1f} (proof's bound {bound/L**2:.1f}); with L log L per step / L^2 = {t2/L**2:.1f}")
