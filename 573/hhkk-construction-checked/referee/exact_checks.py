# R573 exact-arithmetic re-derivation of the #573 construction's finite certificate and counts.
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
import sympy as sp
getcontext().prec = 40
p = 659
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
check("659 prime (sympy.isprime)", sp.isprime(p))
check("659 prime (trial division, independent)", all(p % d for d in range(2, 26)))
print(" remainders 2..23:", [p % d for d in (2,3,5,7,11,13,17,19,23)])
check("p-1 = 658 = 2*7*47", sp.factorint(p-1) == {2:1, 7:1, 47:1})
H = sorted({pow(x, 7, p) for x in range(1, p)})          # seventh powers, built directly
check("|H| = 94", len(H) == 94)
check("H = kernel of x->x^94", set(H) == {x for x in range(1, p) if pow(x, 94, p) == 1})
check("-1 in H", (p-1) in H)
pw = [pow(i, 94, p) for i in range(1, 8)]
print(" i^94 for i=1..7:", pw)
check("i^94 matches manuscript 1,307,144,12,389,55,410", pw == [1,307,144,12,389,55,410])
M = [1,14,15,24,31,41,43,44,46,47,50,53,57,63,73,80,83,85,91,108,118,128,136,139,145,156,173,185,190,194,196,198,207,210,214,223,225,232,262,274,286,296,299,302,304,323,325]
def rep_check(M, verbose=True):
    good = len(M) == 47 and len(set(M)) == 47
    good &= all(pow(m, 94, p) == 1 for m in M)
    good &= all((p - m) not in M for m in M)
    prods = [(e*m*i) % p for e in (1, p-1) for m in M for i in range(1, 8)]
    good &= sorted(prods) == list(range(1, p))          # every nonzero residue exactly once
    return good
check("Appendix A: 47 distinct, mu^94=1, no two negatives, +-mu*i hits all 658 residues once", rep_check(M))
check("Appendix A values all in 1..325", all(1 <= m <= 325 for m in M))
# also: the Lean bound 1..325 and (p-1)/2 = 329 -> no m = -m'
# NEGATIVE CONTROLS
bad1 = M[:-1] + [326]          # 326 = -333 ; 326^94?
bad2 = M[:-1] + [M[0]*2 % p]   # 2 is not in H
bad3 = M[:-1] + [p - M[1]]     # negative of an existing multiplier
for nm, b in (("replace last by 326", bad1), ("replace last by 2", bad2), ("replace last by -14", bad3)):
    check("NEG control rejected: " + nm, not rep_check(b))
# counts in exact arithmetic
t = sp.symbols('t', positive=True)
q = 659*t
n = sp.Rational(1307,659)*q**2 - q
e = sp.Rational(428875,659**2)*q**3 - sp.Rational(658,659)*q**2
# paper's count formulas from first principles
R = (p-10)*q/p - 1; leaf = (p-1)*q/p
n2 = q*(R + leaf); e2 = q*R*leaf + 47*39*q**3/p**2
check("n from first principles == (1307/659)q^2 - q", sp.expand(n - n2) == 0)
check("e from first principles == (428875/659^2)q^3 - (658/659)q^2", sp.expand(e - e2) == 0)
pairs = sum(1 for i in range(1,8) for j in range(1,8) if i + j <= 10)
check("kept label pairs = 39", pairs == 39)
check("649*658 + 1833 = 428875", 649*658 + 47*39 == 428875)
# Lean count_identity (Nat subtraction, t>=1)
check("Lean count_identity for t=1..2000", all((649*T-1)*(658*T) + 1833*T*T == T*(428875*T-658) for T in range(1,2001)))
# Lean strict_density_gap polynomial identity (sympy expand, independent of Lean ring)
u = sp.symbols('u')
lhs = 8*25000**2*(659*t**2*(428875*t-658))**2 - 25001**2*(659*t*(1307*t-1))**3
rhs = 659**2*t**3*(9590464491079063*(t-659)**3 + 18249274833279165824*(t-659)**2 + 11557675251039946345984*(t-659) + 2435901006423979158926848)
check("Lean strict_density_gap identity (sympy)", sp.expand(lhs - rhs) == 0)
# limit
check("8*428875^2 - 659*1307^3 = 133054063", 8*428875**2 - 659*1307**3 == 133054063)
L2 = Fr(428875**2 * 1318**3, 659**4 * 1307**3)
check("L^2 = 1471470125000/1471337070937", L2 == Fr(1471470125000, 1471337070937))
check("L^2 - 1 = 133054063/1471337070937", L2 - 1 == Fr(133054063, 1471337070937))
L = Decimal(L2.numerator).sqrt() / Decimal(L2.denominator).sqrt()
print(" L =", L)
check("(25001/25000)^2 < L^2 (Lean margin below limit)", Fr(25001,25000)**2 < L2)
for h in (1,2,3,4):
    Q = 659**h
    N = Fr(1307*Q*Q, 659) - Q; E = Fr(428875*Q**3, 659**2) - Fr(658*Q*Q, 659)
    assert N.denominator == 1 and E.denominator == 1
    r2 = Fr(8) * E**2 / N**3
    r = Decimal(r2.numerator).sqrt() / Decimal(r2.denominator).sqrt()
    print(f" h={h} q={Q} n={N} e={E} ratio={r:.13f}  ratio^2>(25001/25000)^2: {r2 > Fr(25001,25000)**2}")
print("ALL OK" if ok else "SOME FAILED")
