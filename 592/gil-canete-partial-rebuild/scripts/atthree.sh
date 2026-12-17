#!/bin/bash
export PATH=/home/exedev/.elan/bin:$PATH
export ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1
W=/home/exedev/MathDyad/subs-1217/F/run/Erdos592/work
FC=/home/exedev/MathDyad/subs-1217/F/lean/fc592
LP=$W/ordinal:$W/modules2:$W/modules:$W/stream:$FC/.lake/build/lib/lean
for p in $FC/.lake/packages/*; do LP=$LP:$p/.lake/build/lib/lean; done
export LEAN_PATH=$LP
cd /home/exedev/MathDyad/subs-1217/F/lean/bridge
cat > AtThree.lean <<'L'
import Erdos592Odd
open Ordinal
#print axioms Erdos592.Clock.at_three
#check @Erdos592.Clock.at_three
#print Erdos592.Clock.OddClock
-- negative control: the same conclusion at exponent 4 must NOT follow from at_three
example (h : Erdos592.Clock.OddClock 3 35) : OrdinalCardinalRamsey ((ω : Ordinal) ^ (ω ^ (4 : ℕ) : Ordinal)) ((ω : Ordinal) ^ (ω ^ (4 : ℕ) : Ordinal)) 3 := Erdos592.Clock.at_three h
L
lean AtThree.lean; echo "EXIT $?"
