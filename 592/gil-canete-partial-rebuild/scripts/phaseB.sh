#!/bin/bash
export PATH=/home/exedev/.elan/bin:$PATH
export ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1
cd /home/exedev/MathDyad/subs-1217/F/run/Erdos592
exec python3 -B partial_seatF.py /home/exedev/MathDyad/subs-1217/F/lean/fc592 B
