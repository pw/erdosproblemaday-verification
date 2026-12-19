import FormalConjectures.ErdosProblems.«813»
import Lean813
open Filter Asymptotics
-- NEGATIVE CONTROL (must FAIL): a larger saving 10^-13 claimed from the 10^-14 theorem.
theorem tamper_813 :
    ∀ᶠ n : ℕ in atTop, (Erdos813.h n : ℝ) ≤ (n : ℝ) ^ (1 / 2 - 1 / 10 ^ 13 : ℝ) :=
  Lean813.Budget.complete_eventual_explicit
-- NEGATIVE CONTROL (must FAIL): exponent 1/3 from the same theorem.
theorem tamper_813b : ∃ c₂ > (0 : ℝ),
    (fun n : ℕ ↦ (Erdos813.h n : ℝ)) =O[atTop] (fun n : ℕ ↦ (n : ℝ) ^ (1 / 3 - c₂ : ℝ)) :=
  Lean813.Budget.complete_upper
