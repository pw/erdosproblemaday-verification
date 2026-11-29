#!/bin/bash
# Waits for the replay to end, then runs the post-build checks, then leanchecker --fresh.
until grep -qE "^build [01] " /tmp/e1125/sunflower/replay/steps.tsv; do sleep 30; done
if grep -q "^build 0 " /tmp/e1125/sunflower/replay/steps.tsv; then
  bash /tmp/e1125/sunflower/real/post.sh
  bash /tmp/e1125/sunflower/lc_fresh.sh
else
  echo "build did not finish cleanly; post skipped $(date -u +%FT%TZ)" >> /tmp/e1125/sunflower/real/steps.tsv
fi
