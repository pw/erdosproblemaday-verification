import ExactRange
open Thresholds
-- NEGATIVE CONTROL 1: wrong value at (90,512) must fail
example : maxCard 90 512 = 364 := by
  rw [closed_form (by decide) (by decide)]; decide
-- NEGATIVE CONTROL 2: closed_form outside its range (t=1,N=20; true value 10) must not give 12
example : maxCard 1 20 = 12 := by
  rw [closed_form (by decide) (by decide)]
