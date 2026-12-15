import Submission.Spec

open Filter AdditiveCombinatorics
open scoped Topology

-- NEGATIVE CONTROL: must FAIL (the witness has limit 1/4, not 1/2)
theorem neg_half : ∃ A : Set ℕ, Tendsto (fun n : ℕ ↦ (sumRep A n : ℝ) / Real.log n) atTop (𝓝 (1/2 : ℝ)) :=
  Erdos66.Endgame.exists_limit
