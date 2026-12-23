#!/bin/bash
S=/home/exedev/MathDyad/subs-1222/S39; cd /home/exedev/MathDyad/subs-1223/HC; export LEAN_PATH=$(cat $S/leanpath.txt)
T=$HOME/.elan/toolchains/leanprover--lean4---v4.34.1/bin; ulimit -S -s 65520
exec $T/lean -j1 -M12000 -s131072 --plugin=$S/so/arithmetic.so=initialize_Erdos1020General_DyadBinary --run Dump.lean dump
