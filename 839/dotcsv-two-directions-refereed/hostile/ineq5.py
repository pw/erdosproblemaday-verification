# Numeric sanity check of (5): max over polynomials g of degree < a of |[t^b]h| / sqrt(int_{1/2}^1 h^2)
# where h(t)=g(delta t) (delta scales out). Exact max = sqrt(e_b^T G^{-1} e_b) with Gram matrix G_ij = int_{1/2}^1 t^{i+j}.
from fractions import Fraction
import math, sys
from mpmath import mp, matrix, inverse, sqrt
mp.dps = 400
worst = []
for a in range(2, 41):
    G = matrix(a, a)
    for i in range(a):
        for j in range(a):
            k = i + j + 1
            G[i, j] = (mp.mpf(1) - mp.mpf(0.5) ** k) / k
    Gi = inverse(G)
    m = max(sqrt(Gi[b, b]) for b in range(a))
    worst.append((a, float(mp.log(m) / a), float(mp.log(256))))
for a, r, l in worst[::4] + [worst[-1]]:
    print(f"a={a}: (1/a) log(max coeff / L2) = {r:.3f}  vs  log 256 = {l:.3f}")
print("all below 256^a:", all(r < l for _, r, l in worst))
