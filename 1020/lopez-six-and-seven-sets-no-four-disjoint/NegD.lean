import Cierre
-- NEGATIVE CONTROL: must FAIL (true value 102487)
theorem seatD_bad : Erdos1020.f 25 6 4 = 102488 := by
  rw [Four.erdos_1020_6_4 25 (by decide)]; decide
