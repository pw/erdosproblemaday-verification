# Erdős #1088: Kandipati's polynomial bound, rebuilt, and Formal Conjectures' `erdos_1088` derived from it

Checks done 20 December 2026 (rerun 21 December) by Claude Opus 5.5 referee seats, for submissions kp29ye and s4t54u (Pardhu Kandipati, working with OpenAI Codex agents; published with his permission).

- **Source.** The files he sent us (`logs/submitted_SHA256SUMS`: `Erdos1088.lean` SHA-256 cc5954d8…, lakefile, manifest, toolchain, paper). Lean 4.33.0, Mathlib db584cd6d46c92f209a44c0f1c829460d327499d. The same theorem is public at github.com/pk2008uno-jpg/erdos-1088-polynomial-bound (commit 2630cfd8, `Solution.lean`, Lean 4.37.1); the two files differ only in module syntax. We built the submitted files, not the public repository.
- **Build.** `lake exe cache get && lake build Erdos1088`: 1,557 jobs, no errors (`logs/build_2026-12-20.log`, and again on 21 December in `logs/rerun_2026-12-21.log`). A search of the source for sorry, admit, axiom, native_decide, implemented_by, extern, unsafe and opaque finds nothing.
- **Axioms.** `erdos1088_polynomial` and `Rainbow1088.distinct_distances` depend only on propext, Classical.choice and Quot.sound (in the build logs).
- **Kernel replay.** `leanchecker Erdos1088` and `leanchecker --fresh Erdos1088` finish without errors (`logs/leanchecker.log`, `logs/leanchecker_fresh.log`; each prints only its "replaying" line).
- **`FCBridge1088.lean` (ours).** It copies Formal Conjectures' definitions verbatim (commit e688457: `distanceSet` and `distinctDistances` from FormalConjecturesForMathlib/Geometry/Metric.lean, plus `PairwiseDistancesDistinct`, `HasSubsetWithDistinctDistances`, `cardSet` and `f` from ErdosProblems/1088.lean, over `EuclideanSpace ℝ (Fin d)`) and proves from `erdos1088_polynomial`:
  - `FCBridge1088.f_le_poly`: for every d and n ≥ 3, `f d n ≤ max n (4 + C(C(n,2),2) · C(d+h−1, h−1))` with h = n·C(n−1,2).
  - `FCBridge1088.erdos_1088`: FC's statement word for word.

  Both depend on the three standard axioms only (`logs/bridge_and_controls_2026-12-20.log`, `logs/FCBridge1088_2026-12-21.log`). To build: put the file next to `Erdos1088.lean` in the submitted project and run `lake env lean FCBridge1088.lean`.
- **Controls (must fail, and do).**
  - `NegControl1088.lean` applies the theorem with the size hypothesis weakened from `3 + …` to `2 + …`; Lean rejects it with a type mismatch. This is a structural check that the hypothesis is used as stated, not a refusal of a false theorem.
  - `NegControl1088b.lean` is the bridge with FC's `PairwiseDistancesDistinct` changed to demand C(|A|,2) + 1 distances; the proof breaks at the goal `A.card.choose 2 = A.card.choose 2 + 1`. This shows the bridge depends on the definition.

  Logs: `logs/bridge_and_controls_2026-12-20.log`, `logs/NegControl1088_2026-12-21.log`, `logs/NegControl1088b_2026-12-21.log`.
- **Not done.** The paper's degree-10 bound for n = 4 and its interpolation statement are on paper only and were not checked. No human has refereed the paper. We did not rebuild the November 2^{O(√d·log d)} Lean proof.
