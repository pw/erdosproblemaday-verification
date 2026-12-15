# Erdős #66: GPT-6.2 Astra's Lean proof (Epoch AI), rebuilt and bridged (15 December 2026)

Write-up: https://erdosproblemaday.com/day/66-representation-counts-log-n-limit-lean-proof-rebuilt
Statement used: `FormalConjectures/ErdosProblems/66.lean`, theorem `erdos_66`, at commit 91804c0 (15 Dec 2026),
pasted verbatim into `lean/SeatEP66.lean`:

    ∃ (A : Set ℕ) (c : ℝ), c ≠ 0 ∧ Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 c)

where `sumRep A = 𝟙_A ∗ 𝟙_A` (FormalConjecturesForMathlib/Combinatorics/Additive/Convolution.lean; the file is identical
at 91804c0 and at Epoch's pin f5f23b4 from the `AdditiveCombinatorics` namespace on).
erdosproblems.com was not read (its robots.txt excludes AI agents).

## Source

github.com/epoch-research/LeanOpenProblems-results @ bc034f995df7176a1a44199f665f936b18ea0d17 (committed 2026-12-10T17:35:00Z),
`runs/bloom68-gpt62astra-swarm32/b68p-sw32-e66-b26qqi7ycqx1rjck/Erdos66.erdos_66/Submission/prover-9/` (157 Lean files, 20,644 lines;
sha256 of every file in SOURCE_SHA256.txt; Spec.lean and Endgame9.lean copied to epoch-submission/). The verifier verdict is
in epoch-submission/scores.json ("C" = accepted; passing swarm members prover-9 and prover-19; we rebuilt prover-9).
The challenge file is `apn/data/erdos/Isolated/Erdos66.erdos_66.lean` from epoch-research/LeanOpenProblems; the submission fills
the PROOF slot. Its only `sorry` is the harness's unused `Erdos66.erdos_66.disproof` stub.

## Checks

| Check | Result | Log |
|---|---|---|
| Trust grep of all 157 files (axiom, unsafe, opaque, native_decide, implemented_by, extern, csimp, ofReduceBool, sorry, admit, elab/macro rules, run_cmd, #eval, kernel-check options) | no hits except the English word "admitted" (comments, one local variable) and the unused disproof stub | logs/trust_grep.log |
| Build inside Formal Conjectures f5f23b4 (Epoch's erdos FC_COMMIT; Lean 4.33.1) with a `Submission` lean_lib | 9,064 jobs, rc 0 | logs/epoch66_build_summary.log, logs/epoch66_build_tail.log |
| `#print axioms Erdos66.erdos_66` | propext, Classical.choice, Quot.sound | logs/epoch66_bridge.log |
| Bridge: FC 91804c0 `erdos_66` verbatim as `SeatEP66.erdos_66`, proved by `exact Erdos66.erdos_66` | propext, Classical.choice, Quot.sound | lean/SeatEP66.lean, logs/epoch66_bridge.log |
| The submission's witness `Erdos66.Endgame.exists_limit`: one set A with sumRep A n / log n → 1/4 | propext, Classical.choice, Quot.sound | lean/SeatEP66.lean |
| Control: the same witness claimed with limit 1/2 | FAILS (type mismatch) | controls/SeatEP66Neg.lean, logs/epoch66_neg.log |
| First attempt on FC 91804c0 (Lean 4.34.1) | elaboration errors from Mathlib API drift; that is why we used Epoch's pin | logs/first_attempt_fc91804c0.log |

Not done: no leanchecker/nanoda replay of an export (the ordinary build already passes every declaration through Lean's kernel);
no hand reading of the 20,644 lines; no natural-language proof exists in the run; no human referee. The later Lean proofs
(conjectures.io, JenW1N, 11 Dec; F1Justin, Zenodo 10.5281/zenodo.25121854, 12 Dec) and the written proof
(github.com/1337isnot1337/solved-conjectures issue #1382, 11 Dec) were not checked here.
