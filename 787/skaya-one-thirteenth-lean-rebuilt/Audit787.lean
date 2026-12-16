import Erdos787Analytic.Sub569Step

/- Outside audit of the 1/13 estimate for Erdős 787.
   This file introduces no assumptions and deliberately concludes with
   plain finite subsets, not a reference to a project-specific extremum.
   The second characterization uses the supremum of all guaranteed sizes. -/

namespace Independent787
open Erdos787Analytic

/-- Direct host version. Neither conclusion mentions a project definition. -/
theorem every_host :
    ∃ c : ℝ, 0 < c ∧ ∃ N₀ : ℕ, ∀ n : ℕ, N₀ ≤ n →
    (∀ A : Finset ℝ, A.card = n → ∃ B : Finset ℝ, B ⊆ A ∧
      (∀ x ∈ B, ∀ y ∈ B, x ≠ y → x+y ∉ A) ∧
      c * (Real.log (n : ℝ)) ^ (14/13 : ℝ) /
        (Real.log (Real.log (n : ℝ))) ^ (22/13 : ℝ) ≤ (B.card : ℝ)) ∧
    (∀ A : Finset ℤ, A.card = n → ∃ B : Finset ℤ, B ⊆ A ∧
      (∀ x ∈ B, ∀ y ∈ B, x ≠ y → x+y ∉ A) ∧
      c * (Real.log (n : ℝ)) ^ (14/13 : ℝ) /
        (Real.log (Real.log (n : ℝ))) ^ (22/13 : ℝ) ≤ (B.card : ℝ)) := by
  obtain ⟨c,hc,N,h⟩ := RootStep569.endpoint_unconditional569
  refine ⟨c,hc,max N ⌈Real.exp 1⌉₊,?_⟩
  intro n hn
  obtain ⟨hn₀,hn₁⟩ := max_le_iff.mp hn
  have hexp : Real.exp 1 ≤ (n:ℝ) :=
    (Nat.le_ceil _).trans (Nat.cast_le.mpr hn₁)
  have hll : 0 ≤ Real.log (Real.log (n:ℝ)) := by
    apply Real.log_nonneg
    simpa using Real.log_le_log (Real.exp_pos 1) hexp
  have ⟨hZ,hR⟩ := h n hn₀
  rw [Real.rpow_neg hll,← div_eq_mul_inv] at hR hZ
  constructor
  · intro A hA
    have hmax : Sub205Gdef.hostMaxReal A ∈
        (Sub205Gdef.sumFreeFamilyReal A).image Finset.card :=
      Finset.max'_mem _ _
    obtain ⟨B,hB,hcard⟩ := Finset.mem_image.mp hmax
    obtain ⟨hBA,hfree⟩ := Sub205Gdef.mem_sumFreeFamilyReal.mp hB
    exact ⟨B,hBA,hfree,hR.trans (Nat.cast_le.mpr
      ((Sub205Gdef.g787Real_le_of_card_eq hA).trans hcard.ge))⟩
  · intro A hA
    obtain ⟨B,hBA,hfree,hcard⟩ := Sub200Close.exists_card_eq_hostMaxOfHost200 A
    exact ⟨B,hBA,hfree,hZ.trans (Nat.cast_le.mpr
      ((Sub205Gdef.g787_le_of_card_eq hA).trans hcard.ge))⟩

/-- Definition independent of the project's min-max construction. -/
noncomputable def guaranteed (n : ℕ) : ℕ :=
  sSup {m : ℕ | ∀ A : Finset ℝ, A.card = n →
    ∃ B : Finset ℝ, B ⊆ A ∧ m ≤ B.card ∧ ∀ x ∈ B, ∀ y ∈ B, x ≠ y → x+y ∉ A}

theorem same_extremum (n : ℕ) : guaranteed n = Sub205Gdef.g787Real n := by
  let S := {m : ℕ | ∀ A : Finset ℝ, A.card = n →
    ∃ B : Finset ℝ, B ⊆ A ∧ m ≤ B.card ∧ ∀ x ∈ B, ∀ y ∈ B, x ≠ y → x+y ∉ A}
  have ha : Sub205Gdef.g787Real n ∈ S := by
    intro A hA
    have hmax : Sub205Gdef.hostMaxReal A ∈
        (Sub205Gdef.sumFreeFamilyReal A).image Finset.card :=
      Finset.max'_mem _ _
    obtain ⟨B,hB,hcard⟩ := Finset.mem_image.mp hmax
    obtain ⟨hBA,hfree⟩ := Sub205Gdef.mem_sumFreeFamilyReal.mp hB
    exact ⟨B,hBA,(Sub205Gdef.g787Real_le_of_card_eq hA).trans hcard.ge,hfree⟩
  have hb : ∀ m ∈ S, m ≤ Sub205Gdef.g787Real n := by
    intro m hm
    apply Sub205Gdef.le_g787Real_of_forall
    intro A hA
    obtain ⟨B,hBA,hcard,hfree⟩ := hm A hA
    exact hcard.trans (Finset.le_max' _ _ (Finset.mem_image.mpr
      ⟨B,Sub205Gdef.mem_sumFreeFamilyReal.mpr ⟨hBA,hfree⟩,rfl⟩))
  exact le_antisymm (csSup_le ⟨_,ha⟩ hb)
    (le_csSup (show BddAbove S from ⟨_,fun _ h => hb _ h⟩) ha)

/-- Check the specific constants in the intermediate configuration theorem.
    The factor 10^110 is NOT asserted for the final lower bound. -/
theorem fixed_config (k : ℕ) (hk : 9216 ≤ k) :
    Sub437Scaled435.Config (10^110) k := by
  have hlog : Real.log ((RootNum569.alpha0569 k)⁻¹) ≤ RootNum569.L569 k := by
    have ha := RootNum569.alpha0569_pos (k:=k) (by omega)
    refine (Real.log_le_log (inv_pos.mpr ha) ?_).trans (RootNum569.log_alpha0_le (by omega))
    rw [← one_div]
    exact div_le_div_of_nonneg_right (by norm_num) ha.le
  intro N inst hodd S hcard hsize
  exact RootIter569.config_of_step569 RootStep569.stepHyp569_of_one_step569
    hk hlog N hodd S hcard hsize

#print axioms RootStep569.one_step569
#print axioms RootStep569.stepHyp569_of_one_step569
#print axioms RootStep569.endpoint_unconditional569
#print axioms fixed_config
#print axioms same_extremum
#print axioms every_host
#print RootStep569.endpoint_unconditional569
#check Independent787.every_host
end Independent787
