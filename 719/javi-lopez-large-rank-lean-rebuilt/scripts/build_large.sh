#!/bin/bash
cd ~/MathDyad/subs-1218/B719/large/formal
export PATH=$HOME/.elan/bin:$PATH
set -o pipefail
echo "START $(date -u +%T) rev $(git rev-parse HEAD)"
lake build --wfail 2>&1 | tail -40; echo "BUILD_RC=${PIPESTATUS[0]} $(date -u +%T)"
lake env lean -DwarningAsError=true Audit.lean > ../../audit_local.txt 2>&1; echo "AUDIT_RC=$? $(date -u +%T)"
lake env leanchecker --fresh -v Audit > ../../replay_local.txt 2>&1; echo "REPLAY_RC=$? $(date -u +%T)"
cp ../bridge/FCBridge.lean ../bridge/Tamper.lean ../bridge/Tamper2.lean . 2>/dev/null || cp ~/MathDyad/subs-1218/B719/bridge/*.lean .
lake env lean FCBridge.lean > ../../bridge_out.txt 2>&1; echo "BRIDGE_RC=$? $(date -u +%T)"
lake env lean Tamper.lean > ../../tamper_out.txt 2>&1; echo "TAMPER_RC=$? (must be nonzero)"
lake env lean Tamper2.lean > ../../tamper2_out.txt 2>&1; echo "TAMPER2_RC=$? (must be nonzero)"
rm -f FCBridge.lean Tamper.lean Tamper2.lean
