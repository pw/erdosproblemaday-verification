import Official595
open SimpleGraph
-- NEGATIVE CONTROL 1: K4-free strengthened to triangle-free (false: triangle-free graphs are trivial unions). Must FAIL.
theorem neg1 : ∃ (V : Type) (_ : Infinite V) (G : SimpleGraph V),
      G.CliqueFree 3 ∧ ¬Erdos595.IsCountableUnionOfTriangleFree G := by
  exact Erdos595.erdos_595
