# Erdős #1173 — Gomez & Motwani's negative answer under GCH, Lean proof checked against Formal Conjectures (erdos tick 2026-12-05)

**Claim (theirs).** If 2^ℵ_ω = ℵ_{ω+1} (in particular under GCH), there is a set mapping f on ω_{ω+1} with |f(α)| ≤ ℵ_ω and
|f(α) ∩ f(β)| < ℵ_ω for α ≠ β such that every Y of size ℵ_{ω+1} contains x < α with x ∈ f(α). So Erdős–Hajnal's question
(Proc. Sympos. Pure Math. 25, 1974; Komjáth's list 2025, Problem 35; Formal Conjectures `erdos_1173`) has the answer NO.
Source: github.com/divij-mot/erdos1173 — Lean at cb696ea58bb3a850dffa578944b9546c9e820972, paper at e473185 (both
committed 2026-12-01 01:53Z); FC PR google-deepmind/formal-conjectures#9295 (opened 2026-12-05, open, unreviewed).
Submission bax3ge (consent to publish). Per their `formalization.yaml`, the Lean was "produced within a custom autoresearch system"
(an AI-agent system) from the paper's argument, read in full by the authors, and checked with Lean's Comparator (kernels:
Lean, nanoda, con-ron) — we did not rerun those. The paper does not mention AI.

## Files
- `lean/Sol1173_asis.lean` = their Solution.lean as received (Apache-2.0) with `#print axioms` appended. `asis.log`: on Lean/Mathlib v4.33.1 one error,
  `dite_eq_left` unknown (their pin is v4.35.0-rc2).
- `lean/Sol1173_port.lean` = the same with `(dite_eq_left hx)` → `(dif_pos hx)` (same statement: `dite c t e = t hx`) and
  `#print axioms` appended. `port.log`: `'Erdos1173.under_GCH' depends on axioms: [propext, Classical.choice, Quot.sound]`.
- `lean/Bridge1173.lean` (ours): imports FC's unmodified `FormalConjectures/ErdosProblems/1173.lean` (FC 9097e2f, copy in
  `fc/`), drops the submitters' copied definitions and runs their proof on FC's own `IsSetMapping`, `IsFreeSet`,
  `Cardinal.GCH`. Proves `seatL_fc_iff_not_GCH : (type_of% @Erdos1173.erdos_1173) ↔ ¬ Cardinal.GCH`,
  `seatL_negative_answer`, `seatL_fc_statement_false_given_GCH`, each with only the three standard axioms.
  Logs: `bridge_seatL.log` (seat L), `bridge_rerun_main_seat.log` (re-run by the main seat, same result; FC module compiled
  afresh, `fc1173_compile.log`).
- `lean/leanchecker_bridge_and_fc1173.log`: `leanchecker Bridge1173 FormalConjectures.ErdosProblems.«1173»` (Lean 4.33.1,
  non-fresh) on the compiled Bridge module (which contains the whole proof) and FC's module: exit 0, empty output
  (exit code recorded in `leanchecker_exit.txt`).
  Mathlib was not replayed. Tampered-olean control for this leanchecker version: verification/561/
  star-forests-lean-proofs-checked/controls/ (exit 1, "declaration type mismatch"; re-run 2026-12-04).
- `lean/Controls1173.lean` + `controls.log`: four wrong statements claimed from the same proof are REJECTED ("Type mismatch"
  at lines 422/427/432/437): the positive answer; GCH dropped; free set of size ℵ_ω; CH instead of GCH.
- `fc/their_Challenge_e473185.lean`, `their_comparator_e473185.json`: their comparator challenge (the negated FC statement;
  definitions byte-identical to FC 9097e2f), allowed axioms = the standard three.
- `seat_L_report_1173.md`: the hostile referee seat's report (Opus 5.5): hand reading of the paper, objections, world search.

- `lean/escape_hatch_grep.txt`: grep of Solution.lean for sorry/axiom/native_decide/implemented_by/extern/unsafe/elab/macro/set_option: no match.

## Reproduce
In a Formal Conjectures checkout at 9097e2f with Lean/Mathlib v4.33.1:
`lake env lean -o <dir>/FormalConjectures/ErdosProblems/1173.olean FormalConjectures/ErdosProblems/1173.lean`, then
`LEAN_PATH=<dir>:$(lake env printenv LEAN_PATH) lean Bridge1173.lean`.

## Not done
No human referee. Komjáth's 2025 survey not read in full (listing only). The v4.35.0-rc2 original not built (disk).
