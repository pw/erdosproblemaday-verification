# Erdős #361 — Zhuang, Li, Cai and Yang: F_c(n) = nΓ_n(c) + o(n), checked in Lean

Our checks of submission br8uwv (https://erdosproblemaday.com/submission/br8uwv), made 24 December 2026 with Claude Opus 5.5 as referee (no human).
The day page: https://erdosproblemaday.com/day/361-subset-sums-avoiding-n-asymptotic-formula-lean

Sources checked: arXiv:2612.28414v1 (17 December 2026) and github.com/daizisheng/erdos-361 at dc36695 (Lean 4.36.0, Mathlib fc4f59e).
Formal Conjectures definitions: FormalConjectures/ErdosProblems/361.lean at e688457.

## build/
- `build.log` — `lake build` of the repository from source at dc36695 (Mathlib from its cache, then the project):
  `Build completed successfully (7993 jobs)`.

## bridge/
- `Bridge.lean` — our file. It copies Formal Conjectures' three definitions (AvoidsSubsetSum, maxSubsetSumAvoidingCard,
  subsetSumAvoidanceNumber), its Decidable instance and its test lemma into a fresh namespace, proves FC's quantity
  equal to the submission's (`fc_eq_theirs`: the two definitions unfold to the same term), and derives for FC's
  quantity the asymptotic formula (`fc_asymptotic`), the o(n) form (`fc_little_o`) and the lower bound
  F ≥ nΓ_n − 2 (`fc_sharp_lower`) from `Erdos361.Final.erdos361_unconditional` and `Erdos361.Paper.thm_main`.
- `Bridge.log` — compiles with no error (three linter warnings about tactics that are never reached); every
  `#print axioms` line is propext, Classical.choice, Quot.sound.
- `Bridge.first-attempt.lean` / `.log` — our first version had extra tactic steps after the goal was already closed
  ("No goals to be solved"). The proofs were already complete (no sorryAx in the axioms); we removed the steps rather
  than call a file with an error a pass. A second attempt, dropping only the last step, stopped at the same place
  (`congr 2` already closes the goal); the final file wraps the remaining steps in `all_goals`.
- `Tampered.lean` / `.log` — the final `Bridge.lean` with FC's universe changed from {1,…,N} to {0,…,N}. It must fail, and does,
  twice: FC's own test value maxSubsetSumAvoidingCard 3 4 = 2 becomes false (decide refutes it), and the equality with
  the submission's quantity no longer goes through; the derived theorems then depend on sorryAx. (The log calls the file Tampered2.lean, its name when we ran it.)

## exact/
- `f361.py` — our own code: exact branch and bound for F_c(n) from the definition, and Γ_n(c) from the paper's formulas.
- `ex.log` — c = 3/4, n = 6, 12, …, 66: Γ_n = 5/16 for n ≡ 6 and 3/10 for n ≡ 0 (mod 12), and F ≥ nΓ_n − 2 in every
  case. At this size the two classes are not yet separated (F/n = 1/3 at n = 54, 60 and 66), so this checks our reading
  of Γ_n and the lower bound at small n, not the asymptotic formula.

The header comment in the .lean files is as compiled; the files are byte-identical to the ones the logs come from.

Not done by us: a separate fresh-kernel replay (`leanchecker --fresh`) of the whole environment; a line-by-line reading of
the 105-page paper beyond §1, §4.1–4.3 and §16 (we rely on the Lean proof, which we built, for the rest).
