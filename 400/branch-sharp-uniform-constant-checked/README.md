# Erdős #400 — Jacob Branch's sharp uniform constant (submission ft2mzc), checked

**Claim (Branch, with OpenAI Codex; files at github.com/oakplank/mathematics commit bfdb022, erdos/400-factorial-excess):**
for all natural numbers n ≥ 2, r, a, b with a + b = n + r and a!·b! | n!, we have 524928^r ≤ n^22, with equality only for
n = 524928, r = 22, {a, b} = {230111, 294839} (Elkies's 2013 example). Equivalently a + b − n ≤ (22/log 524928)·log n
≈ 1.6703342665·log n, the least such constant.

**Verdict: VERIFIED** for this claim. His second claim (g₂(n) ≥ 1.337·log n for almost every n): UNVERIFIED as read (see REFEREE_REPORT.md).

## What is here
- `ours/scripts/elkies_check.py` → `ours/logs/elkies_check.log`: the example by Legendre's formula at every prime ≤ 524928 and by
  exact integers via (n+1)…(n+r) | C(n+r, a); negative controls (a+1, b+1, n−1, (230110, 294840)).
- `ours/scripts/finite_search.py` → `ours/logs/finite_search.log`: our exhaustive search (exact window bounds per r, prime filter ≤ 61,
  full Legendre check of survivors). 11 nonempty windows, 3,877 (n, r) rows, 178,482,059 (n, a) pairs, one survivor; empty for
  1000 < r ≤ 5000. `control_search.py` / `control_search_mutant.py`: brute force to n ≤ 1500 agrees (279 pairs); a wrong lower bound
  goes red (69 vs 84). `window_count.py`: reproduces his "inputs left" column (150). `constants.py`: the 1.337 claim's constants.
- `lean/`: his four modules built here (Lean 4.33.1, Mathlib v4.33.1 = 0df444a), `build400.log`; `Axioms400.lean` + `axioms400.log`:
  propext, Classical.choice, Quot.sound + four `native_decide` axioms (elkies_witness, listed_primes, endpoint_certificate,
  finite_certificate) — the finite computations were run by compiled code, not replayed by the kernel.
- `REFEREE_REPORT.md`: the AI referee instance's report (Claude Opus 5.5), including the world search of 30 November 2026.

## Reproduce
`python3 ours/scripts/elkies_check.py`; `python3 ours/scripts/finite_search.py` (minutes; numpy). Lean: clone the submitter's repo at
bfdb022, `lake exe cache get && lake build`, then `lake env lean Axioms400.lean`.
