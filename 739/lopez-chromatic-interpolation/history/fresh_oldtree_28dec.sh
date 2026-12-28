#!/bin/bash
# leanchecker --fresh on the #739 Lean graph layer (Javilop/erdos-739-chromatic-interpolation formal/, 7ec31f6),
# re-run 28 Dec with the checker's OWN exit code (the 27 Dec run piped through tail, so its rc was tail's).
export PATH=$HOME/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1227/JL13/build
L=/home/exedev/MathDyad/subs-1228/F739
echo "start $(date -u +%T)" > $L/fresh_Bridge.log
/usr/bin/time -v lake env leanchecker --fresh Bridge >> $L/fresh_Bridge.log 2> $L/fresh_Bridge.time; rc=$?
echo "leanchecker rc=$rc end $(date -u +%T)" >> $L/fresh_Bridge.log
