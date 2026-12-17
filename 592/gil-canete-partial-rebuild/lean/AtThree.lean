import Erdos592Odd
open Ordinal
#print axioms Erdos592.Clock.at_three
#check @Erdos592.Clock.at_three
#print Erdos592.Clock.OddClock
-- negative control: the same conclusion at exponent 4 must NOT follow from at_three
example (h : Erdos592.Clock.OddClock 3 35) : OrdinalCardinalRamsey ((ω : Ordinal) ^ (ω ^ (4 : ℕ) : Ordinal)) ((ω : Ordinal) ^ (ω ^ (4 : ℕ) : Ordinal)) 3 := Erdos592.Clock.at_three h
