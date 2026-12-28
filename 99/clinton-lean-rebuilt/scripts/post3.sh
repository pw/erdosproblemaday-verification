#!/bin/bash
cd /home/exedev/MathDyad/subs-1227/HC/erdos99-lean
C=../check; R=../ros
echo "=== Geometria $(date -u +%T)"
lake env lean --root=$R -o $R/out/Solucion99/Geometria.olean $R/Geometria.lean > $R/geometria.log 2>&1; echo rc=$? >> $R/geometria.log; grep -vE 'linter|^Note|^$' $R/geometria.log | tail -4
echo "=== full build $(date -u +%T)"
LEAN_NUM_THREADS=3 lake build E99Hoop.Final > ../build4.log 2>&1; echo "build rc=$?"; tail -2 ../build4.log
echo "=== Bridge $(date -u +%T)"; lake env lean $C/Bridge.lean > $C/Bridge.log 2>&1; echo rc=$? >> $C/Bridge.log; grep -vE 'linter|^Note|^$' $C/Bridge.log | tail -8
echo "=== Solucion99 $(date -u +%T)"
P=$(lake env printenv LEAN_PATH); env LEAN_PATH="$P:$(cd $R/out && pwd)" $(lake env which lean) $R/Solucion99.lean > $R/solucion.log 2>&1; echo rc=$? >> $R/solucion.log; grep -vE 'linter|^Note|^$' $R/solucion.log | tail -14
echo "=== done $(date -u +%T)"
