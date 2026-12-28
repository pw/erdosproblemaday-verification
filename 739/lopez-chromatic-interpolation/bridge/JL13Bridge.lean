import Bridge
open Cardinal SimpleGraph Galvin

/-- FC's erdos_739 in universe 0, with FC's definition of the chromatic cardinal
(copied verbatim as `fcChromaticCardinal`), from the named model hypothesis. -/
theorem jl13_bridge (h : GlobalFinalModel.{0}) :
    ∀ (V : Type) (G : SimpleGraph V) (n : Cardinal.{0}),
      ℵ₀ ≤ n → n < fcChromaticCardinal G →
        ∃ H : G.Subgraph, fcChromaticCardinal H.coe = n := by
  intro V G n hn hlt
  exact fc_of_globalFinalModel h V G n hn hlt

#print axioms jl13_bridge
#print axioms Galvin.of_ideals
#print axioms Galvin.bridge
#print axioms Galvin.gi_of_globalFinalModel
#print axioms Galvin.fc_of_globalFinalModel
#print axioms Galvin.not_globalFinalModel_succ
#print axioms Galvin.copy_is_fc
