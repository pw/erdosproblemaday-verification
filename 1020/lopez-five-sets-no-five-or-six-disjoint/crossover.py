# Erdős #1020, r = 5, k = 5 and 6: compare the two constructions near the crossover (exact integers).
from math import comb
for k, ns in [(5, range(24, 29)), (6, range(29, 34))]:
    clique = comb(5 * k - 1, 5)
    for n in ns:
        star = comb(n, 5) - comb(n - k + 1, 5)
        print(f"k={k} n={n} clique={clique} star={star} larger={'clique' if clique >= star else 'star'}")
