import R5PublicStatement
open Filter
-- NEGATIVE CONTROL: claim diameter ≤ 0.5 n² from the same proof term; must FAIL
theorem negctl :
    ∀ᶠ n : ℕ in atTop,
      ∃ A : Finset (EuclideanSpace ℝ (Fin 5)),
        A.card = n ∧
        Metric.diam (A : Set (EuclideanSpace ℝ (Fin 5))) ≤ (1 / 2 : ℝ) * (n : ℝ)^2 ∧
        (∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, ∀ e ∈ A,
          a ≠ b → c ≠ e → s(a,b) ≠ s(c,e) → 1 < |dist a b - dist c e|) := by
  filter_upwards [Erdos670.R5Clipped.r5_public_grid_27] with n hn
  obtain ⟨A, h1, h2, -, -, h5⟩ := hn
  exact ⟨A, h1, h2, h5⟩
