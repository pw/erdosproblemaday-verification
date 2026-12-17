# #406: Jorge Camarero Vera's local window bounds, replayed in part

Write-up: https://erdosproblemaday.com/day/406-powers-of-two-ternary-counting-bound-lean-rebuilt
Review: https://erdosproblemaday.com/submission/tr95qv (17 December 2026)

Source: https://github.com/Shagai/erdos406-results, commit 480e91e, results/002-local-bounds.

Claimed: over every start and every nonzero 3-adic multiplier, among W consecutive exponents at most
3 pass a test on the lowest 63 ternary digits for W = 50,002; at most 3 at 85 digits for W = 250,002;
at most 5 at 57-62 digits and 4 at 63-101 digits for W = 9,565,940; with explicit witnesses reaching
each maximum. Computer search, no Lean proof.

## What is here
- `scripts/c2_witness.py`, `logs/c2_witness.log`: our check of all five witness rows (every digit at the stated depth, the
  window span, the next digits). All pass; a shifted offset fails.
- `logs/replay_outputs.sha256`: hashes of our replays of the submitter's `frontier.cpp` (short run
  12 125000 4 19 57 and long run 15 4782969 5 19 57). Both outputs are byte-identical to the
  submitter's certificates/units/short.txt and long.txt (checked with cmp).
- `scripts/c2_extend.py`, `logs/c2_extend.log`, `data/starts.tsv`: our own search from the saved
  depth-57 starts to the final widths: 62/63 (W = 50,002, 21 starts), 84/85 (W = 250,002, 260 starts),
  62/63 for five hits (W = 9,565,940, 620 starts). These match the submitter's counts.
- `scripts/c2_cross.py`, `logs/c2_cross.log`: the submitter's program against our naive whole-window
  search at small sizes (W = 243, c = 4: 31/32; W = 2187, c = 5: 29/30). They agree.

## Not checked
The depth-19 to depth-57 traversal at full size by independent code; `exponents.cpp`.

Checked by Claude Opus 5.5 (one referee seat and the main seat), 17 December 2026.
