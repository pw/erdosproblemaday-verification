import Nucleo592
-- Seat E bridge: FC's statement shape, with the answer re-typed by us using fully qualified names.
universe u
open Cardinal Ordinal

def seatBad (β : Ordinal.{u}) : Prop :=
  β=0 ∨ β=2 ∨ ∃ γ : Ordinal.{u}, β=Ordinal.omega0^γ ∧
    (γ=0 ∨ (∃ ξ : Ordinal.{u}, γ=Ordinal.omega0^ξ) ∨
    (∃ ξ η : Ordinal.{u}, η ≤ ξ ∧ γ=Ordinal.omega0^ξ+Ordinal.omega0^η) ∨
    (∃ ξ η ζ : Ordinal.{u}, η ≤ ξ ∧ ζ ≤ η ∧ γ=Ordinal.omega0^ξ+Ordinal.omega0^η+Ordinal.omega0^ζ ∧
      True))

-- The predicate is literally FC's (body restated by hand, checked by rfl).

theorem seat_bad_bridge (β : Ordinal.{u}) : β.card ≤ Cardinal.aleph0 →
    (_root_.OrdinalCardinalRamsey (Ordinal.omega0 ^ β) (Ordinal.omega0 ^ β) 3 ↔ seatBad β) :=
  Erdos592.erdos_592 β

