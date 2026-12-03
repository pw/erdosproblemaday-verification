"""The 13-matching strengthening of Wan's Cor 4.1, dim U <= 3 branch: four translations t0..t3 in a binary
affine space that are affinely DEPENDENT form an affine plane {t0, t0+d1, t0+d2, t0+d1+d2}; on the 4+4 vertices
{zv : z in span(d1,d2)} u {z t0 a v}, the four matchings (offsets 0, d1, d2, d1+d2) give K_{4,4}, which has a
Hamilton decomposition. Checks: (i) four distinct points of F_2^m are affinely dependent iff they sum to 0, for m<=4;
(ii) the offset graph is K_{4,4}; (iii) our SAT finds a Hamilton decomposition of it; (iv) control: the affinely
independent case on F_2^3 gives Q4 (16 vertices), also decomposable."""
import itertools
from hd_sat import hamilton_decomposition
def affdep(pts):
    d = [p ^ pts[0] for p in pts[1:]]; S = {0}
    for x in d:
        if x in S: return True
        S |= {s ^ x for s in S}
    return False
ok = all(affdep(list(q)) == (q[0] ^ q[1] ^ q[2] ^ q[3] == 0) for m in range(1, 5) for q in itertools.combinations(range(1 << m), 4))
print('(i) 4 distinct points dependent iff sum 0, m<=4:', ok)
def offset_graph(D, offs):  # left z in D (as ints), right z in D; matching i joins left z to right z+off_i
    idx = {('L', z): k for k, z in enumerate(D)}; idx.update({('R', z): len(D) + k for k, z in enumerate(D)})
    E = sorted({(idx[('L', z)], idx[('R', z ^ o)]) for z in D for o in offs})
    return 2 * len(D), E
n, E = offset_graph([0, 1, 2, 3], [0, 1, 2, 3])
print('(ii) dependent case: n', n, 'edges', len(E), 'is K44:', len(E) == 16 and all(len({e for e in E if v in e}) == 4 for v in range(8)))
print('(iii) HD of K44:', hamilton_decomposition(n, E)[0])
n2, E2 = offset_graph(list(range(8)), [0, 1, 2, 4])
print('(iv) independent case: n', n2, 'edges', len(E2), 'HD:', hamilton_decomposition(n2, E2)[0])
print('pigeonhole: parity-one elements of U (dim<=3) <= 4, so 13 = 3*4+1 generators force 4 with one image')
