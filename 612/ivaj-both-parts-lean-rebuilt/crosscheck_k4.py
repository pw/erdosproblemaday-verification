# Part (i) at r = 2 allows diameter coefficient 16/(7d). ToskElCalcetin's K4-free construction (submission 7cdxqy)
# gives at least (7d+12)/(3d^2+6d) for d >= 16 divisible by 4. Exact rational comparison for d = 8t.
from fractions import Fraction as F
for t in range(1, 41):
    d = 8 * t
    conj = F(16, 7 * d); tosk = F(7 * d + 12, 3 * d * d + 6 * d)
    print(d, "construction beats part (i)" if tosk > conj else "no", float(tosk - conj) if d >= 16 else "(construction stated for d >= 16 only)")
# Symbolic: 7d(7d+12) > 16(3d^2+6d)  <=>  49d^2 + 84d > 48d^2 + 96d  <=>  d^2 > 12d  <=>  d > 12.
