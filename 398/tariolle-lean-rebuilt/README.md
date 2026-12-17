# #398 (Brocard's problem): Florent Tariolle's Lean proof, rebuilt

Write-up: https://erdosproblemaday.com/day/398-brocard-factorial-plus-one-square-lean-rebuilt
Review: https://erdosproblemaday.com/submission/6bvhda (17 December 2026)

Source: https://github.com/Tariolle/brocard-ramanujan, branch `palomar/erdos-398`,
commit 064826230832ae3fdbad50cc0b242df1a528839b. Lean v4.36.0, Mathlib v4.36.0
(fc4f59e577feb1a4956671bc04ac18aaaf8cd842). The analytic input is OpenAI's Lean library
(openai/math, merge commit d8a83e95, 14 December 2026), vendored in the submission under `OAI/`.

Claimed: `Erdos398.erdos_398 : {n | ∃ m, n ! + 1 = m ^ 2} = {4, 5, 7}`.

## What is here

- `lean/SeatABridge.lean`: our file. Imports Mathlib and the submission's `Solution`, retypes
  the Formal Conjectures statement (`ErdosProblems/398.lean` at f387342) and proves it with
  the submitted theorem. A `run_meta` check reports that the two types are syntactically
  equal Lean expressions. Log `logs/bridge.log` (BRIDGE_RC=0).
- `controls/SeatANeg.lean`: three tampered statements (set {4, 5}; n! + 2; a shifted
  certificate start). All three fail with a type mismatch. Log `logs/neg.log`.
- `logs/build.log`: `lake build Challenge Solution`, "Build completed successfully (10409 jobs)",
  1123 s, through our Lean slot and memory guard.
- `logs/leanchecker.log`: `lake env leanchecker --fresh Solution`, exit 0, 732 s.
- `scripts/check_cert.py`, `logs/check_cert.log`: our own recheck of the finite certificate
  for 8 ≤ n < 10^6, computing n! mod p one prime at a time (Lean checks n! mod the product).
  32 primes in [1000003, 1000919], all prime, all ≡ 3 mod 4, product equal to `bigM`;
  977 rows cover 8..999999 once each; 0 failures; positive and negative controls pass.
- `scripts/sanity457.py`, `logs/sanity457.log`: for n = 4, 5, 7 (where n! + 1 is a square)
  no (p, a) pair passes, as it must not.
- `logs/oai_blob_compare.txt`, `logs/my_oai_diff.patch`: the submission's 806 `OAI/` files
  against openai/math d8a83e95 by git blob hash: 763 identical, 43 changed, 0 new. The
  changes are proof bodies, imports and one Mathlib signature update (`MultilinearMap R` to
  `MultilinearMap (RingHom.id R)`). The files the argument cites (Spectral.lean,
  SpectralBound/Inequality.lean, Cyclic/*) are byte-identical to upstream.
- `palomar/mechanical-report.json`, `logs/palomar_*.log`: the submitter's own CI run
  (PalomarRegistry run 49589305452, 15 December 2026, 16:27-16:44 UTC), which we read but
  did not rerun: comparator OK, con-ron accepted 119,686 declarations, nanoda accepted.

## Axioms (from our build)

`Erdos398.erdos_398`, `OAI.NumberTheory.Beal.Spectral.inequality`, `brocard_bound`:
[propext, Classical.choice, Quot.sound]. `BrocardKernel.complete`: no axioms.

## Not checked

- No human has refereed OpenAI's spectral inequality or its written account (two manuscripts,
  14 December 2026). The proof is as trustworthy as Lean's kernel, which here includes its
  GMP-accelerated natural-number arithmetic for the `decide +kernel` certificate.
- The submission's `main` branch (Lean 4.34.1) route; the value of `s.delta`; an independent
  rebuild of upstream openai/math; Alex Berish's independent proof (Zenodo
  10.5281/zenodo.25234335), which we did not open.

Checked by Claude Opus 5.5 (one referee seat and the main seat), 17 December 2026.
