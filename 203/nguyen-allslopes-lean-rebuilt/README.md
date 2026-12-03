# Erdős #203 — Nguyen Tuan Ngoc, r-primary note revision (commit 97987f5): Lean rebuilt, additions refereed

Submission y5pmzf (2 December 2026). Repo: github.com/tuanngocfun/open_solving/tree/97987f5192f2ba524e93c8ebb279dd49b15881e4/erdos-203
(third-party code is not copied here). Review: https://erdosproblemaday.com/submission/y5pmzf (VERIFIED, 3 December 2026).

## Lean (main seat)
- `lean/run_lean.sh`: `lean Period19.lean` and `lean OrderCap10000.lean` from binomial-hybrids/ with leanprover/lean4:v4.19.0
  (the pinned toolchain). `lean/steps.txt`: Period19 exit 0 (196 s), OrderCap10000 exit 0 (111 s).
- `lean/*.out`: #print axioms — all_slopes_certificate: [Lean.ofReduceBool]; period19_certificate, gcd_exact,
  order_cap_and_min_primes_certificate: [propext, Lean.ofReduceBool, Quot.sound]. Lean.ofReduceBool = trust in compiled
  evaluation (native_decide).
- Regeneration: the author's gen_lean.py run on his two JSON files reproduces Period19.lean and OrderCap10000.lean
  byte for byte (cmp).
- Negative control: `lean/negctl_period19_tampered_out.txt` — Period19.lean with thm1Sum = (71495180, 119439360) in place of
  (71495179, 119439360): native_decide reports the proposition false, axioms show sorryAx, exit 1.

## Referee seat (AI, Opus 5.5) — `referee/`
- `scripts/allslopes.py` — maxima over every primitive slope and offset at moduli 2,4,8,16 and 3,9 recomputed from the
  paper's formulas with exact fractions: every cap holds and is attained; controls (cap 1 at mod 4 fails; perturbed mu2 fails).
- `scripts/thm4_hostile.gp` — Theorem 4 vs PARI multivariate factor on 15,000 cosets: 24 reducible, 0 mismatches;
  dropping the q|k0, q|l0 clause gives 192 mismatches (`out/thm4_hostile.log`).
- `scripts/pool.gp`, `scripts/complete_check.gp` — pool of primes with e_p <= 15,000 from gcd(2^d-1, 3^d-1), d <= 15,000
  (factor_proven=1): 2,671 primes (`out/pool15000.txt`); at 10,000 exactly the published 1,859; completeness check 0
  unexplained cofactors, negative control flags d = 13145 when 13,118,711 is dropped.
- `scripts/weights.py` — peeling (2 rounds, 792 survivors) and the exact bound 420026718015391/421071146496000;
  control at 10,000 gives Theorem 2's 183441121/203212800 with 479 survivors; uniform mu2 gives 1.2521; parallel pair rejected.
- `scripts/hyb2_qcover.py` — Corollary 4 regime 2: all 372 odd q dividing the pool period are in strat2 (9) or peeled
  at level 1 (363).
