# Results — Erdős #256, f(6), submission 8vpvr9, regenerated 27 December 2026

Source: github.com/Mandrilsquad1441/erdos-resultados, folder `erdos256`, commit 96b67bcf45d64e8f99edcc919e528fb7449af4bc
(fresh copy, nothing edited; the counting copy is `tree2.c` plus `tree2_inst.diff`). Compiled with `cc -O3 -DMAXN=6 tree2.c -lm`
(gcc 13.3.0, x86-64, glibc 2.39). Every tree run used NPASS=8, KCAP3=2097152 and Kmax 12, as the repository does.

## tree2.c runs (26 in all)

| run | r | passes | 2-tori | unresolved (stuck2) | bad lines | tuples among bad lines | bad-line files vs published |
|---|---|---|---|---|---|---|---|
| val5 below | 63.22 (n = 5) | 1 | 57,404 | 0 | 0 | — | (not published) |
| val5 above | 63.23 (n = 5) | 1 | 57,404 | 0 | 668 | all (1,3,4,5,7) | (not published) |
| A (Theorem 1) | 57.515 | 8 | 5,517,412 | 0 | 3,039 | all (1,4,5,9,13,14) | 8 of 8 byte-identical |
| C (Theorem 2) | 57.75 | 8 | 5,517,412 | 0 | 3,045 | 3,039 × (1,4,5,9,13,14), 6 × (3,7,10,13,16,23) | 8 of 8 byte-identical |
| IA (counting copy) | 57.515 | 8 | 5,517,412 | 0 | 3,039 | all (1,4,5,9,13,14) | 8 of 8 byte-identical to A |

SHA-256 of the bad-line files (first 16 hex digits; full sums in `SHA256SUMS`, per-pass detail in `summary.txt`):
A and C p1–p7 share files: p1 813e7b095dbd2821, p2 185a1660d28c7381, p3 b3c60d05a13a0741, p4 46f1f315307c151f,
p5 7e46b5b6f2445348, p6 9c3c94f3de804d08, p7 474d5255b26de26d; p0 differs (A c77b18701347a581, C 22b9524d7175fc4d,
the file holding the six b lines). Each equals the published file of the same name in `datos/`.

The counts of dismissed lines are not identical to the published logs (A: lines_cov 14,083,980,266 vs 14,083,977,840,
lines_direct 400,952,673 vs 400,908,467; C: 14,116,451,404 vs 14,116,448,856 and 402,033,280 vs 401,988,495; relative
differences 1.7·10⁻⁷ and 1.1·10⁻⁴). Which grid points qualify as centres depends on last-bit floating-point results,
so this is expected; the tori, the unresolved count and the bad lines agree exactly. Our own runs are deterministic: the
counting copy reproduced run A's line counts exactly.

## Counters (run IA, r = 57.515; used in ROUNDING.md)

largest ‖V_i‖ 82 · largest Σ‖V_i‖ on a 2-torus 228 · smallest Lemma-4 factor at an accepted radius 0.129856 (bound needs > 0.1185)
· smallest |sin| at an accepted centre 0.146730 · largest |u| covered 1150.004 · smallest covering slack ρ − |z|/|u| 1.37·10⁻¹³
· smallest F/r at a direct dismissal 1.000000116 (margin 1 + 10⁻⁷) · smallest F/r at a grid dismissal 1.000917 (margin 1 + 10⁻⁹)
· lines reaching the rational grids 3,039, largest entry 14. Disc enlargement from the product slack δ₀ ≥ 1.88·10⁻¹¹/228 = 8.2·10⁻¹⁴,
about 175 times the covering test's rounding bound 4.7·10⁻¹⁶.

## The G₂ torus (method B's leftover)

`g2check.py` at 57515/1000 and 5775/100: output identical to the published files apart from the timing line
(k = 26, S₂₇/S₂₆ = 57.52513402360058, 31,962 lines; k = 30, S₃₁/S₃₀ = 57.80635773017324, 42,170 lines).
Independent route (`g2_moments_quadrature.py`, 40 digits, equispaced N = 191 and N = 211 agree):
S₂₆/S₂₅ = 57.4414191296, S₂₇/S₂₆ = 57.5251340236, S₃₀/S₂₉ = 57.7430321902, S₃₁/S₃₀ = 57.8063577302,
so the least k is 26 at r = 57.515 and 30 at r = 57.75, as the submission says.

## Lemma 6, the exact values (`lemma6_indep.py`, sympy + mpmath)

| tuple | degree of g | roots of (up − g) on [−1,1] | control: roots of (low − 10⁻³⁰ − g) | rational x₀ with g(x₀) ≥ low | 60-digit M² |
|---|---|---|---|---|---|
| (1,4,5,9,13,14) | 46 | 0 | 2 | yes | 57.514369023624003089239434712677791… |
| (3,7,10,13,16,23) | 72 | 0 | 2 | yes | 57.70329454750974972061697814329… |

Enclosures (from the submission, reproduced by its `refine_max.py`): 57.514369023624003089239434712677 ≤ f(6)² <
57.514369023624003089239434712679, and 57.70329454750974972061 ≤ M(3,7,10,13,16,23)² < 57.70329454750974972063.
f(6) = 7.583822850226922533481…

## Not done on 27 December

Method B (`LEAFMOM=1`), the counting copy at r = 57.75, and the author's brute-force programs. See README.md.
