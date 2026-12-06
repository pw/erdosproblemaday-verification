# #677 boundary case m = n+k: a self-contained proof (6 December 2026)

Statement: lcm(n+1,…,n+k) ≠ lcm(n+k+1,…,n+2k) for every k ≥ 2, n ≥ 0.
PRIORITY: this is Theorem 19 of P. Danesh and R. Bianchetti, "Prime-Power Transport and a Three-Site Reduction",
IJMTT 72(9) (2026), DOI 10.14445/22315373/IJMTT-V72I9P101 (Sylvester–Schur + Nagura; they also show any
counterexample to #677 has m > 5k). Our July page asserted the boundary case without proof text.
PROOF.md: a short proof by a different route (Sylvester–Schur replaced by the bound C(n+2k,2k) ≤ lcm(1..2k−1),
with Hanson 1972: lcm(1..N) < 3^N, giving n < 4k; then Nagura 1952, x ≥ 25: prime in (x, 6x/5); finite cases).
check.py (ours, 8 s): no equality for 2 ≤ k < 40, n < 3000; none for n+k ≤ 24; step checks; positive control
lcm(3,4,5) = lcm(4,5,6).
referee/: a separately briefed AI referee (Claude Opus 5.5) — verdict HOLDS WITH FIXES (fixes applied on the page:
priority, full citations, the five named small cases). Its own exponent-comparison checker (ref_check.py) and step
checks (ref_steps.py): no equality for k ≤ 150, n < 6k and k ≤ 12, n ≤ 3000; Hanson to N = 6000; Nagura
(strict) for x in [25, 150000]; for k ≤ 30000 the only x in [k, 5k) with no prime in (x, x+k] are
(x,k) = (7,2), (8,2), (7,3), (13,3), (23,5), i.e. (n,k) = (5,2), (6,2), (4,3), (10,3), (18,5).
