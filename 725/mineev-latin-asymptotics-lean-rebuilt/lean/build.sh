#!/bin/bash
# erdos 2026-12-02: build #725 (MrMineev/erdos725 d9d0cd8) with --wfail, then Verify.lean + our audit + control.
cd /tmp/e1202/m725/repo; export PATH="$HOME/.elan/bin:$PATH"; S=/tmp/e1202/m725; st(){ echo "$(date -u +%FT%TZ) $*" >> $S/steps.tsv; }
st "start build d9d0cd8 (free $(df -BG --output=avail / | tail -1))"
LEAN_NUM_THREADS=8 /tmp/e1202/memdiskguard.sh 12000000 21600 nice -n 15 lake --wfail build > $S/build.log 2>&1; rc=$?; st "build exit=$rc (free $(df -BG --output=avail / | tail -1))"
[ $rc -ne 0 ] && { st done; exit $rc; }
( nice -n 15 lake env lean Verify.lean ) > $S/audit/verify.log 2>&1; st "verify exit=$?"
( nice -n 15 lake env lean $S/audit/Audit725.lean ) > $S/audit/audit.log 2>&1; st "audit exit=$?"
( nice -n 15 lake env lean $S/audit/NegCtl725.lean ) > $S/audit/negctl.log 2>&1; st "negctl exit=$? (must be nonzero)"
st done
