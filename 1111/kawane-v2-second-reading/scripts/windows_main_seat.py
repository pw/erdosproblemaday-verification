# Every constraint of the g>=9 colouring involves positions i-1..i+3 (a_{i-1}, a_i, a_{i+1}, a_{i+3}, c_i, c_{i+1}).
# Check: for odd g >= 13 the set of joint (a,c) cyclic windows of length 5 is a subset of the set at g = 11.
def words(g):
    k = (g - 7) // 2
    return [0, 1] * k + [0, 1, 2, 1, 2, 0, 2], [0, 1] * k + [0, 1, 0, 1, 2, 0, 1]
def wins(g):
    a, c = words(g)
    return {tuple((a[(i + j) % g], c[(i + j) % g]) for j in range(-1, 4)) for i in range(g)}
base = wins(11)
print("windows at g=11:", len(base), "| at g=9:", len(wins(9)))
bad = [g for g in range(13, 2002, 2) if not wins(g) <= base]
print("odd g in [13,2001] with a window not seen at g=11:", bad)
print("g=9 windows not seen at 11 (expected nonempty, g=9 is checked directly):", len(wins(9) - base))
