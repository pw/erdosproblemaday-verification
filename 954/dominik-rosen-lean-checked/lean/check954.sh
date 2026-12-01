#!/bin/bash
# Run after `lake build Rosen954` succeeds. Statement match + axioms, tampered-olean control, then leanchecker on every submitted module
# (non-fresh: re-checks each module's own declarations in the kernel; Mathlib/FC oleans come from their official caches/builds).
cd /tmp/e1130/fc; export PATH="$HOME/.elan/bin:$PATH"
st(){ echo "$(date -u +%FT%TZ) $*" >> /tmp/e1130/steps954.tsv; }
( nice -n 19 lake env lean /tmp/e1130/audit954/Audit954.lean ) > /tmp/e1130/audit954/audit.log 2>&1; st "audit exit=$?"
( nice -n 19 lake build NegCtl.Bad NegCtl.Good ) > /tmp/e1130/audit954/negctl_build.log 2>&1; st "negctl build exit=$?"
( nice -n 19 lake env leanchecker NegCtl.Bad ) > /tmp/e1130/audit954/ctl_bad.log 2>&1; st "ctl_bad exit=$?"
( nice -n 19 lake env leanchecker NegCtl.Good ) > /tmp/e1130/audit954/ctl_good.log 2>&1; st "ctl_good exit=$?"
for m in OMAReductions.R_Erdos954_erdos_954_variants_upper_R1 Rosen954.Base Rosen954.Upper Rosen954.Cluster Rosen954.Refute Rosen954.GapRefute Rosen954.Gaps Rosen954.SumFree Rosen954.Check Rosen954.Check2; do
  ( /usr/bin/time -v nice -n 19 lake env leanchecker $m ) > /tmp/e1130/audit954/chk_$m.log 2>&1; st "leanchecker $m exit=$?"
done
st done
