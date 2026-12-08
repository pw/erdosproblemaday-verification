from collections import Counter
from itertools import combinations, combinations_with_replacement

points = (0, 22, 39, 42, 44, 46, 53, 62, 78, 121, 134, 171, 181,
          200, 208, 229, 235, 241)
eleven = (0, 22, 39, 42, 46, 134, 171, 181, 200, 235, 241)

def sidon(values):
    sums = [a + b for a, b in combinations_with_replacement(values, 2)]
    return len(sums) == len(set(sums))

assert tuple(sorted(set(points))) == points and len(points) == 18
width = max(points) - min(points)
distances = Counter(
    len({b - a for a, b in combinations(four, 2)})
    for four in combinations(points, 4)
)
counts = {k: sum(sidon(sub) for sub in combinations(points, k))
          for k in (11, 12)}
assert width == 241 and distances == {5: 225, 6: 2835}
assert len(eleven) == 11 and set(eleven) <= set(points) and sidon(eleven)
assert counts == {11: 97, 12: 0}
print(width, dict(sorted(distances.items())), counts)
