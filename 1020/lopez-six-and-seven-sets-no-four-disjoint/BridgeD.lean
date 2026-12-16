import Cierre
-- Seat D bridge: FC erdos_1020 (91804c0) specialised to r = 6, k = 4, written in FC's own text.
theorem seatD_fc_r6 : ∀ n : ℕ, 6 * 4 - 1 ≤ n →
    Erdos1020.f n 6 4 = max ((6 * 4 - 1).choose 6) (n.choose 6 - (n - 4 + 1).choose 6) :=
  fun n hn => Four.erdos_1020_6_4 n hn
-- a concrete value derived through the bridge
theorem seatD_f25 : Erdos1020.f 25 6 4 = 102487 := by
  rw [seatD_fc_r6 25 (by decide)]; decide
#print axioms seatD_fc_r6
#print axioms seatD_f25
