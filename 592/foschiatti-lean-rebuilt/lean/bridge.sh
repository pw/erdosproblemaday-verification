#!/bin/bash
export PATH=/home/exedev/.elan/bin:$PATH
W=/home/exedev/MathDyad/subs-1216/E/lean/work
cd /home/exedev/MathDyad/subs-1216/E/lean/repo/lean
LP="$W:$(lake env printenv LEAN_PATH)"
cp ../../Bridge592.lean $W/SeatBridge592.lean; cp ../../Neg592.lean $W/SeatNeg592.lean
cd $W
LEAN_PATH="$LP" lean -DwarningAsError=true SeatBridge592.lean; echo BRIDGE_RC=$?
LEAN_PATH="$LP" lean SeatNeg592.lean; echo NEG_RC=$?
