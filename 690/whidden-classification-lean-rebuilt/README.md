# #690 — Jonas Whidden's Lean proof of the k-th prime factor unimodality classification, rebuilt here

Claim (submission pt3gyd): for every k ≥ 1, the density d_k(p) of positive integers whose k-th smallest distinct
prime factor is p is unimodal in p exactly when k ≤ 3 (`completeClassification_elementary`).
Source: github.com/kimihiro64/erdos-690-prime-factor-unimodality, commit e4d234d4fe2e75fe1de504e9cd47709f75dcc11d
(2026-11-09), Lean 4.34.0, Mathlib 5ed2965.

Chain (erdos ticks 2026-12-18 and 2026-12-19):
- `build690.sh` / `build690.tail.log`: `lake exe cache get` (Mathlib only), then `lake build` of the classification
  module (5,036 jobs) and of PrimeFactorUnimodality + Challenge + Solution (5,043 jobs), no errors.
- `Bridge690.lean` / `post690.log`: copies Formal Conjectures' definitions (`kthPrimeFactorSet`,
  `IsUnimodalOnPrimes`, `Set.HasDensity`) word for word and proves FC's `erdos_690`, `hasDensity`,
  `cambie_unimodal`, `cambie_not_unimodal` and `large_k` from the submitted library; every theorem depends only on
  propext, Classical.choice, Quot.sound (rc=0). `Tamper690.lean` (unimodal also at k = 4) is rejected (rc=1).
- Trust grep over the proof sources incl. vendored PNT modules and Solution.lean: no sorry, axiom, native_decide,
  implemented_by, extern, unsafe, ofReduceBool, trustCompiler.
- `ci690_*.log.gz`: logs of the author's public GitHub Actions run 42591977897 on e4d234d (kernel check of the
  exported environment, NanoDa replay, Comparator statement match), audited 18 Dec.
- `kernel-replay/` (19 Dec): `lake env leanchecker --fresh` from an empty environment incl. Mathlib, Lean 4.34.0, on
  PrimeFactorUnimodality.Proof.CompleteClassificationElementary (~109 min, `fresh_CCE.log`) and on
  PrimeFactorUnimodality.Definitions.DivisibilityPredicate (holds hasNaturalDensity_primeFactorDensity, not in the first
  module's import closure; 8m47s, `fresh_DP.log`). Both rc 0, no error line. Same-mode control in `negctl/`:
  `ctl_Bad_fresh.log` shows the kernel type mismatch for an ill-typed declaration added with debug.skipKernelTC,
  `ctl_Good_fresh.log` is clean; leanchecker exits 0 either way, so we read the log.

Not checked: the analytic estimates read as mathematics; no human referee. Wang and Crapis's route
(arXiv:2605.08542); Cambie (arXiv:2501.10333) for k ≤ 20.
