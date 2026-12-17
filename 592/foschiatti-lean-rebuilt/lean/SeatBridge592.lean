import Nucleo592
-- Seat E bridge: FC's statement shape, with the answer re-typed by us using fully qualified names.
universe u
open Cardinal Ordinal

def seatAnswer (β : Ordinal.{u}) : Prop :=
  β=0 ∨ β=2 ∨ ∃ γ : Ordinal.{u}, β=Ordinal.omega0^γ ∧
    (γ=0 ∨ (∃ ξ : Ordinal.{u}, γ=Ordinal.omega0^ξ) ∨
    (∃ ξ η : Ordinal.{u}, η ≤ ξ ∧ γ=Ordinal.omega0^ξ+Ordinal.omega0^η) ∨
    (∃ ξ η ζ : Ordinal.{u}, η ≤ ξ ∧ ζ ≤ η ∧ γ=Ordinal.omega0^ξ+Ordinal.omega0^η+Ordinal.omega0^ζ ∧
      (ξ=0 ∨ Ordinal.omega0^ξ=ξ) ∧ (η=0 ∨ Ordinal.omega0^η=η) ∧ (ζ=0 ∨ Ordinal.omega0^ζ=ζ)))

-- The predicate is literally FC's (body restated by hand, checked by rfl).
theorem seat_pred_is_fc : @_root_.OrdinalCardinalRamsey.{u} = fun α β c =>
    ∀ red blue : SimpleGraph α.ToType, IsCompl red blue →
      (∃ s, red.IsClique s ∧ typeLT s = β) ∨ ∃ s, blue.IsClique s ∧ Cardinal.mk s = c := rfl

theorem seat_bridge (β : Ordinal.{u}) : β.card ≤ Cardinal.aleph0 →
    (_root_.OrdinalCardinalRamsey (Ordinal.omega0 ^ β) (Ordinal.omega0 ^ β) 3 ↔ seatAnswer β) :=
  Erdos592.erdos_592 β

#print axioms seat_bridge
#print axioms seat_pred_is_fc
#check @Erdos592.todos_los_ordinales
#print axioms Erdos592.todos_los_ordinales
#check @Erdos592.tres_unidades
#check @Erdos592.omega_mas_dos
#check @Erdos592.epsilon_mas_dos
#print axioms Erdos592.omega_mas_dos
#print axioms Erdos592.epsilon_mas_dos
