# Independent derivation of the final exponent from the manuscript's inequalities (exponents of n; logs dropped).
import sympy as sp
lam, tau, f = sp.symbols('lambda tau f', real=True)   # S=n^lam, T=n^tau, F=n^f
# Good case: G <= n^2 sqrt(T/(S R)) + n^{9/4}/(S sqrt R), R = F S^2/n^2, and G >= F/10
R = f + 2*lam - 2
g1 = 2 + (tau - lam - R)/2
g2 = sp.Rational(9,4) - lam - R/2
F_good = sp.Max(sp.solve(sp.Eq(f, g1.subs(f, f)), f)[0], sp.solve(sp.Eq(f, g2), f)[0])
SF_good = [sp.simplify(lam + sp.solve(sp.Eq(f, g), f)[0]) for g in (g1, g2)]
print('good-case SF exponents:', SF_good)          # expect 2+tau/3 and 13/6-lam/3
# Supported case: F << sum A_i^2, A_i << m^2/T^2 + m^3/T^{9/2} + m L, m = n/S^2 cells' max, sum m = n
m = 1 - 2*lam
SF_sup = [sp.simplify(lam + (3*m + 1) - 4*tau), sp.simplify(lam + (5*m + 1) - 9*tau), sp.simplify(lam + m + 1)]
print('supported-case SF exponents:', SF_sup)       # expect 4-5lam-4tau, 6-9lam-9tau, 2-lam
t1 = sp.solve(sp.Eq(SF_good[0], SF_sup[0]), tau)[0]; t2 = sp.solve(sp.Eq(SF_good[0], SF_sup[1]), tau)[0]
print('balancing tau:', t1, t2)                     # expect 6/13-15lam/13, 3/7-27lam/28
c1 = sp.simplify(SF_good[0].subs(tau, t1) - SF_good[1]); c2 = sp.simplify(SF_good[0].subs(tau, t2) - SF_good[1])
print('carrier minus energy term:', c1, '|', c2)
for L in [sp.Rational(1,8), sp.Rational(2,7)]:
    print('  at lam=', L, c1.subs(lam, L), c2.subs(lam, L))
# exact sweep: exponent of I = max over lam of min(2+lam, shell bound(lam)) on [1/8,2/7]; trivial below; tail above
def shell(L):
    t = max(t1.subs(lam, L), t2.subs(lam, L))
    return max(2, SF_good[0].subs({tau: t, lam: L}), SF_good[1].subs(lam, L),
               SF_sup[0].subs({tau: t, lam: L}), SF_sup[1].subs({tau: t, lam: L}), SF_sup[2].subs(lam, L))
grid = [sp.Rational(k, 2000) for k in range(0, 2001)]
best = max((min(2 + L, shell(L)) if L >= sp.Rational(1,8) else 2 + L) if L <= sp.Rational(2,7) else 2 for L in grid)
star = sp.solve(sp.Eq(2 + lam, SF_good[1]), lam)[0]
print('crossing lam* =', star, ' exponent =', 2 + star, ' grid max =', best)
# what the dyadic-summation argument gives: sum_{S<S0} n^2 S + sum_{S>=S0} n^{13/6} S^{-1/3}: minimised at S0 = n^{1/8}
print('Pach-Tardos limit exponents: 1/e ->', sp.N((11-3/sp.E)/(5-1/sp.E), 12), '; KT ->', sp.N((11-3*(10-3*sp.E)/(24-7*sp.E))/(5-(10-3*sp.E)/(24-7*sp.E)), 12))
