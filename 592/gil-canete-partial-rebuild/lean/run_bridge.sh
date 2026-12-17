#!/bin/bash
export PATH=/home/exedev/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1217/F/lean/fc592
for f in BridgeE592 NegE592; do echo "=== $f"; lake env lean /home/exedev/MathDyad/subs-1217/F/lean/bridge/$f.lean; echo "EXIT $f $?"; done
