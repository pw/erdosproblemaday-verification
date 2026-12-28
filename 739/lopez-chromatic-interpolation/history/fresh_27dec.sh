#!/bin/bash
cd /home/exedev/MathDyad/subs-1227/JL13/build
export LEAN_PATH="$(lake env printenv LEAN_PATH)"
for n in Bridge Foreman Final Centered ModelStep Galvin Compact Singular Split Palette; do
  echo "=== $n"; lake env leanchecker -v --fresh $n 2>&1 | tail -3; echo "rc=$?"
done
