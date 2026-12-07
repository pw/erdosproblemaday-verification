# Compare the Lean G_652 (RoundTwoData.coordinates + Punctured.steps/apexNeighbors) with our bundle's u652.py construction.
import re, sys, hashlib
L = sys.argv[1]
rd = open(L + "/Folkman/RoundTwoData.lean").read()
pu = open(L + "/Folkman/Punctured.lean").read()
coords = [int(x) for x in re.search(r"def coordinates : Array Nat := #\[([^\]]*)\]", rd).group(1).split(",")]
steps = int(re.search(r"def steps : Nat :=\s*(\d+)", pu).group(1))
apexN = int(re.search(r"def apexNeighbors : Nat :=\s*(\d+)", pu).group(1))
assert re.search(r"abbrev order := 652", rd) and re.search(r"abbrev top := 651", rd)
n = 785
apexN ^= (1 << 2)  # NEGATIVE CONTROL: add one apex edge
# Lean graph, transcribed from Punctured.join / labeledGraph: vertex v<651 has label coords[v], vertex 651 label 786.
lab = coords + [786]
print("lean: #coords", len(coords), "distinct", len(set(coords)), "max", max(coords), "steps bits", bin(steps).count("1"), "apex bits", bin(apexN).count("1"), "steps bit0", steps & 1)
def near(a, b): return (steps >> ((b + n - a) % n)) & 1 == 1
def join(a, b):
    if a == 786: return b < n and (apexN >> b) & 1 == 1
    if b == 786: return a < n and (apexN >> a) & 1 == 1
    return a < n and b < n and near(a, b)
LE = set()
for i in range(652):
    for j in range(i + 1, 652):
        if join(lab[i], lab[j]) and join(lab[j], lab[i]): LE.add((lab[i], lab[j]) if lab[i] < lab[j] else (lab[j], lab[i]))
# Ours (u652.py lines 9-28, verbatim logic), labels: base residues, apex = 785 -> map to 786 for comparison
S = set(); g = 1
while True:
    S.add(g); g = g * 53 % n
    if g == 1: break
dele = {(pow(53, 12 * i + e, n) + 157 * j) % n for e in (0, 4) for i in range(13) for j in range(5)} | {0, 157, 314, 471}
base = sorted(set(range(n)) - dele)
NAPEX = {x for x in range(62) if x % 3 != 2} | {63, 66, 69, 201, 204, 207, 210, 213, 216, 219, 222, 225, 416, 419, 422, 630, 642, 645}
hood = NAPEX & set(base)
OE = {(u, v) for u in base for v in base if u < v and (v - u) % n in S} | {(v, 786) for v in hood}
print("vertex sets equal:", sorted(coords) == base, "| steps set == <53>:", {d for d in range(n) if (steps >> d) & 1} == S)
print("apexNeighbors bits ∩ base == our hood:", {d for d in range(n) if (apexN >> d) & 1} & set(base) == hood, "| apex bits total", bin(apexN).count("1"), "| apex bits outside base", sorted({d for d in range(n) if (apexN >> d) & 1} - set(base))[:20])
print("lean |E| =", len(LE), " ours |E| =", len(OE), " equal:", LE == OE)
h = lambda E: hashlib.sha256(("\n".join(f"{a} {b}" for a, b in sorted(E))).encode()).hexdigest()
print("sha256(sorted edge list) lean", h(LE), "ours", h(OE))
