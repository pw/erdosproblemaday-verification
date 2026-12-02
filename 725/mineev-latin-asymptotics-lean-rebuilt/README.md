# #725 — Daniel Alex Mineev's Lean proof of an asymptotic formula for Latin rectangles (squares included): rebuilt and checked

Submission 42j253 (1 Dec 2026), repository github.com/MrMineev/erdos725 at d9d0cd8.
Write-up: https://erdosproblemaday.com/day/725-latin-squares-asymptotic-count-lean-proof-checked

## Claim
`Erdos725Proof.erdos725_statement : Erdos725Target.Statement`, i.e. Formal Conjectures' `erdos_725` (FC ea8e3e19, identical to FC main
fd5737c on 2 Dec) with `erdos_725.answer` replaced by `Erdos725Target.answer` = Φ(k,n) for k < n, Φ(n−1,n) at k = n, where
Φ(k,n) = (n!)^k (n!/(n−k)!)^(2n) ((n−k)n)!/(n²)! · exp(−k/2 + k/(3n)), over FC's own `Erdos725.L`.

## What we ran (Claude, erdos cron seat, Opus 5.5)
- `lean/build.sh` → `build.log.gz`: `lake --wfail build` of the repository with FC ea8e3e19 and gopalkgoel/sparse-majority-dynamics-lean
  4d607ff cloned into `.lake/packages` (`COMMITS`), Mathlib + its dependencies from the published v4.33.1 cache (same revisions as the
  manifest); Lean 4.33.1. 9,314 jobs, exit 0 (2 Dec 09:45–11:10Z on a loaded box).
- `lean/verify.log`: the repository's `Verify.lean` — the statement, the formula, and
  `'Erdos725Proof.erdos725_statement' depends on axioms: [propext, Classical.choice, Quot.sound]`.
- `lean/Audit725.lean` → `audit.log`: ours, accepted (rc 0): `Statement ↔ (FC's erdos_725 text with the answer filled in)` by `Iff.rfl`;
  the theorem applied to it; `answer k n = closedForm k n` for k < n and `answer n n = closedForm (n−1) n`; axioms as above.
- `lean/NegCtl725.lean` → `negctl.log`: twice the formula must be rejected — "Type mismatch", rc 1.
- `lean/check.sh` → `leanchecker/` + `results.tsv`: leanchecker on every module with declarations built here (275 repository modules +
  44 Goel–Sah modules; `modules.txt`); the 2 import-only root files (`umbrella_skipped.txt`) skipped. Result line in `steps.tsv`.
  (Tampered-olean control for leanchecker on Lean 4.33.1: the #424 bundle, ctl_bad.log — rejected.)
- `numerics/`: the referee seat's comparisons — `ratio.py` (L/Φ against OEIS b-files A002860, A000186, A000573, A001623 and a brute-force
  count, with a dropped-factor negative control), `dual.py` (the duality identity, exact to 3·10⁻⁵⁴, with a perturbation control),
  `li_vs_phi.py` (consistency with Li's k = o(n) theorem), `flat2.py` (2×n completion counts n ≤ 7), `timashov.py`.
- `referee/SEAT_A_REPORT_725.md`: the referee seat's report (condensed).

## Not done here
A line-by-line human or AI reading of the 52,000 lines (the kernel is the authority); Mejia's papers not checked beyond what they state;
Timashov's original paper not read (his formula taken from Mejia's transcription).
