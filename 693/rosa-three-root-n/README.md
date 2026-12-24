# Erdős #693: G₂(n) ≤ 3√n for n ≥ 256 (David Rosa), checked 24 December 2026

Submission: https://erdosproblemaday.com/submission/c566s4
Write-up:   https://erdosproblemaday.com/day/693-divisor-in-n-2n-gaps-at-most-three-root-n
Author's notes (public, not copied here): github.com/davidautentico/erdos_problems_from_jaen
at commit a8c943a682a66d550d77d932193f5bd3c0741219, problems/693/proofs/gaps.md (section 1 = the 3√n proof).

G₂(n) = the largest gap between consecutive integers in [n, n²] that have a divisor d with n < d < 2n
(internal gaps; the 1979 form also counts the gap from the last such integer ≤ n² to the next one).

erdosproblems.com not read (site excludes AI agents since 2026-11-19).

## sieve/ — the gaps themselves, two separate programs

- `gap.c` (referee seat): `gap k n0 n1 step` prints n, G_k(n), where the gap starts, the final gap, and both ratios to √n.
  - `g2_3_3000.txt`: every n from 3 to 3,000 (k = 2).
  - `g2_sparse.txt`: every 97th n from 3,001 to 17,357.
- `recount_numpy.py` (main seat, written without looking at gap.c's loop): every n from 3 to 900.
  - `recount_numpy_3_900.out`: columns n, G₂(n), G₂(n)/√n.

Agreement: the two programs give the same G₂(n) at every n from 3 to 900, and the sieve matches every term of
OEIS A391118 and its b-file (n = 3 to 1,000; copy in `oeis_b391118.txt`, fetched 24 December 2026). For n ≥ 256 the largest ratio is 1.2017 (n = 277, gap 20); G₂(811) = 30; in the sparse
range the ratio falls to about 0.35. No n has G₂(n) > 3√n.

## construction/ — the section 1 rounding, two separate implementations

Each builds, for random real x, the product b·d of section 1 (rounding along the line d + qb = s with
s = ⌈2√(qx)⌉) and checks n < d < 2n and |bd − x| < 1.5√n.

- `tangent_decimal.py` (referee seat): 80-digit decimals, 200,000 points, n from 256 to 10¹², x up to 5n²/4;
  also the author's section 4 family as a control (errors must be order √n). Output `tangent_decimal.out`.
- `tangent_exact.py` (main seat): every check in exact fractions (x with denominator 2²⁰ or 2¹⁰; a float square root only picks the candidate b), 60,000 points in [n, n²]
  and 20,000 in (n², 5n²/4] with q = 2. Output `tangent_exact.out`.

Results: no failure in either; worst |bd − x|/√n = 1.2578 (decimal, seed 1; an earlier run of the same script gave 1.255) and 1.2529 (exact).

## Not checked here

Koch's long-gap construction (Zenodo 10.5281/zenodo.25129874), used as an input by the author's abundance note.
The higher-k bound and the abundance note were read by the referee seat (see the review) but have no files here.
