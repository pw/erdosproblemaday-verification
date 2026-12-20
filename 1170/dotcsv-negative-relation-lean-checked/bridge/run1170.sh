#!/bin/bash
export LEAN_PATH="$(cat ~/MathDyad/subs-1220/B/w1170.txt):$(cat ~/MathDyad/subs-1220/B/mp1170.txt)"
L=$HOME/.elan/toolchains/leanprover--lean4---v4.32.0/bin/lean
cd ~/MathDyad/subs-1220/B
echo "== bridge $(date -u +%T)"; $L --version; $L --trust=0 FCBridge1170.lean; echo BRIDGE_RC=$?
echo "== negative control $(date -u +%T)"; $L --trust=0 NegControl1170.lean; echo NEG_RC=$?
