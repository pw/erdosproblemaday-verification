import Erdos1011R4
-- Negative control: a wrong value must NOT be provable from the same lemma.
namespace FCBridgeNeg
def thresholds (r n : ℕ) : Set ℕ :=
  {m | ∀ G : SimpleGraph (Fin n),
    m ≤ G.edgeSet.ncard → r ≤ G.chromaticNumber → ¬ G.CliqueFree 3}
example : IsLeast (thresholds 4 15) 43 := by
  obtain ⟨h1, h2⟩ :=
    Erdos1011.isExactThresholdValue_of_f_eq (Erdos1011.verified_fixed_four_all_n 15).2
  simpa using h1
end FCBridgeNeg
