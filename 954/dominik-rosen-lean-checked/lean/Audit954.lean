import Rosen954.Check
import Rosen954.Check2
import Rosen954.Gaps
import Rosen954.SumFree
import FormalConjectures.ErdosProblems.«954»

open Erdos954

-- (1) The conclusions of both criteria are exactly the negation of FC's `erdos_954` statement (checked by the kernel).
example (δ : ℝ) (hδ : 0 < δ)
    (h : ∃ᶠ k : ℕ in Filter.atTop, ((rosen k : ℝ)) ^ (5/8 + δ) ≤ (rosen (k+1) : ℝ) - rosen k) :
    ¬ (type_of% @Erdos954.erdos_954) := gap_criterion δ hδ h

open scoped Classical in
example (δ : ℝ) (hδ : 0 < δ)
    (h : ∃ᶠ X : ℕ in Filter.atTop, (X : ℝ) ^ (1 / 2 + δ) ≤
      (((Finset.range (X + 1) ×ˢ Finset.range (X + 1)).filter fun p : ℕ × ℕ =>
        p.1 ∈ Set.range rosen ∧ p.2 ∈ Set.range rosen ∧ p.1 < p.2 ∧
          ((p.2 - p.1 : ℕ) : ℝ) ≤ Real.sqrt X).card : ℝ)) :
    ¬ (type_of% @Erdos954.erdos_954) := by
  exact criterion δ hδ h

-- (2) The upper bound uses FC's own solutionCount.
example : ∀ᶠ x : ℕ in Filter.atTop, (solutionCount x : ℝ) ≤ 1.95 * x := limsup_bound

-- (3) The weak-form equivalence is about FC's own variant statement.
example : ¬ (type_of% @Erdos954.erdos_954.variants.upper) ↔
    ∃ δ : ℝ, 0 < δ ∧ ∃ᶠ k : ℕ in Filter.atTop, (1 + δ) * (rosen k : ℝ) ≤ rosen (k + 1) :=
  Rosen954.not_upper_iff

#check @Rosen954.SumFree.main
#print axioms limsup_bound
#print axioms criterion
#print axioms gap_criterion
#print axioms Rosen954.not_upper_iff
#print axioms Rosen954.SumFree.main
#print axioms Rosen954.upper
