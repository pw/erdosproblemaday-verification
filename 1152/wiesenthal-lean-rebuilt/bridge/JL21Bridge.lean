/- JL21 bridge: Formal Conjectures statement of Erdős #1152 (FC commit cb7ce829 = e688457 = HEAD,
   text copied verbatim from FormalConjectures/ErdosProblems/1152.lean), proved from Solution. -/
import Solution
open Filter MeasureTheory
open scoped Topology Polynomial

theorem JL21.fc_erdos_1152 :
    ∀ nodes : ℕ → Finset ℝ, (∀ n, (nodes n).card = n) →
      (∀ n, ∀ x ∈ nodes n, x ∈ Set.Icc (-1 : ℝ) 1) →
      ∀ ε : ℕ → ℝ, (∀ n, 0 < ε n) → Tendsto ε atTop (𝓝 0) →
        ∃ f : ℝ → ℝ, ContinuousOn f (Set.Icc (-1 : ℝ) 1) ∧
          ∀ p : ℕ → ℝ[X],
            (∀ n : ℕ, 1 ≤ n → ((p n).natDegree : ℝ) < (1 + ε n) * n) →
            (∀ n, ∀ x ∈ nodes n, (p n).eval x = f x) →
              ∀ᵐ t ∂(volume.restrict (Set.Icc (-1 : ℝ) 1)),
                ¬ Tendsto (fun n => (p n).eval t) atTop (𝓝 (f t)) := by
  intro nodes hcard hloc ε hpos hlim
  exact Erdos1152.erdos_1152 nodes hcard hloc ε hpos hlim

#print axioms JL21.fc_erdos_1152
