import Submission.Spec

open Filter AdditiveCombinatorics
open scoped Topology

namespace SeatEP66

-- Formal Conjectures 91804c0, ErdosProblems/66.lean, statement of erdos_66 pasted verbatim
theorem erdos_66 : ∃ (A : Set ℕ) (c : ℝ), c ≠ 0 ∧
    Tendsto (fun n ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 c) := by
  exact Erdos66.erdos_66

-- the submission's own witness: limit exactly 1/4
theorem quarter : ∃ A : Set ℕ, Tendsto (fun n : ℕ ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 (1/4 : ℝ)) :=
  Erdos66.Endgame.exists_limit

end SeatEP66

#print axioms Erdos66.erdos_66
#print axioms SeatEP66.erdos_66
#print axioms SeatEP66.quarter
