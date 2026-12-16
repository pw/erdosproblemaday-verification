import Audit787
open Filter

/-! Seat E bridge: FC's `g` (copied verbatim from FormalConjectures 91804c0,
ErdosProblems/787.lean + FormalConjecturesForMathlib RestrictedSumset.lean). -/
namespace FCcopy
def restrictedSumset {α : Type*} [Add α] [DecidableEq α] (S : Finset α) : Finset α :=
  S.offDiag.image (fun p => p.1 + p.2)

noncomputable def g (G : Type*) [Add G] [DecidableEq G] (n : ℕ) : ℕ :=
  sSup {m : ℕ | ∀ A : Finset G, A.card = n →
    ∃ B ⊆ A, m ≤ B.card ∧ Disjoint (restrictedSumset B) A}

theorem disj_iff {G : Type*} [Add G] [DecidableEq G] (A B : Finset G) :
    Disjoint (restrictedSumset B) A ↔ ∀ b₁ ∈ B, ∀ b₂ ∈ B, b₁ ≠ b₂ → b₁ + b₂ ∉ A := by
  unfold restrictedSumset
  rw [Finset.disjoint_left]
  constructor
  · intro h b₁ hb₁ b₂ hb₂ hne hmem
    have hmem' : b₁ + b₂ ∈ Finset.image (fun p : G × G => p.1 + p.2) B.offDiag :=
      Finset.mem_image.2 ⟨(b₁, b₂), Finset.mem_offDiag.2 ⟨hb₁, hb₂, hne⟩, rfl⟩
    exact h hmem' hmem
  · intro h x hx hxA
    obtain ⟨⟨b₁, b₂⟩, hp, rfl⟩ := Finset.mem_image.1 hx
    obtain ⟨hb₁, hb₂, hne⟩ := Finset.mem_offDiag.1 hp
    exact h b₁ hb₁ b₂ hb₂ hne hxA

theorem le_g {G : Type*} [Add G] [DecidableEq G] [Infinite G] {n m : ℕ}
    (h : ∀ A : Finset G, A.card = n → ∃ B ⊆ A, m ≤ B.card ∧ Disjoint (restrictedSumset B) A) :
    m ≤ g G n := by
  refine le_csSup (bddAbove_def.2 ⟨n, fun m' hm' => ?_⟩) h
  obtain ⟨A, hA⟩ := Infinite.exists_subset_card_eq G n
  obtain ⟨B, hBA, hmB, -⟩ := hm' A hA
  exact hmB.trans ((Finset.card_le_card hBA).trans_eq hA)
end FCcopy

namespace SeatE787
noncomputable def F (n : ℕ) : ℝ :=
  Real.log (n : ℝ) ^ (14/13 : ℝ) / Real.log (Real.log (n : ℝ)) ^ (22/13 : ℝ)

/-- every_host ⇒ FC's g ℝ and g ℤ are eventually ≥ c·F(n), same c. -/
theorem bridge : ∃ c : ℝ, 0 < c ∧ ∀ᶠ n : ℕ in atTop,
    c * F n ≤ (FCcopy.g ℝ n : ℝ) ∧ c * F n ≤ (FCcopy.g ℤ n : ℝ) := by
  obtain ⟨c, hc, N, h⟩ := Independent787.every_host
  refine ⟨c, hc, eventually_atTop.2 ⟨N, fun n hn => ?_⟩⟩
  obtain ⟨hR, hZ⟩ := h n hn
  constructor
  · have key : ⌈c * F n⌉₊ ≤ FCcopy.g ℝ n := FCcopy.le_g (fun A hA => by
      obtain ⟨B, hBA, hfree, hcard⟩ := hR A hA
      refine ⟨B, hBA, Nat.ceil_le.mpr ?_, (FCcopy.disj_iff A B).mpr hfree⟩
      rw [F, mul_div_assoc']; exact hcard)
    exact (Nat.le_ceil _).trans (by exact_mod_cast key)
  · have key : ⌈c * F n⌉₊ ≤ FCcopy.g ℤ n := FCcopy.le_g (fun A hA => by
      obtain ⟨B, hBA, hfree, hcard⟩ := hZ A hA
      refine ⟨B, hBA, Nat.ceil_le.mpr ?_, (FCcopy.disj_iff A B).mpr hfree⟩
      rw [F, mul_div_assoc']; exact hcard)
    exact (Nat.le_ceil _).trans (by exact_mod_cast key)

/-- FC `variants.beker`-shaped consequence: every exponent 1 + θ with θ < 1/13. -/
theorem fc_shape (θ : ℝ) (h1 : θ < 1/13) :
    ∀ᶠ n : ℕ in atTop, Real.log n ^ (1 + θ) ≤ (FCcopy.g ℝ n : ℝ) := by
  obtain ⟨c, hc, hb⟩ := bridge
  have hδ : 0 < 1/13 - θ := by linarith
  have hL : Tendsto (fun n : ℕ => Real.log n) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  have ho := (isLittleO_log_rpow_rpow_atTop (22/13 : ℝ) hδ).bound hc
  have hev := hL.eventually ho
  have hbig := hL.eventually (eventually_gt_atTop (Real.exp 1))
  filter_upwards [hb, hev, hbig] with n hbn hn hLn
  have Lpos : 0 < Real.log (n:ℝ) := lt_trans (Real.exp_pos 1) hLn
  have LLpos : 0 < Real.log (Real.log (n:ℝ)) := by
    have := Real.log_lt_log (Real.exp_pos 1) hLn
    rw [Real.log_exp] at this; linarith
  have hb' : Real.log (Real.log (n:ℝ)) ^ (22/13:ℝ) ≤ c * Real.log (n:ℝ) ^ (1/13 - θ) := by
    simpa [Real.norm_eq_abs, abs_of_nonneg (Real.rpow_nonneg LLpos.le _),
      abs_of_nonneg (Real.rpow_nonneg Lpos.le _)] using hn
  have hpos : 0 < Real.log (Real.log (n:ℝ)) ^ (22/13:ℝ) := Real.rpow_pos_of_pos LLpos _
  have key : Real.log (n:ℝ) ^ (1+θ) ≤ c * F n := by
    rw [F, mul_div_assoc', le_div_iff₀ hpos]
    calc Real.log (n:ℝ) ^ (1+θ) * Real.log (Real.log (n:ℝ)) ^ (22/13:ℝ)
        ≤ Real.log (n:ℝ) ^ (1+θ) * (c * Real.log (n:ℝ) ^ (1/13 - θ)) :=
          mul_le_mul_of_nonneg_left hb' (Real.rpow_nonneg Lpos.le _)
      _ = c * (Real.log (n:ℝ) ^ (1+θ) * Real.log (n:ℝ) ^ (1/13 - θ)) := by ring
      _ = c * Real.log (n:ℝ) ^ (14/13:ℝ) := by
          rw [← Real.rpow_add Lpos, show (1 + θ) + (1/13 - θ) = (14/13:ℝ) by ring]
  exact key.trans hbn.1

/-- equality of the submitter's `guaranteed` with FC's g ℝ (copied). -/
theorem guaranteed_eq_fc (n : ℕ) : Independent787.guaranteed n = FCcopy.g ℝ n := by
  unfold Independent787.guaranteed FCcopy.g
  congr 1; ext m
  simp only [Set.mem_setOf_eq]
  refine forall_congr' fun A => imp_congr_right fun _ => ?_
  constructor
  · rintro ⟨B, h1, h2, h3⟩; exact ⟨B, h1, h2, (FCcopy.disj_iff A B).mpr h3⟩
  · rintro ⟨B, h1, h2, h3⟩; exact ⟨B, h1, h2, (FCcopy.disj_iff A B).mp h3⟩

#print axioms bridge
#print axioms fc_shape
#print axioms guaranteed_eq_fc
end SeatE787
