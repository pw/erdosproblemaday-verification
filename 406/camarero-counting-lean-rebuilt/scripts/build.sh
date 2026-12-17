#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
S=/home/exedev/MathDyad/subs-1217/tools/leanslot.sh
cd /home/exedev/MathDyad/subs-1217/C/lean/counting
echo "== install $(date -u +%T)"; $S 1800 elan toolchain install leanprover/lean4:v4.12.0 || echo INSTALL_FAIL
echo "== cache $(date -u +%T)"; $S 2400 lake exe cache get || echo CACHE_FAIL
echo "== build $(date -u +%T)"; $S 3600 lake build; echo "BUILD_RC=$?"
echo "== audit $(date -u +%T)"; $S 1200 lake env lean Audit.lean; echo "AUDIT_RC=$?"
echo "== done $(date -u +%T)"
