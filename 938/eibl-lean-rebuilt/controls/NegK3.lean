import Erdos938
/-! Seat B bridge (erdos tick 2026-12-17): Formal Conjectures `erdos_938` (FC f387342) is equivalent
to boundedness of Eibl's counting functions A and R. FC definitions transcribed verbatim. -/
open Classical

namespace FCB

-- FormalConjecturesForMathlib/Data/Nat/Full.lean (f387342)
def Full (k : ℕ) (n : ℕ) : Prop := ∀ p ∈ n.primeFactors, p^k ∣ n
abbrev FPowerful : ℕ → Prop := Full 2
-- FormalConjecturesForMathlib/Combinatorics/AP/Basic.lean (f387342)
def IsAPOfLengthWith (s : Set ℕ) (l : ℕ∞) (a d : ℕ) : Prop :=
  ENat.card s = l ∧ s = {a + n • d | (n : ℕ) (_ : n < l)}
def IsAPOfLength (s : Set ℕ) (l : ℕ∞) : Prop := ∃ a d : ℕ, IsAPOfLengthWith s l a d
-- FormalConjectures/ErdosProblems/938.lean (f387342): the proposition of `erdos_938`
def FC938 : Prop := {P : Finset ℕ | IsAPOfLength (P : Set ℕ) 3 ∧ ∃ k,
    P = {Nat.nth FPowerful k, Nat.nth FPowerful (k + 1), Nat.nth FPowerful (k + 3)}}.Finite

open Erdos938

theorem powerful_iff (n : ℕ) : Erdos938.Powerful n ↔ 0 < n ∧ FPowerful n := Iff.rfl

theorem sq_FP (n : ℕ) : FPowerful (n ^ 2) := by
  intro p hp
  rw [Nat.primeFactors_pow _ (by norm_num)] at hp
  exact pow_dvd_pow_of_dvd (Nat.dvd_of_mem_primeFactors hp) 2

theorem inf_FP : (Set.ofPred FPowerful).Infinite :=
  Set.infinite_of_injective_forall_mem (f := fun n : ℕ => n ^ 2)
    (Nat.pow_left_injective (by norm_num)) (fun n => sq_FP n)

theorem not_FP_two : ¬ FPowerful 2 := by
  intro h
  have := h 2 (Nat.mem_primeFactors.2 ⟨Nat.prime_two, dvd_refl 2, by norm_num⟩)
  exact absurd this (by decide)

theorem FP_one : FPowerful 1 := by intro p hp; simp at hp

/-- any FC-powerful number strictly between nth k and nth (k+2) is nth (k+1) -/
theorem between {k n : ℕ} (hn : FPowerful n) (h1 : Nat.nth FPowerful k < n)
    (h2 : n < Nat.nth FPowerful (k + 2)) : n = Nat.nth FPowerful (k + 1) := by
  obtain ⟨j, -, rfl⟩ := Nat.exists_lt_card_nth_eq hn
  have a := (Nat.nth_lt_nth inf_FP).1 h1
  have b := (Nat.nth_lt_nth inf_FP).1 h2
  have : j = k + 1 := by omega
  rw [this]

theorem consec_iff (x d : ℕ) : ConsecAP x d ↔ ∃ k, Nat.nth FPowerful k = x ∧
    Nat.nth FPowerful (k + 1) = x + d ∧ Nat.nth FPowerful (k + 2) = x + 2 * d := by
  have mono := Nat.nth_strictMono inf_FP
  have mem := Nat.nth_mem_of_infinite inf_FP
  constructor
  · rintro ⟨hd, ⟨hx0, hx⟩, ⟨_, hy⟩, ⟨_, hz⟩, hno⟩
    obtain ⟨k, -, hk⟩ := Nat.exists_lt_card_nth_eq (p := FPowerful) hx
    have h1gt : x < Nat.nth FPowerful (k + 1) := hk ▸ mono (Nat.lt_succ_self k)
    have h1le : Nat.nth FPowerful (k + 1) ≤ x + d := by
      by_contra hc; push_neg at hc
      have := Nat.le_nth_of_lt_nth_succ hc hy
      omega
    have h1 : Nat.nth FPowerful (k + 1) = x + d := by
      by_contra hc
      exact hno _ h1gt (by omega) hc ⟨by omega, mem (k + 1)⟩
    have h2gt : x + d < Nat.nth FPowerful (k + 2) := h1 ▸ mono (Nat.lt_succ_self (k + 1))
    have h2le : Nat.nth FPowerful (k + 2) ≤ x + 2 * d := by
      by_contra hc; push_neg at hc
      have hc' : x + 2 * d < Nat.nth FPowerful (k + 1 + 1) := hc
      have := Nat.le_nth_of_lt_nth_succ hc' hz
      omega
    have h2 : Nat.nth FPowerful (k + 2) = x + 2 * d := by
      by_contra hc
      exact hno _ (by omega) (by omega) (by omega) ⟨by omega, mem (k + 2)⟩
    exact ⟨k, hk, h1, h2⟩
  · rintro ⟨k, hk, h1, h2⟩
    have a01 : Nat.nth FPowerful k < Nat.nth FPowerful (k + 1) := mono (Nat.lt_succ_self k)
    have a12 : Nat.nth FPowerful (k + 1) < Nat.nth FPowerful (k + 2) := mono (Nat.lt_succ_self _)
    have hd : 0 < d := by omega
    have hx0 : 0 < x := by
      by_contra hc
      have hx : x = 0 := by omega
      by_cases hd1 : d = 1
      · subst hd1; subst hx
        have := mem (k + 2); rw [h2] at this; exact not_FP_two this
      · have := between (k := k) FP_one (by omega) (by omega)
        omega
    refine ⟨hd, ⟨hx0, hk ▸ mem k⟩, ⟨by omega, h1 ▸ mem (k + 1)⟩, ⟨by omega, h2 ▸ mem (k + 2)⟩, ?_⟩
    intro n hn1 hn2 hn3 hP
    have := between (k := k) hP.2 (by omega) (by omega)
    omega

def T : Set (ℕ × ℕ) := {p | ConsecAP p.1 p.2}
def f (p : ℕ × ℕ) : Finset ℕ := {p.1, p.1 + p.2, p.1 + 2 * p.2}

theorem f_injOn : Set.InjOn f T := by
  rintro ⟨x, d⟩ hp ⟨y, e⟩ hq hfe
  have hd := hp.1; have he := hq.1
  simp only [f] at hfe
  have m1 : x ∈ ({y, y + e, y + 2 * e} : Finset ℕ) := by rw [← hfe]; simp
  have m2 : y ∈ ({x, x + d, x + 2 * d} : Finset ℕ) := by rw [hfe]; simp
  have m3 : x + 2 * d ∈ ({y, y + e, y + 2 * e} : Finset ℕ) := by rw [← hfe]; simp
  have m4 : y + 2 * e ∈ ({x, x + d, x + 2 * d} : Finset ℕ) := by rw [hfe]; simp
  simp only [Finset.mem_insert, Finset.mem_singleton] at m1 m2 m3 m4
  simp only at hd he
  have : x = y ∧ d = e := by omega
  rw [this.1, this.2]

theorem S_eq : {P : Finset ℕ | IsAPOfLength (P : Set ℕ) 3 ∧ ∃ k,
    P = {Nat.nth FPowerful k, Nat.nth FPowerful (k + 1), Nat.nth FPowerful (k + 2)}} = f '' T := by
  have mono := Nat.nth_strictMono inf_FP
  ext P
  constructor
  · rintro ⟨⟨a, e, -, hset⟩, k, hP⟩
    have a01 : Nat.nth FPowerful k < Nat.nth FPowerful (k + 1) := mono (Nat.lt_succ_self k)
    have a12 : Nat.nth FPowerful (k + 1) < Nat.nth FPowerful (k + 2) := mono (Nat.lt_succ_self _)
    have hu : Nat.nth FPowerful k ∈ (P : Set ℕ) := by rw [hP]; simp
    have hv : Nat.nth FPowerful (k + 1) ∈ (P : Set ℕ) := by rw [hP]; simp
    have hw : Nat.nth FPowerful (k + 2) ∈ (P : Set ℕ) := by rw [hP]; simp
    rw [hset] at hu hv hw
    obtain ⟨n1, hn1, e1⟩ := hu
    obtain ⟨n2, hn2, e2⟩ := hv
    obtain ⟨n3, hn3, e3⟩ := hw
    have c1 : n1 < 3 := by exact_mod_cast hn1
    have c2 : n2 < 3 := by exact_mod_cast hn2
    have c3 : n3 < 3 := by exact_mod_cast hn3
    simp only [smul_eq_mul] at e1 e2 e3
    have key : Nat.nth FPowerful k + Nat.nth FPowerful (k + 2) = 2 * Nat.nth FPowerful (k + 1) := by
      have o1 : n1 = 0 ∨ n1 = 1 ∨ n1 = 2 := by omega
      have o2 : n2 = 0 ∨ n2 = 1 ∨ n2 = 2 := by omega
      have o3 : n3 = 0 ∨ n3 = 1 ∨ n3 = 2 := by omega
      rcases o1 with rfl | rfl | rfl <;> rcases o2 with rfl | rfl | rfl <;>
        rcases o3 with rfl | rfl | rfl <;> omega
    refine ⟨(Nat.nth FPowerful k, Nat.nth FPowerful (k + 1) - Nat.nth FPowerful k), ?_, ?_⟩
    · show ConsecAP _ _
      rw [consec_iff]
      exact ⟨k, rfl, by omega, by omega⟩
    · have ev : Nat.nth FPowerful k + (Nat.nth FPowerful (k + 1) - Nat.nth FPowerful k)
          = Nat.nth FPowerful (k + 1) := by omega
      have ew : Nat.nth FPowerful k + 2 * (Nat.nth FPowerful (k + 1) - Nat.nth FPowerful k)
          = Nat.nth FPowerful (k + 2) := by omega
      rw [hP]; simp only [f]; rw [ev, ew]
  · rintro ⟨⟨x, d⟩, hp, rfl⟩
    have hd : 0 < d := hp.1
    obtain ⟨k, hk, h1, h2⟩ := (consec_iff x d).1 hp
    refine ⟨⟨x, d, ?_, ?_⟩, k, ?_⟩
    · show (↑(f (x, d)) : Set ℕ).encard = 3
      rw [Set.encard_coe_eq_coe_finsetCard]
      rw [show (f (x, d)).card = 3 from Finset.card_eq_three.mpr
        ⟨x, x + d, x + 2 * d, by omega, by omega, by omega, rfl⟩]
      rfl
    · ext n
      simp only [f, Finset.coe_insert, Finset.coe_singleton, Set.mem_insert_iff,
        Set.mem_singleton_iff, Set.mem_ofPred_eq]
      constructor
      · rintro (h | h | h)
        · exact ⟨0, by norm_num, by simp [h]⟩
        · exact ⟨1, by norm_num, by simp [h]⟩
        · exact ⟨2, by norm_num, by simp [h, smul_eq_mul]⟩
      · rintro ⟨m, hm, rfl⟩
        have : m < 3 := by exact_mod_cast hm
        interval_cases m <;> simp [smul_eq_mul]
    · simp only [f, hk, h1, h2]

theorem T_finite_iff : T.Finite ↔ ∃ N, ∀ X, A X ≤ N := by
  constructor
  · intro hT
    refine ⟨hT.toFinset.card, fun X => Finset.card_le_card ?_⟩
    intro p hp
    simp only [Finset.mem_filter] at hp
    simpa [T] using hp.2.1
  · rintro ⟨N, hN⟩
    by_contra hinf
    obtain ⟨t, ht, hcard⟩ := Set.Infinite.exists_subset_card_eq hinf (N + 1)
    let X := t.sup (fun p => p.1 + 2 * p.2)
    have : t ⊆ ((Finset.range (X + 1) ×ˢ Finset.range (X + 1)).filter
        (fun p => ConsecAP p.1 p.2 ∧ p.1 + 2 * p.2 ≤ X)) := by
      intro p hp
      have hle : p.1 + 2 * p.2 ≤ X := Finset.le_sup (f := fun p => p.1 + 2 * p.2) hp
      have hc : ConsecAP p.1 p.2 := ht hp
      simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_range]
      exact ⟨⟨by omega, by omega⟩, hc, hle⟩
    have := Finset.card_le_card this
    have h2 := hN X
    unfold A at h2
    omega

/-- **Bridge**: FC's `erdos_938` proposition ↔ `A` is bounded. -/
theorem fc938_iff_A_bdd : FC938 ↔ ∃ N, ∀ X, A X ≤ N := by
  unfold FC938
  rw [S_eq, ← T_finite_iff]
  exact ⟨fun h => Set.Finite.of_finite_image h f_injOn, fun h => h.image f⟩

theorem bdd_iff_not_unbdd (g : ℕ → ℕ) : (∃ N, ∀ X, g X ≤ N) ↔ ¬ ∀ N, ∃ X, N ≤ g X := by
  constructor
  · rintro ⟨N, hN⟩ h
    obtain ⟨X, hX⟩ := h (N + 1)
    have := hN X; omega
  · intro h
    push_neg at h
    obtain ⟨N, hN⟩ := h
    exact ⟨N, fun X => (hN X).le⟩

/-- **Bridge + Eibl's `unbounded_iff`**: FC's `erdos_938` ↔ `R` (reduced count) is bounded. -/
theorem fc938_iff_R_bdd : FC938 ↔ ∃ N, ∀ X, R X ≤ N := by
  rw [fc938_iff_A_bdd, bdd_iff_not_unbdd, bdd_iff_not_unbdd]
  exact not_congr Erdos938.unbounded_iff

example : RBoundStatement := Erdos938.R_bound
example : ABoundStatement := Erdos938.A_bound
example : UnboundedIffStatement := Erdos938.unbounded_iff
example : ABCBoundStatement := Erdos938.abc_bound

end FCB

#print axioms FCB.consec_iff
#print axioms FCB.fc938_iff_A_bdd
#print axioms FCB.fc938_iff_R_bdd
