#!/bin/bash
# leanchecker --fresh on the rebuilt #739 tree, exit code captured directly (no pipe).
export PATH=$HOME/.elan/bin:$PATH
cd /home/exedev/MathDyad/subs-1228/F739/formal
L=/home/exedev/MathDyad/subs-1228/F739
echo "=== fresh start $(date -u +%T)" > $L/fresh.log
/usr/bin/time -v lake env leanchecker --fresh Bridge >> $L/fresh.log 2>&1
rc=$?
echo "leanchecker rc=$rc" >> $L/fresh.log
echo "=== fresh end $(date -u +%T)" >> $L/fresh.log
