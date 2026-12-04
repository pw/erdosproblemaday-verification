#!/bin/bash
# erdos 2026-12-04: finish the shuaoo-create/jsp-000452-lean (8111079) build and run every check; results for the next tick.
S=/tmp/e1204/auditj; st(){ echo "$(date -u +%FT%TZ) $*" >> $S/steps.tsv; }
while kill -0 2002985 2>/dev/null; do sleep 60; done
st "first build guard exited: $(tail -2 /tmp/e1204/buildjsp.log | tr '\n' ' ')"
cd /tmp/e1204/jsp452; export PATH=$HOME/.elan/bin:$PATH LEAN_NUM_THREADS=4
/tmp/e1202/memdiskguard.sh 10485760 172800 nice -n 12 lake build JSP452 > /tmp/e1204/buildjsp2.log 2>&1; rc=$?
st "resume build exit=$rc ($(grep -o 'Build completed.*' /tmp/e1204/buildjsp2.log))"
[ $rc -ne 0 ] && { st done-failed; exit $rc; }
export PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.33.1/bin:$PATH LEAN_PATH=$(cat $S/LEAN_PATH.txt)
( nice -n 12 lean Proof/JSP452.lean ) > $S/verify_entry.log 2>&1; st "their JSP452.lean exit=$?"
( nice -n 12 lean Audit1204/CompareJ.lean ) > $S/compare.log 2>&1; st "compare exit=$? $(grep -o 'Expr == .*' $S/compare.log)"
( nice -n 12 lean Audit1204/NegCtlJ.lean ) > $S/negctl.log 2>&1; st "negctl exit=$? (must be nonzero)"
/tmp/e1204/check.sh /tmp/e1204/jsp452 $S/LEAN_PATH.txt $S/modules.txt $S/lc 2 60 4
st "leanchecker: $(tail -1 $S/lc/steps.tsv)"
st done
