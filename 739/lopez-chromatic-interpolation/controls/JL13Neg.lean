import Bridge
open Cardinal SimpleGraph Galvin
-- control 1: wrong universe, must fail
theorem neg1 (h : GlobalFinalModel.{0}) : FCErdos739.{1} := fc_of_globalFinalModel h
-- control 2: n ≤ χ instead of n < χ, must fail
theorem neg2 (h : GlobalFinalModel.{0}) :
    ∀ (V : Type) (G : SimpleGraph V) (n : Cardinal.{0}),
      ℵ₀ ≤ n → n ≤ fcChromaticCardinal G →
        ∃ H : G.Subgraph, fcChromaticCardinal H.coe = n := by
  intro V G n hn hlt
  exact fc_of_globalFinalModel h V G n hn hlt
