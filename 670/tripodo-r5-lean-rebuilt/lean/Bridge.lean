import R5PublicStatement
open Filter
namespace SeatT
def HasSeparatedDistances {X : Type*} [MetricSpace X] (A : Finset X) : Prop :=
  ∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, ∀ e ∈ A, a ≠ b → c ≠ e → s(a, b) ≠ s(c, e) →
    1 ≤ |dist a b - dist c e|
-- FC erdos_670 statement verbatim (FC 9ffa7bd), proved from the d = 5 grid theorem
theorem fc_erdos_670 :
    ¬ ∀ d : ℕ, 1 ≤ d → ∀ ε > (0 : ℝ), ∀ᶠ n : ℕ in atTop,
      ∀ A : Finset (EuclideanSpace ℝ (Fin d)), A.card = n → HasSeparatedDistances A →
        (1 - ε) * (n : ℝ) ^ 2 ≤ Metric.diam (A : Set (EuclideanSpace ℝ (Fin d))) := by
  intro h
  have h5 := h 5 (by norm_num) (1/1000) (by norm_num)
  obtain ⟨n, ⟨hall, A, hcard, hdiam, -, -, hgap⟩, hn2⟩ :=
    ((h5.and Erdos670.R5Clipped.r5_public_grid_27).and (eventually_ge_atTop 1)).exists
  have hsep : HasSeparatedDistances A := fun a ha b hb c hc e he hab hce hne =>
    (hgap a ha b hb c hc e he hab hce hne).le
  have h1 := hall A hcard hsep
  have hn : (1:ℝ) ≤ n := by exact_mod_cast hn2
  have : (0:ℝ) < (n:ℝ)^2 := by positivity
  nlinarith
end SeatT
#print axioms SeatT.fc_erdos_670
