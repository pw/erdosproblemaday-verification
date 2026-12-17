import Counting
open Erdos406.Counting

/-! Seat C bridge: the submitter's digit predicate vs the Formal Conjectures predicate
`Nat.digits 3 n ⊆ [0, 1]` (FormalConjectures/ErdosProblems/406.lean). -/

theorem seatC_natClean_iff_digits (m : ℕ) : NatClean m ↔ Nat.digits 3 m ⊆ [0, 1] := by
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    rcases Nat.eq_zero_or_pos m with rfl | hm
    · simp [NatClean]
    · rw [Nat.digits_def' (by norm_num : 1 < 3) hm, List.cons_subset,
        ← ih (m / 3) (Nat.div_lt_self hm (by norm_num))]
      have hmem : m % 3 ∈ [0, 1] ↔ m % 3 ≤ 1 := by
        simp only [List.mem_cons, List.mem_singleton, List.not_mem_nil, or_false]; omega
      rw [hmem]
      constructor
      · intro h
        refine ⟨by simpa using h 0, fun i => ?_⟩
        have := h (i + 1)
        rwa [pow_succ', ← Nat.div_div_eq_div_mul] at this
      · rintro ⟨h0, h1⟩ i
        cases i with
        | zero => simpa using h0
        | succ i =>
          have := h1 i
          rwa [pow_succ', ← Nat.div_div_eq_div_mul]

/-- The submitter's count is literally the FC-predicate count over exponents. -/
theorem seatC_ordinaryCount_eq_fc (X : ℕ) :
    ordinaryCount X = ((Finset.range X).filter (fun n => Nat.digits 3 (2 ^ n) ⊆ [0, 1])).card := by
  classical
  unfold ordinaryCount
  congr 1
  apply Finset.filter_congr
  intro n _
  exact seatC_natClean_iff_digits _

/-- FC-shaped headline: number of exponents n < X with digits of 2^n in {0,1}. -/
theorem seatC_fc_count_bound (X : ℕ) (hX : 2 ≤ X) :
    (((Finset.range X).filter (fun n => Nat.digits 3 (2 ^ n) ⊆ [0, 1])).card : ℝ) ≤
      200 * (X : ℝ) ^ (577165 / 1000000 : ℝ) := by
  rw [← seatC_ordinaryCount_eq_fc]
  exact ordinaryCount_le_rounded X hX

open Classical in
/-- Same count, phrased over the FC set itself (values m = 2^n below 2^X). -/
theorem seatC_fc_set_count (X : ℕ) :
    ((Finset.range (2 ^ X)).filter (fun m => m.isPowerOfTwo ∧ Nat.digits 3 m ⊆ [0, 1])).card =
      ordinaryCount X := by
  classical
  rw [seatC_ordinaryCount_eq_fc]
  have himg : (Finset.range (2 ^ X)).filter (fun m => m.isPowerOfTwo ∧ Nat.digits 3 m ⊆ [0, 1]) =
      ((Finset.range X).filter (fun n => Nat.digits 3 (2 ^ n) ⊆ [0, 1])).image (fun n => 2 ^ n) := by
    ext m
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image, Nat.isPowerOfTwo]
    constructor
    · rintro ⟨hm, ⟨k, rfl⟩, hd⟩
      exact ⟨k, ⟨(Nat.pow_lt_pow_iff_right (by norm_num)).1 hm, hd⟩, rfl⟩
    · rintro ⟨k, ⟨hk, hd⟩, rfl⟩
      exact ⟨Nat.pow_lt_pow_right (by norm_num) hk, ⟨k, rfl⟩, hd⟩
  rw [himg, Finset.card_image_of_injective _ (Nat.pow_right_injective (le_refl 2))]

#print axioms seatC_natClean_iff_digits
#print axioms seatC_fc_count_bound
#print axioms seatC_fc_set_count
#print axioms cleanCount_le_exact
#print axioms beta_bounds
#print axioms cleanCount_le_rounded
#print axioms ordinaryCount_le_rounded
