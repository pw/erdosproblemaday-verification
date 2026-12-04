# Which 2L-1 (L = 2^k) are in A?  Tests the suspected block-boundary miss in the bundle's a424.c (pair (2, L) with b = L).
N = 1100000
inA = bytearray(N + 2); inA[2] = inA[3] = 1; lst = []
for n in range(2, N + 1):
    if inA[n]:
        for b in lst:
            m = n * b - 1
            if m > N: break
            inA[m] = 1
        lst.append(n)
for k in range(2, 21):
    L = 2 ** k
    if 2 * L - 1 <= N:
        # other representations of 2L (= (2L-1)+1) as a*b, a<b, both in A, other than (2, L)
        others = [(a, 2 * L // a) for a in range(3, int((2 * L) ** 0.5) + 1) if (2 * L) % a == 0 and inA[a] and inA[2 * L // a] and a != 2 * L // a]
        print(k, L, 'L in A' if inA[L] else '-', '2L-1 in A' if inA[2 * L - 1] else '-', 'other reps:', others[:3])
