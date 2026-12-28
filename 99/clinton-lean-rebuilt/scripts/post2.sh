#!/bin/bash
cd /home/exedev/MathDyad/subs-1227/HC/erdos99-lean
C=../check; R=../ros
echo "=== build K32 $(date -u +%T)"; lake build E99Hoop.Slim.S02.K32_A_h9_768 E99Hoop.Slim.S02.End198B 2>&1 | tail -3
for f in Cond TamperPos TamperNeg1 TamperNeg2; do
  echo "=== $f $(date -u +%T)"; lake env lean $C/$f.lean > $C/$f.log 2>&1; echo "rc=$?" >> $C/$f.log; grep -vE 'linter|^Note|^$' $C/$f.log | tail -8 | cut -c1-400
done
echo "=== Geometria $(date -u +%T)"
lake env lean -o $R/out/Solucion99/Geometria.olean $R/Geometria.lean > $R/geometria.log 2>&1; echo rc=$? >> $R/geometria.log; tail -4 $R/geometria.log
echo "=== done $(date -u +%T)"
