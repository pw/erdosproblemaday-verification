#!/bin/bash
export PATH=/home/exedev/.elan/toolchains/leanprover--lean4---v4.34.1/bin:/usr/bin:/bin LEAN_PATH=/tmp/e1125/sunflower/negctl/out
cd /tmp/e1125/sunflower/negctl
s=$(date +%s); nice -n 19 leanchecker --fresh NegCtl.Bad > ctl_Bad--fresh.log 2>&1; echo "NegCtl.Bad --fresh exit=$? wall=$(( $(date +%s)-s ))s" >> ctl_steps.tsv
