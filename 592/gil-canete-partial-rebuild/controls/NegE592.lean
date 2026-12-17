import FormalConjecturesForMathlib.SetTheory.Cardinal.SimpleGraph
-- Seat F (erdos tick 2026-12-17): bridge from Enrique Gil Canete's theorem statement to the seat answer used for row apgehz.
-- Fresh file: imports only FC's predicate module (FC 9097e2f; byte-identical at f387342). Opens none of the submitter's namespaces.
universe u
open Cardinal Ordinal

-- FC's predicate body restated by hand, checked by rfl.
theorem seat_pred_is_fc : @_root_.OrdinalCardinalRamsey.{u} = fun α β c =>
    ∀ red blue : SimpleGraph α.ToType, IsCompl red blue →
      (∃ s, red.IsClique s ∧ typeLT s = β) ∨ ∃ s, blue.IsClique s ∧ Cardinal.mk s = c := rfl

-- Seat answer, copied verbatim from ~/MathDyad/subs-1216/E/lean/Bridge592.lean
def seatAnswer (β : Ordinal.{u}) : Prop :=
  β=0 ∨ β=2 ∨ ∃ γ : Ordinal.{u}, β=Ordinal.omega0^γ ∧
    (γ=0 ∨ (∃ ξ : Ordinal.{u}, γ=Ordinal.omega0^ξ) ∨
    (∃ ξ η : Ordinal.{u}, η ≤ ξ ∧ γ=Ordinal.omega0^ξ+Ordinal.omega0^η) ∨
    (∃ ξ η ζ : Ordinal.{u}, η ≤ ξ ∧ ζ ≤ η ∧ γ=Ordinal.omega0^ξ+Ordinal.omega0^η+Ordinal.omega0^ζ ∧
      (ξ=0 ∨ Ordinal.omega0^ξ=ξ) ∧ (η=0 ∨ Ordinal.omega0^η=η) ∧ (ζ=0 ∨ Ordinal.omega0^ζ=ζ)))
def seatBad (β : Ordinal.{u}) : Prop :=
  β=0 ∨ β=2 ∨ ∃ γ : Ordinal.{u}, β=Ordinal.omega0^γ ∧
    (γ=0 ∨ (∃ ξ : Ordinal.{u}, γ=Ordinal.omega0^ξ) ∨
    (∃ ξ η : Ordinal.{u}, η ≤ ξ ∧ γ=Ordinal.omega0^ξ+Ordinal.omega0^η) ∨
    (∃ ξ η ζ : Ordinal.{u}, η ≤ ξ ∧ ζ ≤ η ∧ γ=Ordinal.omega0^ξ+Ordinal.omega0^η+Ordinal.omega0^ζ ∧
      True))

-- The submitter's three definitions, copied byte-for-byte from src/outer/Classification.lean.in lines 12069-12077,
-- declared in a namespace of the same name so that the hypothesis below has exactly the type printed for his theorem.
namespace Erdos592
noncomputable section
def addend (a : Ordinal.{u}) : Prop := ∃ ξ : Ordinal.{u}, a = ω^ξ
def oneOrEpsilon (a : Ordinal.{u}) : Prop := a = 1 ∨ a = ω^a

/-- Count every summand with its multiplicity. -/
def erdos_592.answer (β : Ordinal.{u}) : Prop :=
  β ≤ 2 ∨
  (∃ a : Ordinal.{u}, addend a ∧ β = ω^a) ∨
  (∃ a b : Ordinal.{u}, addend a ∧ addend b ∧ b ≤ a ∧ β = ω^(a+b)) ∨
  (∃ a b c : Ordinal.{u}, oneOrEpsilon a ∧ oneOrEpsilon b ∧ oneOrEpsilon c ∧
    b ≤ a ∧ c ≤ b ∧ β = ω^(a+b+c))
end
end Erdos592

theorem oe_to (a : Ordinal.{u}) (h : Erdos592.oneOrEpsilon a) :
    ∃ ξ : Ordinal.{u}, a = Ordinal.omega0^ξ ∧ (ξ=0 ∨ Ordinal.omega0^ξ=ξ) := by
  rcases h with h|h
  · exact ⟨0, by rw [h, Ordinal.opow_zero], Or.inl rfl⟩
  · exact ⟨a, h, Or.inr h.symm⟩

theorem oe_from (ξ : Ordinal.{u}) (h : ξ=0 ∨ Ordinal.omega0^ξ=ξ) :
    Erdos592.oneOrEpsilon (Ordinal.omega0^ξ) := by
  rcases h with rfl|h
  · exact Or.inl (Ordinal.opow_zero _)
  · refine Or.inr ?_
    rw [h]; exact h.symm

theorem pow_le_iff (ξ η : Ordinal.{u}) : Ordinal.omega0^η ≤ Ordinal.omega0^ξ ↔ η ≤ ξ :=
  Ordinal.opow_le_opow_iff_right Ordinal.one_lt_omega0

theorem le_two_cases (b : Ordinal.{u}) (h : b ≤ 2) : b=0 ∨ b=1 ∨ b=2 := by
  rcases h.eq_or_lt with rfl|lt
  · exact .inr (.inr rfl)
  rw [←one_add_one_eq_two,←Order.succ_eq_add_one,Order.lt_succ_iff,Order.le_one_iff] at lt
  exact lt.imp_right Or.inl

theorem answer_iff_seatBad (β : Ordinal.{u}) : Erdos592.erdos_592.answer β ↔ seatBad β := by
  constructor
  · rintro (h|⟨a,⟨ξ,ha⟩,hb⟩|⟨a,b,⟨ξ,ha⟩,⟨η,hb⟩,hba,hβ⟩|⟨a,b,c,ha,hb,hc,hba,hcb,hβ⟩)
    · rcases le_two_cases β h with rfl|rfl|rfl
      · exact Or.inl rfl
      · exact Or.inr (Or.inr ⟨0, (Ordinal.opow_zero _).symm, Or.inl rfl⟩)
      · exact Or.inr (Or.inl rfl)
    · exact Or.inr (Or.inr ⟨a, hb, Or.inr (Or.inl ⟨ξ, ha⟩)⟩)
    · subst ha; subst hb
      exact Or.inr (Or.inr ⟨_, hβ, Or.inr (Or.inr (Or.inl ⟨ξ, η, (pow_le_iff ξ η).mp hba, rfl⟩))⟩)
    · obtain ⟨ξ,rfl,hξ⟩ := oe_to a ha
      obtain ⟨η,rfl,hη⟩ := oe_to b hb
      obtain ⟨ζ,rfl,hζ⟩ := oe_to c hc
      exact Or.inr (Or.inr ⟨_, hβ, Or.inr (Or.inr (Or.inr ⟨ξ, η, ζ, (pow_le_iff ξ η).mp hba,
        (pow_le_iff η ζ).mp hcb, rfl, hξ, hη, hζ⟩))⟩)
  · rintro (rfl|rfl|⟨γ,hβ,rfl|⟨ξ,hγ⟩|⟨ξ,η,hηξ,hγ⟩|⟨ξ,η,ζ,hηξ,hζη,hγ,hξ,hη,hζ⟩⟩)
    · exact Or.inl zero_le
    · exact Or.inl le_rfl
    · exact Or.inl (by rw [hβ, Ordinal.opow_zero]; exact one_le_two)
    · exact Or.inr (Or.inl ⟨γ, ⟨ξ, hγ⟩, hβ⟩)
    · exact Or.inr (Or.inr (Or.inl ⟨_, _, ⟨ξ, rfl⟩, ⟨η, rfl⟩, (pow_le_iff ξ η).mpr hηξ, by rw [hβ, hγ]⟩))
    · exact Or.inr (Or.inr (Or.inr ⟨_, _, _, oe_from ξ hξ, oe_from η hη, oe_from ζ hζ,
        (pow_le_iff ξ η).mpr hηξ, (pow_le_iff η ζ).mpr hζη, by rw [hβ, hγ]⟩))

/-- From the submitter's headline theorem (its exact printed type) to FC's predicate with the seat answer. -/
theorem bridge_from_enrique_seatBad
    (H : ∀ (β : Ordinal.{u}), β.card ≤ ℵ₀ →
      (OrdinalCardinalRamsey (ω ^ β) (ω ^ β) 3 ↔ Erdos592.erdos_592.answer β)) :
    ∀ β : Ordinal.{u}, β.card ≤ Cardinal.aleph0 →
      (_root_.OrdinalCardinalRamsey (Ordinal.omega0 ^ β) (Ordinal.omega0 ^ β) 3 ↔ seatBad β) :=
  fun β hc => (H β hc).trans (answer_iff_seatBad β)
