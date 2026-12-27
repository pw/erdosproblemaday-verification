import sys, math, itertools
from fractions import Fraction as F
sys.path.insert(0, '.')
from check7 import check_set, idx_pairs, heron16, is_sq_frac
def full(rows, n=8):
    D = [[None]*n for _ in range(n)]
    for i in range(n): D[i][i] = F(0)
    for i, r in enumerate(rows):
        for k, x in enumerate(r):
            j = i + 1 + k; D[i][j] = D[j][i] = F(x)
    return D
def report(name, D2, coords=None, sqrt7=False):
    f = check_set(D2, 8)
    print(name, {k: f[k] for k in ('rank', 'planar', 'col', 'cyc', 'char1', 'nonsq')})
    ints = [D2[i][j] for i, j in idx_pairs(8) if (i, j) not in f['nonsq']]
    print('  gcd of integral distances:', math.gcd(*[math.isqrt(int(x)) for x in ints]))
    chars = set()
    for a, b, c in itertools.combinations(range(8), 3):
        h = heron16(D2[a][b], D2[b][c], D2[a][c])
        for Dc in (1, 7):
            if h != 0 and is_sq_frac(h / Dc): chars.add(Dc); break
        else:
            if h != 0: chars.add('other')
    print('  characteristics seen:', chars)
    if coords:
        if sqrt7:
            ok = all((coords[i][0]-coords[j][0])**2 + 7*(coords[i][1]-coords[j][1])**2 == D2[i][j] for i, j in idx_pairs(8))
        else:
            ok = all((coords[i][0]-coords[j][0])**2 + (coords[i][1]-coords[j][1])**2 == D2[i][j] for i, j in idx_pairs(8))
        print('  coordinates reproduce all 28 squared distances:', ok)
sq = lambda rows: [[x*x for x in r] for r in rows]
A = [[5236240,4965156,4532178,4532178,4026244,3129361,1128622],[4026244,1128622,1128622,1236444,3129361,4532178],
     [4532178,2964234,3424720,2046733,3836534],[1634556,1128622,3129361,4026244],[738166,2046733,3679520],[2046733,3295734],[2046733]]
PA = [(F(0),F(0)),(F(5236240),F(0)),(F(99303120,29),F(104268276,29)),(F(4457880),F(-817278)),(F(4457880),F(817278)),
      (F(245224000,61),F(13600884,61)),(F(2618120),F(1714161)),(F(778360),F(817278))]
report('KIND A', full(sq(A)), PA)
print('  P7 = mirror of P4 in x = 2618120:', PA[7] == (2*2618120 - PA[4][0], PA[4][1]), ' P6 on that line:', PA[6][0] == 2618120)
B = [[15772770,15425375,12920544,11834550,10556988,8121750,9625434],[11267005,8644194,13127400,12373062,9242220,8573916],
     [3361631,4602325,5282563,7928375,6540359],[4705974,4406844,4947306,3443622],[1406418,6033300,5364996],[4697862,4204278]]
B2 = sq(B) + [[74256**2*421]]
DB = full(B2); report('KIND B', DB)
print('  74256 = 2^4*3*7*13*17:', 74256 == 2**4*3*7*13*17, ' 421 squarefree prime:', all(421 % p for p in range(2, 21)))
L = [l.split() for l in open('7-cluster-all.dist')]
print('  lines 5,6 match the 7-point subtables:', [int(x) for x in L[4]] == [B[i][k] for i in range(6) for k in range(6-i)],
      [int(x) for x in L[5]] == [B[i][k] if k < 6-i-1 else B[i][6-i] for i in range(6) for k in range(6-i)])
print('  line 3 = Kind A heptagon P0..P6:', [int(x) for x in L[2]] == [A[i][k] for i in range(6) for k in range(6-i)])
C = [[2185,2370,1425,4181,3476,2921,2794],[565,2090,3476,4029,3634,None],[1905,2921,3634,3289,1696],[2794,None,1696,1481],
     [2185,2370,1425],[565,2090],[1905]]
C2 = [[(x*x if x is not None else 29**2*5761) for x in r] for r in C]
z = [(F(4181,2),F(0)),(F(197523,226),F(77520,113)),(F(78793,226),F(68640,113)),(F(156103,226),F(-11400,113))]
PC = z + [(-a,-b) for a,b in z]
report('KIND C', full(C2), PC, sqrt7=True)
print('  29^2*5761 = 4845001 = 7*29^2*823:', 29**2*5761 == 4845001 == 7*29**2*823)
# NEGATIVE CONTROLS
T = full(sq(A)); T[0][1] = T[1][0] = F(5236241**2)
f = check_set(T, 8); print('NEG tamper one distance of Kind A:', 'planar' , f['planar'], 'rank', f['rank'])
seven = [r[:] for r in full(sq(A))]
sub = [0,1,2,3,4,5,7]; S = [[seven[i][j] for j in sub] for i in sub]
f = check_set(S, 7); print('NEG Kind A with P6 dropped (7 pts incl. P7): col', f['col'], 'cyc', f['cyc'])
