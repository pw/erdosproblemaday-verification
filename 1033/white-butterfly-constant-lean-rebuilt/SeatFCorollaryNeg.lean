import Erdos1033Proof
/-! Seat F (2026-12-16): nat-only corollaries of White's headline theorem (no Real1033 in the statement). -/
open Erdos1033.EndToEndBridgeV3 (realY0)
open Erdos1033.FiniteGraphToStepGraphon
open Lean.Grind
local notation "R" => Erdos1033.Real1033

theorem seatF_nat_form {n : Nat} (hn : 0 < n) (G : FiniteSimpleGraph n) (he : 4 * edgeCount G > n ^ 2) :
    ∃ u v w, Triangle G u v w ∧ 1463877226963 * n < 1000000000000 * G.triDegSum u v w := by
  obtain ⟨u, v, w, ht, hle⟩ := erdos_1033_full_conjecture.2.1 hn G he
  refine ⟨u, v, w, ht, ?_⟩
  have hlo := Erdos1033.EndToEndBridgeV3.real1033_root_summary.2.2.1.1
  have hnR : (0 : R) < (n : R) := OrderedRing.pos_natCast_of_pos n hn
  have h1 : (1463877226961 : R) / 1000000000000 * n < realY0 * n :=
    OrderedRing.mul_lt_mul_of_pos_right hlo hnR
  have hpos : (0 : R) < 1000000000000 := Erdos1033.Real1033.rat_lt.mpr (by decide)
  have h2 : (1463877226961 : R) / 1000000000000 * 1000000000000 = 1463877226961 :=
    Field.div_mul_cancel (by intro h0; grind)
  have key : (1463877226963 : R) * n < 1000000000000 * (G.triDegSum u v w : R) := by
    have h3 := OrderedRing.mul_lt_mul_of_pos_right (Std.lt_of_lt_of_le h1 hle)
      hpos
    grind
  have key' : ((1463877226963 * n : Nat) : R) < ((1000000000000 * G.triDegSum u v w : Nat) : R) := by
    simp only [Semiring.natCast_mul]; exact key
  exact Rat.natCast_lt_natCast.mp (Erdos1033.Real1033.rat_lt.mp key')

theorem seatF_seven_fifths {n : Nat} (hn : 0 < n) (G : FiniteSimpleGraph n) (he : 4 * edgeCount G > n ^ 2) :
    ∃ u v w, Triangle G u v w ∧ 7 * n ≤ 5 * G.triDegSum u v w := by
  obtain ⟨u, v, w, ht, h⟩ := seatF_nat_form hn G he
  exact ⟨u, v, w, ht, by omega⟩

#print axioms erdos_1033_full_conjecture
#print axioms erdos_1033_scaled_lower_bound
#print axioms seatF_nat_form
#print axioms seatF_seven_fifths
