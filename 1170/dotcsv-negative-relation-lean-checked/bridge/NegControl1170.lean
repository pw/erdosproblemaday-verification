import Graph1170
/-! NEGATIVE CONTROL (must FAIL): off-diagonal with blue target 0 is TRUE (the empty set is a blue clique of
type 0), so its negation cannot be obtained from DotCSV's theorem. -/
open Cardinal Ordinal
def OrdinalRamsey (α β γ : Ordinal.{0}) : Prop :=
  ∀ red blue : SimpleGraph α.ToType, IsCompl red blue →
    (∃ s, red.IsClique s ∧ typeLT s = β) ∨
    (∃ s, blue.IsClique s ∧ typeLT s = γ)
theorem bad : ¬ ∀ α : Ordinal.{0}, α < ω_ 2 → OrdinalRamsey (ω_ 2) α 0 :=
  Erdos1170.graph_negative_expanded1170
