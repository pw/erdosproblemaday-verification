import PrimeFactorUnimodality
/-! NEGATIVE CONTROL: must FAIL. Claims unimodality at k = 4 from the same library. -/
open PrimeFactorUnimodality
theorem tamper_k4_unimodal : IsUnimodal (primeFactorDensity 4) :=
  (completeClassification_elementary 4 (by norm_num)).mpr (by norm_num)
theorem tamper_k_le_4 : ∀ k : Nat, 1 ≤ k → (IsUnimodal (primeFactorDensity k) ↔ k ≤ 4) :=
  completeClassification_elementary
