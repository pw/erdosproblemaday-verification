import JSP324.Direct.Span

/-! Main seat check: Peilin Liu's span results (jsp-000324-lean 9f0d9b6) restated over a verbatim
copy of formal-conjectures' `Erdos393.f` (origin/main 8d74a57). -/

open Filter
open scoped Nat

namespace FC393L

noncomputable def f (n : ℕ) : ℕ :=
  sInf {m : ℕ | 1 ≤ m ∧ ∃ a : ℕ, ∃ s ⊆ Finset.Icc a (a + m), a ∈ s ∧ a + m ∈ s ∧
    ∏ i ∈ s, i = n !}

theorem span_asymptotic : Tendsto (fun n : ℕ => (f n : ℝ) / (n : ℝ)) atTop (nhds 1) :=
  Erdos393.span_asymptotic

theorem logarithmic_deficit : ∀ᶠ n : ℕ in atTop, n - f n ≤ 8 * Nat.log 2 n + 8 :=
  Erdos393.logarithmic_deficit

theorem erdos_393 : Tendsto f atTop atTop := Erdos393.erdos_393

theorem unbounded_deficit : ∀ m : ℕ, ∃ n, m < n - f n := Erdos393.unbounded_deficit

-- FC's erdos_393.variants.infinitely_often_one asks {n | f n = 1}.Infinite; this is its negation
theorem not_infinitely_often_one : ¬ {n : ℕ | f n = 1}.Infinite :=
  Set.not_infinite.mpr Erdos393.finite_one

end FC393L

#print axioms FC393L.span_asymptotic
#print axioms FC393L.logarithmic_deficit
#print axioms FC393L.erdos_393
#print axioms FC393L.unbounded_deficit
#print axioms FC393L.not_infinitely_often_one
