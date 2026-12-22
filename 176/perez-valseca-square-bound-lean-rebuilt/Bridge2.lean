import Erdos176.Goss.Universal
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Lean.Util.CollectAxioms

namespace FCBridge2
/-- FC's `ForcesDiscrepancy`, verbatim (Formal Conjectures `ErdosProblems/176.lean`). -/
def ForcesDiscrepancy (k : ℕ) (ℓ : ℝ) (N : ℕ) : Prop :=
  ∀ f : ℕ → ℤ, (∀ n, 1 ≤ n → n ≤ N → f n = 1 ∨ f n = -1) →
    ∃ a d : ℕ, 0 < d ∧ 1 ≤ a ∧ a + (k - 1) * d ≤ N ∧
      ℓ ≤ |((∑ i ∈ Finset.range k, f (a + i * d) : ℤ) : ℝ)|

/-- The row's headline: N(k,2) ≤ k^2, in FC's own vocabulary. -/
theorem square_bound (k : ℕ) (hk : 2 ≤ k) : ForcesDiscrepancy k 2 (k ^ 2) := by
  intro f hf
  obtain ⟨a, d, ha, hd, he, hv⟩ := Erdos176.threshold_two_square k hk f (by
    intro i hi hu
    rcases hf i hi hu with e | e <;> rw [e] <;> decide)
  refine ⟨a, d, hd, ha, he, ?_⟩
  exact_mod_cast hv

/-- monotonicity so that the statement is "at every N ≥ k^2" -/
theorem square_bound_ge (k : ℕ) (hk : 2 ≤ k) (N : ℕ) (hN : k ^ 2 ≤ N) : ForcesDiscrepancy k 2 N := by
  intro f hf
  obtain ⟨a, d, hd, ha, he, hv⟩ := square_bound k hk f (fun n h1 h2 => hf n h1 (h2.trans hN))
  exact ⟨a, d, hd, ha, he.trans hN, hv⟩

-- control: one site fewer fails at k = 3 (word ++--++--)
theorem tampered : ¬ ForcesDiscrepancy 3 2 (3 ^ 2 - 1) := by
  intro h
  obtain ⟨a, d, hd, ha, he, hv⟩ := h (fun n => if (n - 1) / 2 % 2 = 0 then 1 else -1)
    (by intro n _ _; by_cases h : (n - 1) / 2 % 2 = 0 <;> simp [h])
  have hd' : d ≤ 4 := by omega
  have ha' : a ≤ 8 := by omega
  interval_cases d <;> interval_cases a <;>
    first
    | omega
    | (simp [Finset.sum_range_succ] at hv <;> try norm_num at hv)

open Lean in
run_cmd do
  for name in [``square_bound, ``square_bound_ge, ``tampered] do
    let axs ← collectAxioms name
    logInfo m!"{name} uses {axs}"
end FCBridge2
