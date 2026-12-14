import Erdos887
open Filter Finset Real

lemma qr (n : ℕ) : ((n:ℝ) ^ ((1:ℝ)/4)) = Real.sqrt (Real.sqrt n) := by
  rw [Real.sqrt_eq_rpow, Real.sqrt_eq_rpow, ← Real.rpow_mul (by positivity)]; norm_num

lemma card_eq (C : ℝ) (n : ℕ) (hn : 0 < n) :
    #{ d ∈ Ioo ⌊√n⌋₊ ⌈√n + C * n^((1 : ℝ) / 4)⌉₊ | d ∣ n } =
    (n.divisors.filter fun (d : ℕ) => Real.sqrt n < (d : ℝ) ∧
        (d : ℝ) < Real.sqrt n + C * Real.sqrt (Real.sqrt n)).card := by
  congr 1
  ext d
  simp only [Finset.mem_filter, Finset.mem_Ioo, Nat.mem_divisors, qr]
  rw [Nat.floor_lt (Real.sqrt_nonneg _), Nat.lt_ceil]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩; exact ⟨⟨h3, hn.ne'⟩, h1, h2⟩
  · rintro ⟨⟨h3, -⟩, h1, h2⟩; exact ⟨⟨h1, h2⟩, h3⟩

/-- FC `Erdos887.erdos_887.parts.ii`, text copied from FC 9ffa7bd. -/
theorem fc_parts_ii : ∃ K, ∀ C > (0 : ℝ), ∀ᶠ n in atTop,
    #{ d ∈ Ioo ⌊√n⌋₊ ⌈√n + C * n^((1 : ℝ) / 4)⌉₊ | d ∣ n } ≤ K := by
  refine ⟨5, fun C hC => ?_⟩
  obtain ⟨N, hN⟩ := Erdos887Verification.optimal.1 C hC
  filter_upwards [eventually_ge_atTop (N + 1)] with n hn
  rw [card_eq C n (by omega)]
  convert hN n (by omega)

/-- 5 is least (answer of FC parts.i). -/
theorem fc_least : ∀ K : ℕ, (∀ C > (0 : ℝ), ∀ᶠ n in atTop,
    #{ d ∈ Ioo ⌊√n⌋₊ ⌈√n + C * n^((1 : ℝ) / 4)⌉₊ | d ∣ n } ≤ K) → 5 ≤ K := by
  intro K hK
  apply Erdos887Verification.optimal.2
  intro C hC
  obtain ⟨N, hN⟩ := Filter.eventually_atTop.1 (hK C hC)
  refine ⟨N + 1, fun n hn => ?_⟩
  have := hN n (by omega)
  rw [card_eq C n (by omega)] at this
  convert this

#print axioms fc_parts_ii
#print axioms fc_least
#print axioms Erdos887Verification.optimal
#print axioms Erdos887Verification.attained
#print axioms Erdos887Verification.six_polynomials
#print axioms Erdos887.upstreamStrongBL
#print axioms OAI.NumberTheory.Vojta.strong_bombieri_lang
