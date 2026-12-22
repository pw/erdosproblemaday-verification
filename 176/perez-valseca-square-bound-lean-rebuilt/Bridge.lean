import Erdos176.Exponential
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Lean.Util.CollectAxioms

namespace FCBridge
/-- Verbatim from Formal Conjectures `ErdosProblems/176.lean` (clone e688457). -/
def ForcesDiscrepancy (k : ℕ) (ℓ : ℝ) (N : ℕ) : Prop :=
  ∀ f : ℕ → ℤ, (∀ n, 1 ≤ n → n ≤ N → f n = 1 ∨ f n = -1) →
    ∃ a d : ℕ, 0 < d ∧ 1 ≤ a ∧ a + (k - 1) * d ≤ N ∧
      ℓ ≤ |((∑ i ∈ Finset.range k, f (a + i * d) : ℤ) : ℝ)|

theorem erdos_176_l_equals_2 :
    ∃ C : ℕ, 1 < C ∧ ∀ k : ℕ, 2 ≤ k → ForcesDiscrepancy k 2 (C ^ k) := by
  obtain ⟨C, hC, h⟩ := Erdos176.erdos_176_l_equals_2
  exact ⟨C, hC, fun k hk f hf => h k hk f hf⟩

theorem erdos_176_l_equals_sqrtk :
    ∃ C : ℕ, 1 < C ∧ ∀ k : ℕ, 1 ≤ k →
      ForcesDiscrepancy k (Real.sqrt k) (C ^ k) := by
  obtain ⟨C, hC, h⟩ := Erdos176.erdos_176_l_equals_sqrtk
  exact ⟨C, hC, fun k hk f hf => h k hk f hf⟩

-- negative control 1: base 2 does NOT work (the k = 3 word ++--++-- avoids discrepancy 2 on 8 = 2^3 sites)
theorem base_two_fails : ¬ ForcesDiscrepancy 3 2 (2 ^ 3) := by
  intro h
  obtain ⟨a, d, hd, ha, he, hv⟩ := h (fun n => if (n - 1) / 2 % 2 = 0 then 1 else -1)
    (by intro n _ _; by_cases h : (n - 1) / 2 % 2 = 0 <;> simp [h])
  have hd' : d ≤ 4 := by omega
  have ha' : a ≤ 8 := by omega
  interval_cases d <;> interval_cases a <;>
    first
    | omega
    | (simp [Finset.sum_range_succ] at hv <;> try norm_num at hv)

-- negative control 2: tampered square statement k^2 - 1 for k = 3 is false (same word, 8 sites)
theorem tampered_square_fails :
    ¬ ∀ f : ℕ → ℤ, (∀ n, 1 ≤ n → n ≤ 3 ^ 2 - 1 → f n = 1 ∨ f n = -1) →
      ∃ a d : ℕ, 0 < a ∧ 0 < d ∧ a + (3 - 1) * d ≤ 3 ^ 2 - 1 ∧
        2 ≤ |∑ i ∈ Finset.range 3, f (a + i * d)| := by
  intro h
  obtain ⟨a, d, ha, hd, he, hv⟩ := h (fun n => if (n - 1) / 2 % 2 = 0 then 1 else -1)
    (by intro n _ _; by_cases h : (n - 1) / 2 % 2 = 0 <;> simp [h])
  have hd' : d ≤ 4 := by omega
  have ha' : a ≤ 8 := by omega
  interval_cases d <;> interval_cases a <;>
    first
    | omega
    | (simp [Finset.sum_range_succ] at hv <;> try norm_num at hv)

-- the row's headline theorem restated in elementary form (FC style, no ForcesTwo wrapper)
theorem square_bound_bridge (k : ℕ) (hk : 2 ≤ k) (f : ℕ → ℤ)
    (hf : ∀ n, 1 ≤ n → n ≤ k ^ 2 → f n = 1 ∨ f n = -1) :
    ∃ a d : ℕ, 0 < d ∧ 1 ≤ a ∧ a + (k - 1) * d ≤ k ^ 2 ∧
      (2 : ℝ) ≤ |((∑ i ∈ Finset.range k, f (a + i * d) : ℤ) : ℝ)| := by
  sorry -- filled after Universal builds; see Bridge2.lean

open Lean in
run_cmd do
  for name in [``erdos_176_l_equals_2, ``erdos_176_l_equals_sqrtk, ``base_two_fails, ``tampered_square_fails] do
    let axs ← collectAxioms name
    logInfo m!"{name} uses {axs}"
end FCBridge
