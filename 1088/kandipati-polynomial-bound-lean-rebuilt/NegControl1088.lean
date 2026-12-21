import Erdos1088
import Mathlib.Analysis.InnerProductSpace.PiL2
/-! NEGATIVE CONTROL (must FAIL): the same transport, but the threshold made one smaller
(2 + ... < |X| instead of 3 + ... < |X|) — the hypothesis of `erdos1088_polynomial` is not met. -/
theorem bad (d n : ℕ) (hn : 3 ≤ n) (X : Finset (Fin d → ℝ))
    (hX : 2 + (n.choose 2).choose 2 *
      (d + (n*((n-1).choose 2)-1)).choose (n*((n-1).choose 2)-1) < X.card) :
    ∃ Y ⊆ X, Y.card = n ∧
      ∀ a ∈ Y, ∀ b ∈ Y, a ≠ b → ∀ c ∈ Y, ∀ e ∈ Y, c ≠ e →
        (∑ i, (a i - b i)^2) = (∑ i, (c i - e i)^2) →
        (a = c ∧ b = e) ∨ (a = e ∧ b = c) :=
  erdos1088_polynomial hn X hX
