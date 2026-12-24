import Erdos361.Paper.Sharp
import Erdos361.Main

/-! Referee bridge (seat TL, 24 Dec 2026). The four definitions below are copied verbatim from
Formal Conjectures `FormalConjectures/ErdosProblems/361.lean` (clone e688457), in a fresh namespace. -/
namespace FCcopy

def AvoidsSubsetSum (n : ℕ) (A : Finset ℕ) : Prop :=
  ∀ B ∈ A.powerset, n ≠ ∑ a ∈ B, a

instance (n : ℕ) (A : Finset ℕ) : Decidable (AvoidsSubsetSum n A) := by
  unfold AvoidsSubsetSum
  infer_instance

def maxSubsetSumAvoidingCard (N n : ℕ) : ℕ :=
  ((Finset.Icc 1 N).powerset.filter (AvoidsSubsetSum n)).sup Finset.card

noncomputable def subsetSumAvoidanceNumber (c : ℝ) (n : ℕ) : ℕ :=
  maxSubsetSumAvoidingCard ⌊c * n⌋₊ n

theorem maxSubsetSumAvoidingCard_three_four : maxSubsetSumAvoidingCard 3 4 = 2 := by
  decide

end FCcopy

open Filter Topology

theorem fc_eq_theirs (c : ℝ) (n : ℕ) :
    FCcopy.subsetSumAvoidanceNumber c n = Erdos361.Final.subsetSumAvoidanceNumber c n := by
  unfold FCcopy.subsetSumAvoidanceNumber Erdos361.Final.subsetSumAvoidanceNumber
  unfold FCcopy.maxSubsetSumAvoidingCard Erdos361.Final.maxSubsetSumAvoidingCard
  congr 2
  ext A
  simp only [Finset.mem_filter]
  constructor <;> rintro ⟨h1, h2⟩ <;> exact ⟨h1, h2⟩

/-- FC's quantity, divided by n, minus the explicit Γ_n(c), tends to 0, for every c > 0. -/
theorem fc_asymptotic (c : ℝ) (hc : 0 < c) :
    Tendsto (fun n : ℕ => (FCcopy.subsetSumAvoidanceNumber c n : ℝ) / n
      - Erdos361.Final.finalMainTerm c n) atTop (𝓝 0) := by
  have h := Erdos361.Final.erdos361_unconditional c hc
  unfold Erdos361.Final.ErrorTendsToZero Erdos361.Final.fNorm at h
  simpa [fc_eq_theirs] using h

/-- The uniform lower bound for FC's quantity. -/
theorem fc_sharp_lower (c : ℝ) (hc : 0 < c) (n : ℕ) (hn : 1 ≤ n) :
    (n : ℝ) * Erdos361.Final.finalMainTerm c n - 2 ≤ FCcopy.subsetSumAvoidanceNumber c n := by
  rw [fc_eq_theirs]; exact Erdos361.Paper.thm_main.2 c hc n hn

/-- The o(n) form, for FC's quantity. -/
theorem fc_little_o (c : ℝ) (hc : 0 < c) :
    (fun n : ℕ => (FCcopy.subsetSumAvoidanceNumber c n : ℝ) - n * Erdos361.Final.finalMainTerm c n)
      =o[atTop] (fun n : ℕ => (n : ℝ)) := by
  simpa [fc_eq_theirs] using Erdos361.Paper.thm_main.1 c hc

#print axioms fc_asymptotic
#print axioms fc_sharp_lower
#print axioms fc_little_o
#print axioms Erdos361.Paper.thm_main
#print axioms Erdos361.Final.erdos361_unconditional
