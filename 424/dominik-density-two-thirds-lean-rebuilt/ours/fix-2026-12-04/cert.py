# Independent check of the paper's Appendix A certificate, orbit claim (Sec 6), identity (Sec 4).
import re, sys, itertools
from fractions import Fraction as Fr
tex = open(sys.argv[1]).read()
zeta = Fr(sys.argv[2]) if len(sys.argv) > 2 else Fr(51, 50)
lam  = Fr(sys.argv[3]) if len(sys.argv) > 3 else Fr(2499, 2500)
perturb = len(sys.argv) > 4
tab = tex[tex.index(r'\midrule', tex.index('tab:cert') - 3000):tex.index(r'\bottomrule', tex.index('tab:cert') - 3000)]
rows = {}
for line in tab.split('\\\\'):
    cells = [c.strip() for c in line.replace(r'\midrule', '').split('&')]
    for half in (cells[:8], cells[8:16]):
        if len(half) == 8 and half[0].isdigit():
            j = int(half[0]); letters = [int(x) for x in half[1].split(',')]
            rows[j] = (letters, [int(x) for x in half[2:]])
assert sorted(rows) == list(range(3, 36)), sorted(rows)
if perturb: rows[35][1][0] -= 60   # negative control: lower one weight
vec = {2: (1,0,0,0), 3: (0,1,0,0), 5: (0,0,1,0), 9: (0,2,0,0), 14: (1,0,0,1)}
Om = {2: 1, 3: 1, 5: 1, 9: 2, 14: 2}
h = [lambda e: 2*e[0]-2*e[1]+2*e[2]-9*e[3], lambda e: e[0]-2*e[1]+e[2]+9*e[3], lambda e: e[0]-2*e[2]]
g = [lambda e, k=k: (1 if k % 2 == 0 else -1) * h[k//2](e) for k in range(6)]
# admissibility
for j, (L, _) in rows.items():
    for a in L: assert 39 <= a*j and a*j + a <= 72, (j, a)
for j in (0, 1, 2): assert not any(39 <= a*j and a*j+a <= 72 for a in vec)
print('letter changes of h1,h2,h3:', {a: [h[k](vec[a]) for k in range(3)] for a in vec})
ctrl = {13: 0, 20: 1, 23: 2}   # control state -> which h
ineqs = 0; worst = Fr(0); fails = 0
for i in range(6):
    for j, (L, pi) in rows.items():
        if j in ctrl and ctrl[j] == i // 2:
            # g_i > 0: if i even (h>0) first letter; if i odd (h<0, i.e. h not >0) second letter
            letters = [L[0]] if i % 2 == 0 else [L[1]]
        else:
            letters = L
        for a in letters:
            d = g[i](vec[a])
            lhs = sum(Fr(rows[a*j - 36 + r][1][i]) for r in range(a)) * zeta**d
            rhs = a * lam**Om[a] * pi[i]
            ineqs += 1; worst = max(worst, lhs/rhs); fails += lhs > rhs
print('inequalities', ineqs, 'fails', fails, 'max ratio', float(worst))
# identity 195 nu = Omega*(72,81,36,6) + h1*(22,-24,11,-9) + h2*(14,-33,7,12) + h3*(65,0,-65,0)
bad = 0
for nu in itertools.product(range(-3, 4), repeat=4):
    Omg = sum(nu); H = [h[k](nu) for k in range(3)]
    rhs = [Omg*c0 + H[0]*c1 + H[1]*c2 + H[2]*c3 for c0, c1, c2, c3 in zip((72,81,36,6),(22,-24,11,-9),(14,-33,7,12),(65,0,-65,0))]
    bad += rhs != [195*x for x in nu]
print('identity failures on 7^4 vectors:', bad, '| h on (24,27,12,2):', [h[k]((24,27,12,2)) for k in range(3)])
# orbit claim: maps r -> 53r-1, 23r-1 on U mod 54
U = [r for r in range(54) if r % 3 != 1]
par = {r: r for r in U}
def find(x):
    while par[x] != x: x = par[x]
    return x
for r in U:
    for rho in (53, 23):
        s = (rho*r - 1) % 54; assert s in par; par[find(r)] = find(s)
orb = {}
for r in U: orb.setdefault(find(r), []).append(r)
print('orbits:', [(len(o), sorted({x % 6 for x in o})) for o in orb.values()])
o1 = [o for o in orb.values() if 0 in {x % 6 for x in o}][0]
for s in (2, 3, 9):
    img = {(s*y - 1) % 54 for y in range(54) if y % 3 != 1}
    print('s=%d image classes %d, in orbit{0,5 mod 6}: %d' % (s, len(img), len(img & set(o1))))
# s(x) mod 54 for w = 0, 8 mod 9
print('84w-1 mod 54:', {w: (84*w - 1) % 54 for w in range(9)})
