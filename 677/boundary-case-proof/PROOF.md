# Erdős #677, boundary case: lcm(n+1,…,n+k) ≠ lcm(n+k+1,…,n+2k) for all k ≥ 2, n ≥ 0

Write M(n,k) = lcm(n+1,…,n+k). Suppose k ≥ 2, n ≥ 0 and M(n,k) = M(n+k,k) =: L.

Step 1 (every prime power in L is small). Let p be prime and a = v_p(L) ≥ 1. Since L is the lcm of the
first block, some x in {n+1,…,n+k} has v_p(x) = a; since L is also the lcm of the second block, some y in
{n+k+1,…,n+2k} has v_p(y) = a. Then p^a divides y − x, and 1 ≤ y − x ≤ 2k − 1, so p^a ≤ 2k − 1.
Hence L divides Λ := lcm(1,…,2k−1), and so does every one of the 2k integers n+1,…,n+2k.

Step 2 (so n < 4k). Let P = (n+1)(n+2)…(n+2k) = (2k)!·C(n+2k, 2k). For a prime p let e_p be the largest e
with p^e ≤ 2k−1 (so Λ = ∏ p^{e_p}). By Step 1 no n+i is divisible by p^{e_p+1}, so
v_p(P) = Σ_{j=1}^{e_p} #{i ≤ 2k : p^j | n+i} ≤ Σ_{j=1}^{e_p} (⌊2k/p^j⌋ + 1) ≤ v_p((2k)!) + e_p,
because 2k consecutive integers contain at most ⌊2k/d⌋ + 1 multiples of d. Also every prime dividing P divides
L, so is ≤ 2k − 1. Multiplying over p: P ≤ (2k)!·Λ, i.e. C(n+2k, 2k) ≤ Λ.
Now C(n+2k,2k) = ∏_{i=1}^{2k} (1 + n/i) ≥ (1 + n/(2k))^{2k}, and Λ = lcm(1,…,2k−1) < 3^{2k−1} < 9^k
(Hanson 1972: lcm(1,…,N) < 3^N; alternatively Rosser–Schoenfeld ψ(x) < 1.03883x gives < e^{2.08k} < 9^k).
So (1 + n/(2k))^2 < 9, i.e. n < 4k.

Step 3 (a prime in the second block). Put x = n + k, so x < 5k. If some prime q satisfies x < q ≤ x + k, then q
divides an element of the second block, hence q | L; but every element of the first block is ≤ x < q, so q ∤ L.
Contradiction. For x ≥ 25, Nagura (1952) gives a prime q with x < q < 6x/5, and 6x/5 = x + x/5 < x + k.
For x = n + k ≤ 24 (finitely many (n,k)), direct computation finds no equality.

Hence M(n,k) ≠ M(n+k,k) for every k ≥ 2 and n ≥ 0. (For k = 1, M(n,1) = n+1 ≠ n+2 trivially.)

Computation (check.py, 8 s): no equality for 2 ≤ k < 40, 0 ≤ n < 3000; none for n+k ≤ 24; C(n+2k,2k) > Λ for
every n in [4k, 4k+50), k < 300 (the Step 2 conclusion, sampled); lcm(1..N) < 3^N for N ≤ 2000; Nagura's
interval holds for 25 ≤ x ≤ 10^5; positive control: the same lcm comparison detects lcm(3,4,5) = lcm(4,5,6).
