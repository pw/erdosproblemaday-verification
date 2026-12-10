# Negative control for exponents.py: drop the localization (D=1, one cell) and the same bookkeeping must exceed 17/8.
from fractions import Fraction as Fr
import importlib.util, sys
spec = importlib.util.spec_from_file_location("ex", "scripts/exponents.py")
def energy_noloc(lam, tau):
    E = max(tau + 2, Fr(5,2))          # D = 1
    return lam + (4 - 2*lam + E) / 3
def carrier_noloc(lam, tau):
    m = Fr(1); A = max(2*m - 2*tau, 3*m - Fr(9,2)*tau, m)
    return lam + 2*A
for lam in [Fr(1,8), Fr(1,5), Fr(2,7)]:
    best = min(max(energy_noloc(lam, Fr(k,400)), carrier_noloc(lam, Fr(k,400))) for k in range(0,401))
    print("lam", lam, "best SF exponent without localization:", best, float(best), "exceeds 17/8:", best > Fr(17,8))
