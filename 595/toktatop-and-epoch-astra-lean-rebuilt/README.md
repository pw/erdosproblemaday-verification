# Erdős #595: two Lean proofs, rebuilt and bridged (15 December 2026)

Write-up: https://erdosproblemaday.com/day/595-k4-free-graph-not-countably-triangle-free-lean-proofs-rebuilt
Formal Conjectures statement used everywhere: `FormalConjectures/ErdosProblems/595.lean` at commit 91804c0
(definition `IsCountableUnionOfTriangleFree` and theorem `erdos_595`, pasted verbatim into our bridge files).
erdosproblems.com was not read (its robots.txt excludes AI agents).

## 1. toktatop, github.com/Toktatop/erdos-595 @ 7739bad1fc82188ebca0c9b35466616f830604aa (submission 2y42b7)

Core-library file `Standalone/Erdos595.lean` (sha256 in SOURCE_SHA256.txt; it matches the submitter's hash).

| Check | Result | Log |
|---|---|---|
| Lean 4.36.0, `-DwarningAsError=true`, Init only | rc 0; `erdos_595`, `erdos595_theorem_one`, `erdos595_arrow` use only propext, Classical.choice, Quot.sound | logs/seatA_standalone436.log, logs/seatA2_compile.log |
| `_root_`-qualified restatement of the final statement | accepted | lean/SeatA_Audit_root.lean, logs/seatA_audit_standalone.log |
| nanoda 0.4.17 on an independent export | 1,985 declarations, no errors; rejected without Quot.sound; tampered export panics | logs/nanoda_rerun.log, controls/cfg*.json, controls/tamper.py |
| leanchecker --fresh | rc 0 in both seats | logs/seatA_leanchecker_fresh.log, logs/seatA2_leanchecker.log |
| Bridge A: FC verbatim, proved by the submitter's Mathlib theorem (+ a second route from the Init theorem) | std axioms (Lean 4.34.1, Mathlib d13f23b) | lean/SeatA_Bridge_FC.lean, logs/seatA_ws_build.log, logs/seatA_bridge2.log |
| Bridge A2: FC verbatim, from the Init theorem via ULift | std axioms | lean/SeatA2_Bridge_FC_ulift.lean, logs/seatA2_bridge.log |
| Control: star leaves triangle-free -> K4-free | FAILS at `noFour` | controls/SeatA_Neg_deep.lean, logs/seatA_Neg_deep.log |
| Control: Fin 4 -> Fin 3 in the final statement | FAILS | controls/SeatA_Neg_stmt.lean, controls/SeatA2_fin3.lean, logs/seatA_Neg_stmt.log, logs/seatA2_fin3.log |
| Control: CliqueFree 3 against FC's definition | FAILS (type mismatch) | controls/SeatA_NegControl_Mathlib.lean, logs/seatA_negcontrol_mathlib.log |

## 2. GPT-6.2 Astra, Epoch AI FrontierMath Erdős runs

Source: github.com/epoch-research/LeanOpenProblems-results @ bc034f995df7176a1a44199f665f936b18ea0d17 (committed 2026-12-10T17:35:00Z),
`runs/bloom68-gpt62astra-attempts/b68p-ep-01-hownocyynwpj07cl/Erdos595.erdos_595/Submission/` -> epoch-submission/ (hashes in SOURCE_SHA256.txt).
The challenge file is `apn/data/erdos/Isolated/Erdos595.erdos_595.lean` from epoch-research/LeanOpenProblems.
The submission's only `sorry` is the harness's `Erdos595.erdos_595.disproof` stub, which nothing uses.

| Check | Result | Log |
|---|---|---|
| Build inside Formal Conjectures 91804c0 (Lean 4.34.1, Mathlib d13f23b) with a `Submission` lean_lib | 9,217 jobs, rc 0 | logs/epoch_build.log |
| `#print axioms Erdos595.erdos_595` and our verbatim FC restatement `SeatEP.erdos_595` | propext, Classical.choice, Quot.sound | lean/SeatEP_Bridge_FC.lean, logs/epoch_bridge.log |
| Control: CliqueFree 3 | FAILS (type mismatch) | controls/SeatEP_Neg.lean, logs/epoch_neg.log |

Not done: no hand reading of Astra's Lean beyond the statement; no human referee for either proof; toktatop's paper §§3–5 not reconstructed by hand.
