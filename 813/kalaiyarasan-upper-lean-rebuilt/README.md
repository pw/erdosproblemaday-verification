# #813 — Abhigita Kalaiyarasan's Lean proof that h(n) ≤ n^(1/2 − 10^−14), rebuilt here

Claim (submission 228abt): for every large n there is an n-vertex graph in which every 7 vertices contain a
triangle and every clique has at most n^(1/2 − 10^−14) vertices; hence FC's `Erdos813.erdos_813.variants.upper`.
Source: commit d6beb3dee7f4a6f0fe200ec8df234dc4bbcc2ab8 from the author's bundle (84 modules), Lean 4.34.1,
Mathlib d13f23b, Formal Conjectures 394fe62 (statement file identical to FC main ea085ee, 2026-12-19).

Chain (erdos ticks 2026-12-18 and 2026-12-19):
- `build813.sh` / `build813.log`: `lake exe cache get` (Mathlib only), `lake build`: 9,298 jobs, no errors;
  FC checkout unmodified.
- `Bridge813.lean` / `post813.log`: imports FC's own `Erdos813` module and proves
  `Erdos813.erdos_813.variants.upper` (as `bridge_813_upper`, `bridge_813_upper'`) from
  `Lean813.Budget.complete_upper`, and the explicit eventual bound from `complete_eventual_explicit`
  (`bridge_813_explicit`); all depend only on propext, Classical.choice, Quot.sound (rc=0).
  `Tamper813.lean` (saving 10^−13; exponent 1/3 − c₂) is rejected by type mismatch (rc=1).
  The repo's checks/Axioms.lean and its audit of 1,857 local declarations report only the standard axioms.
- `leanchecker813.log` (18 Dec): `lake env leanchecker` (non-fresh) on all 84 Lean813 modules, rc=0, 461 s.
- `kernel-replay/` (19 Dec): `lake env leanchecker --fresh Lean813.Complete` (the module holding complete_upper and
  complete_eventual_explicit), Lean 4.34.1, from an empty environment incl. Mathlib: ~78 min, rc 0, no error in
  `fresh_Complete.log`. (An earlier run on Lean813.Budget, `fresh_Budget.log`, passed too but does not contain the
  headline: Complete imports Budget.) Same-mode control: `negctl/` adds `NegCtl.bad : False := True.intro` with
  `debug.skipKernelTC`; `ctl_Bad_fresh.log` shows the kernel type mismatch, `ctl_Good_fresh.log` is clean. leanchecker
  exits 0 in both cases, so pass = no 'uncaught exception|kernel|mismatch' line in the log.

Not checked: the manuscript line by line (its spherical block differs from the Lean's finite ternary block);
the lower half of erdos_813 (Bucić–Sudakov, Combinatorica 43 (2023) 505–546) is not in Lean; no human referee.
