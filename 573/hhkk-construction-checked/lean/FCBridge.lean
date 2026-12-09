import Erdos573
/-! erdos seat 2026-12-09: the Formal Conjectures statement of erdos_573 (google-deepmind/formal-conjectures @ 201c9bd9,
FormalConjectures/ErdosProblems/573.lean), copied VERBATIM (definition + statement) into a fresh namespace, and its negation derived
from the authors' theorem. -/
open Filter Asymptotics SimpleGraph
namespace FCCopy
open scoped Classical in
noncomputable def cycleExtremalNumber (L : Set ℕ) (n : ℕ) : ℕ :=
  (Finset.univ.filter fun G : SimpleGraph (Fin n) => ∀ k ∈ L, (cycleGraph k).Free G).sup
    fun G => G.edgeFinset.card

/-- the FC statement, word for word, as a Prop -/
def erdos_573_statement : Prop :=
    (fun n : ℕ ↦ (cycleExtremalNumber {3, 4} n : ℝ)) ~[atTop]
      fun n : ℕ ↦ ((n : ℝ) / 2) ^ (3 / 2 : ℝ)

theorem defs_agree : cycleExtremalNumber = Erdos573.cycleExtremalNumber := rfl

theorem not_erdos_573 : ¬ erdos_573_statement := by
  unfold erdos_573_statement
  rw [defs_agree]
  exact Erdos573.erdos_573_disproved
end FCCopy
#print axioms FCCopy.not_erdos_573
