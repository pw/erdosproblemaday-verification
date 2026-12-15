import Submission.Spec

open SimpleGraph

namespace SeatEP

-- Formal Conjectures 91804c0, ErdosProblems/595.lean, definition and statement pasted verbatim
def IsCountableUnionOfTriangleFree {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ H : ℕ → SimpleGraph V, (∀ i, (H i).CliqueFree 3) ∧ G = ⨆ i, H i

theorem erdos_595 :
    ∃ (V : Type*) (_ : Infinite V) (G : SimpleGraph V),
      G.CliqueFree 4 ∧ ¬IsCountableUnionOfTriangleFree G := by
  exact Erdos595.erdos_595

end SeatEP

#print axioms Erdos595.erdos_595
#print axioms SeatEP.erdos_595
