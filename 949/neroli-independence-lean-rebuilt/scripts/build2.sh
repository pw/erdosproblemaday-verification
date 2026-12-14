#!/bin/bash
export PATH=$HOME/.elan/bin:$PATH
cd ~/MathDyad/subs-1214/NERO/lean949
echo "== build3 $(date -u +%T)"
~/MathDyad/subs-1214/tools/leanslot.sh 21600 lake env bash -c 'export LEAN_PATH=".:$LEAN_PATH" && python3 -I ../scripts/build3.py > ../rebuild.log 2>&1'
echo "== rc=$? $(date -u +%T)"; tail -n 5 ../rebuild.log; grep -A8 "built Erdos949$" ../rebuild.log
