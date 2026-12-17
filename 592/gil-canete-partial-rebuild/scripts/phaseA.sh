#!/bin/bash
export PATH=/home/exedev/.elan/bin:$PATH
export ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1
cd /home/exedev/MathDyad/subs-1217/F/run/Erdos592
sha256sum -c --quiet SHA256SUMS && echo SHA256SUMS_OK
sha256sum -c --quiet INPUTS.sha256 && echo INPUTS_OK
exec nice -n 19 bash -c 'ulimit -v 8000000; exec timeout 5400 python3 -B partial_seatF.py /home/exedev/MathDyad/subs-1217/F/lean/fc592 A'
