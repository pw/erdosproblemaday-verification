import FormalConjectures.ErdosProblems.«813»
import Lean813
open Filter Asymptotics
/-- FC's `Erdos813.erdos_813.variants.upper`, statement retyped from FC 394fe62 (= main, 18 Dec 2026). -/
theorem bridge_813_upper : ∃ c₂ > (0 : ℝ),
    (fun n : ℕ ↦ (Erdos813.h n : ℝ)) =O[atTop] (fun n : ℕ ↦ (n : ℝ) ^ (1 / 2 - c₂ : ℝ)) :=
  Lean813.Budget.complete_upper
/-- Same, via `type_of%` on the upstream declaration itself. -/
theorem bridge_813_upper' : type_of% @Erdos813.erdos_813.variants.upper :=
  Lean813.Budget.complete_upper
theorem bridge_813_explicit :
    ∀ᶠ n : ℕ in atTop, (Erdos813.h n : ℝ) ≤ (n : ℝ) ^ (1 / 2 - 1 / 10 ^ 14 : ℝ) :=
  Lean813.Budget.complete_eventual_explicit
#print axioms bridge_813_upper
#print axioms bridge_813_upper'
#print axioms bridge_813_explicit
