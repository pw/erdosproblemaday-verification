import Erdos573

/-!
# R573 bridge: Formal Conjectures `erdos_573` (verbatim copy) is refuted by `Erdos573.erdos_573_disproved`

Source of the copied text: google-deepmind/formal-conjectures, `FormalConjectures/ErdosProblems/573.lean`
at origin/main 201c9bd9bc22d19467c3c8c980ab5b27c527f964 (2026-12-09). Copied verbatim except:
`module` / `public import` / `@[expose] public section` / `@[category ...]` attributes / doc-strings
dropped (they need the FC build system and carry no mathematical content), the namespace renamed to
`FCcopy573`, and the theorem `erdos_573 : ... := by sorry` turned into a `def statement : Prop := ...`
with the identical right-hand side.

NOTE: FC main pins Mathlib v4.33.1 (0df444a); this file elaborates the copied text against the
submission's Mathlib v4.34.0 (5ed2965). R573 diffed the definitions the statement uses
(`SimpleGraph.Copy`, `IsContained`, `Free`, `cycleGraph`, `edgeFinset`, the `Fintype (SimpleGraph V)`
instance, `Asymptotics.IsEquivalent` and its `~[l]` notation) between the two versions: identical
bodies up to bound-variable names; `IsEquivalent` moved from `Asymptotics/Defs.lean` to
`AsymptoticEquivalent.lean` with the same body `(u - v) =o[l] v`.

Not compiled by R573 (brief: text only). The main seat compiles it with
`lake env lean <path>/Bridge.lean` inside the built repo.
-/

open Filter Asymptotics SimpleGraph

namespace FCcopy573

-- ===== verbatim from FC (body unchanged) =====
open scoped Classical in
noncomputable def cycleExtremalNumber (L : Set ℕ) (n : ℕ) : ℕ :=
  (Finset.univ.filter fun G : SimpleGraph (Fin n) => ∀ k ∈ L, (cycleGraph k).Free G).sup
    fun G => G.edgeFinset.card

/-- The FC `erdos_573` statement, right-hand side verbatim. -/
def statement : Prop :=
    (fun n : ℕ ↦ (cycleExtremalNumber {3, 4} n : ℝ)) ~[atTop]
      fun n : ℕ ↦ ((n : ℝ) / 2) ^ (3 / 2 : ℝ)
-- ===== end verbatim =====

/-- The FC extremal number and the submission's are the same function. -/
theorem cycleExtremalNumber_eq (L : Set ℕ) (n : ℕ) :
    cycleExtremalNumber L n = Erdos573.cycleExtremalNumber L n := by
  -- Expected to close by `rfl` (same text, same `Classical` instances).
  -- Fallback if instance paths differ:
  --   classical
  --   unfold cycleExtremalNumber Erdos573.cycleExtremalNumber
  --   congr 1 <;> (try ext G) <;> (try simp only [Finset.mem_filter]) <;> (try congr) <;>
  --     exact Subsingleton.elim _ _
  rfl

theorem not_statement : ¬ statement := by
  unfold statement
  have h : (fun n : ℕ ↦ (cycleExtremalNumber {3, 4} n : ℝ)) =
      fun n : ℕ ↦ (Erdos573.cycleExtremalNumber {3, 4} n : ℝ) := by
    funext n
    rw [cycleExtremalNumber_eq]
  rw [h]
  exact Erdos573.erdos_573_disproved

/-- Sanity: the copied `{3, 4}` really is the set `{3, 4} : Set ℕ` (membership is exactly 3 or 4). -/
example (k : ℕ) : k ∈ ({3, 4} : Set ℕ) ↔ k = 3 ∨ k = 4 := by simp

/-- Sanity: `cycleGraph 3` is the triangle and `cycleGraph 4` has 4 edges (not degenerate). -/
example : (cycleGraph 3).Adj 0 1 ∧ (cycleGraph 3).Adj 1 2 ∧ (cycleGraph 3).Adj 2 0 := by decide
example : (cycleGraph 4).Adj 0 1 ∧ (cycleGraph 4).Adj 1 2 ∧ (cycleGraph 4).Adj 2 3 ∧
    (cycleGraph 4).Adj 3 0 ∧ ¬ (cycleGraph 4).Adj 0 2 := by decide

end FCcopy573

#print axioms FCcopy573.not_statement
