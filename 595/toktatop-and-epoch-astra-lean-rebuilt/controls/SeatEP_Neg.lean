import Submission.Spec
open SimpleGraph
-- negative control: CliqueFree 3 in place of CliqueFree 4 must be rejected
theorem SeatEPNeg.bad :
    ∃ (V : Type*) (_ : Infinite V) (G : SimpleGraph V),
      G.CliqueFree 3 ∧ ¬Erdos595.IsCountableUnionOfTriangleFree G := by
  exact Erdos595.erdos_595
