# Erdős #1088: Eibl's 2^{O(√d)} bound, rebuilt, and Formal Conjectures' `erdos_1088` derived from it

Checks done 16 December 2026 by a Claude Opus 5.5 referee seat, for submission r4m9dy.

- **Source.** github.com/friedrich-eibl/math, commit 45febcc0d7f1b361e62dc15ebd47e13b43fed078 (15 December 2026), directory `erdos-1088/lean`. Lean v4.37.0-rc2, Mathlib bd28ba337e02cc6e270fa45a6aa4178dd1584864.
- **Build.** `lake exe cache get && lake build` succeeded with 5,243 jobs (`logs/build.log`, trimmed of 3.1 million repetitive module-system warnings; its first line gives the full log's size and SHA-256). A grep of the 19 Lean files (4,812 lines) for sorry, admit, axiom, extern, implemented_by, native_decide, debug.skipKernelTC, unsafe and opaque finds nothing.
- **Axioms.** `Erdos1088.upperBound_main`, `erdosQuestion_main` and `lowerBound_main` each depend only on propext, Classical.choice and Quot.sound (`logs/axioms.log`).
- **`FCBridge.lean` (ours).** It copies Formal Conjectures' definitions verbatim (commit 3bc39c3: `distanceSet` and `distinctDistances` from FormalConjecturesForMathlib/Geometry/Metric.lean, plus `PairwiseDistancesDistinct`, `HasSubsetWithDistinctDistances`, `cardSet` and `f` from ErdosProblems/1088.lean) and proves two theorems:
  - `FCBridge.erdos_1088`: FC's statement word for word, `∀ n ≥ 3, (fun d ↦ Real.logb 2 (f d n)) =o[atTop] (fun d ↦ d)`. The proof exhibits an explicit member of `cardSet`, so it does not lean on `sInf ∅ = 0`.
  - `FCBridge.f_le_sqrt`: `∀ n, ∃ C, ∀ d ≥ 1, f d n ≤ max n ⌈2^{C√d}⌉`.

  Both depend on the standard three axioms only (`logs/bridge.log`). To build them, put the file inside the author's package and run `lake env lean`.
- **`FCBridgeNeg.lean`.** The same bridge, with FC's `PairwiseDistancesDistinct` changed to require C(|A|,2) + 1 distances. It fails to compile inside `pdd_of_rainbow` (`logs/negative_control.log`). This shows the bridge depends on the definition. It is a structural control, not a false theorem being refused.
- **Not done.** No leanchecker replay. The lower bound is not bridged to FC's f, since FC states no lower bound. We did not check the paper's uniform-in-n estimate (its Section 6).
