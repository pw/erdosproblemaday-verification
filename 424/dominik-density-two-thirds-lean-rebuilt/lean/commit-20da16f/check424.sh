#!/bin/bash
# After `lake build E424` succeeds: statement match + axioms, controls, then leanchecker (non-fresh) on every E424 module. erdos 2026-12-01
cd /tmp/e1130/fc; export PATH="$HOME/.elan/bin:$PATH"
st(){ echo "$(date -u +%FT%TZ) $*" >> /tmp/e1201/steps424.tsv; }
D=/tmp/e1201/audit424
( nice -n 19 lake env lean $D/Audit424.lean ) > $D/audit.log 2>&1; st "audit exit=$?"
( nice -n 19 lake env leanchecker NegCtl.Bad ) > $D/ctl_bad.log 2>&1; st "ctl_bad exit=$?"
( nice -n 19 lake env leanchecker NegCtl.Good ) > $D/ctl_good.log 2>&1; st "ctl_good exit=$?"
grep -rl "sorry\|native_decide\|^axiom \|debug.skipKernelTC\|implemented_by\|@\[extern" E424 > $D/grep_hits.txt; st "source grep hits=$(wc -l < $D/grep_hits.txt)"
fails=0; n=0
for f in $(find E424 -name '*.lean' | sort); do m=$(echo ${f%.lean} | tr / .); n=$((n+1))
  ( nice -n 19 lake env leanchecker $m ) > $D/chk_$m.log 2>&1; rc=$?; [ $rc -ne 0 ] && fails=$((fails+1)) && st "leanchecker $m exit=$rc"
done
st "leanchecker modules=$n fails=$fails"
st "check done"
