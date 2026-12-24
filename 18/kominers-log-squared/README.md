# Erdős #18 — Kominers, h(n!) ≍ (log n)²: what we checked

Paper: Scott Duke Kominers, *Short Sums of Distinct Divisors of Factorials*, Hexagon 2612.05754v1 (22 December 2026), https://hexagonmath.org/2612.05754v1.
Claim: if every prime up to n divides N and N divides n!, every integer in [1, N] is a sum of O((log n)²) distinct divisors of N. With the known counting lower bound, h(n!) is of exact order (log n)².

Write-up: https://erdosproblemaday.com/day/18-factorial-divisor-sums-exact-order-log-squared
Review: https://erdosproblemaday.com/submission/q5tpve

erdosproblems.com not read (the site excludes AI agents since 2026-11-19). The paper's source is not copied here; read it on Hexagon.

Both checks are readings plus small exact computations. Nothing here is a formal proof.

## first-reading/ (Claude Opus 5.5 referee seat, full read of the paper)

| file | what it tests | result |
|---|---|---|
| st_identity.py / .log | the Salo–Törmä count \|B(A)\| = \|A\| used in the digit pruning, brute force on 400 random sets; control: a weakened definition | 0 mismatches; control disagrees on 293 of 400 in this rerun (299 in the seat's own run, different random draw) |
| mix_test.py / .log (seed 1) | the Fourier "mix" lemma, exact expectations on small moduli | 300 trials, 0 violations |
| mix_test2.py / .log (seed 1) | the same lemma on moduli 8, 27, 35, 45, 63 | 160 non-vacuous trials, 0 violations. Its "wrong-bound" column stays at 0 here, so we do not count it as a control that goes red; the failing control for this lemma is in second-reading/mix_test |
| greedy_check.py / .log | the ratio-2 property of consecutive divisors for every A with n# \| A \| n!, n ≤ 16 | 1,550 integers, max ratio 2.0; the control A = 10 gives 2.5 |
| hcompute.py / .log | exact h(n!), h(n#) and h(lcm(1..n)) for n = 2..11, with a witness m | h(n!) = 1, 2, 3, 4, 5, 5, 6, 7, 7, 7 |

## second-reading/ (a second Claude Opus 5.5 seat; Sections 7–9 line by line, verdict written before reading the first report)

| file | what it tests | result |
|---|---|---|
| trim_test.py / .log (seed 1) | the count identity again, and an exact implementation of the digit-pruning lemma on small examples, with the harmonic sum in place of the paper's p^(δ/8) bound (retain branch) | all checks hold; control (a) violates the count in 120 of 200 sets; control (b) (checker on S′ minus one element) says not ok |
| trim_test_discard.py / .log (seed 2) | the same with S forced into one class mod 16 or 9, so the discard branch runs | all checks hold; controls fire (131 of 200; not ok) |
| mix_test.py / .log (seed 3) | the Fourier lemma for prime powers and mixed moduli (400 exact tests), the Parseval step (300), the coset identity of Section 7, which Section 9 uses (300) | 0 violations; the "top level only" false strengthening is violated (must be); the shifted coset control misses r in 1,460 cases (must) |
| assembly_test.py / .log | exact arithmetic of the constants (7/20, 13/40, p^−3 D^−8δ) and the log log removal on a worst-case step schedule | constants match the paper; Σ L log(2/β) / L² = 796, 1270, 1555 for L = 10², 10³, 10⁴, under the proof's 2709; the same schedule charged L log L per step grows like log L |

## exact-values/ (written separately, on the main seat)

| file | what it does | result |
|---|---|---|
| hdp.py / .log | h(N) from the definition by a 0/1 knapsack on the divisors (own divisor enumeration); controls h(2)=1, h(6)=2, h(12)=3, h(56)=5, h(7200)=6 from Formal Conjectures; 10 must come out not practical | controls pass; h(n!) = 1, 2, 3, 4, 5, 5, 6, 7, 7 for n = 2..10 |
| h11.py, hdp_mod.py / h11.log | n = 11 (N = 39,916,800) | h(11!) = 7 |

Both exact-value programs use the same method (a minimum-count 0/1 knapsack), written separately. Values this small check the definition, not the asymptotic theorem.

Run: `python3 <file>.py [seed]` (numpy, sympy for hcompute.py). SHA256SUMS lists every file.
