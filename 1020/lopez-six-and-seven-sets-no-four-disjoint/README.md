# #1020 — Javi Lopez, six- and seven-sets with no four pairwise disjoint members (every n)

Submission h3tfed (15 Dec 2026), repository github.com/Javilop/erdos-1020-six-sets (current commit cecc110; public CI at 2191758, Lean sources identical). Page: https://erdosproblemaday.com/day/1020-six-and-seven-sets-no-four-disjoint-every-n-lean

## Rank six: rebuilt by us (15 Dec 2026)
- `lake build +Cierre` in a copy of `formal/` (Lean/Mathlib v4.33.1, toolchain and manifest here): 1,159 jobs, success, `logs/build_rank6_cierre.log`.
- `BridgeD.lean`: Formal Conjectures' `erdos_1020` at r = 6, k = 4, in FC's own wording, from `Four.erdos_1020_6_4`; plus f(25,6,4) = 102487. Log `logs/BridgeD.log`: both `[propext, Classical.choice, Quot.sound]`.
- `NegD.lean`: f(25,6,4) = 102488 by the same route must FAIL. Log `logs/NegD.log`: `decide` proves the proposition false, exit 1.
- `Enunciado_as_submitted.lean`: the submission's copy of FC's definitions. `HasHypergraphMatching`, `extremalNumber` and `f` are textually identical to FC at 91804c0 (15 Dec) and 3bc39c3 (16 Dec).

## Rank seven: public from-source build, audited (16 Dec 2026)
- GitHub Actions run 49543757657, commit 2191758, 20/20 jobs passed. `logs/github_run49543757657_job152737841264_report.log` is GitHub's own log of the final job, fetched with `gh api repos/Javilop/erdos-1020-six-sets/actions/jobs/152737841264/logs`.
- The workflow (`.github/workflows/lean.yml`, `.github/actions/build-lean/action.yml`, `ci/lean_ci.py`) checks each source's SHA-256, refuses pre-existing objects, compiles every one of the 1,502 project modules with `lean`, replays `Conclusion` and `Remate31` with `leanchecker`, then `#print axioms` on the rank-seven statements. Unchanged between 2191758 and cecc110.
- In that log: `Four.Article.erdos_1020_7_4 {n} (hn : 27 ≤ n) : Erdos1020.f n 7 4 = max (Nat.choose 27 7) (n.choose 7 - (n - 4 + 1).choose 7)`, plus `seven_literal`, `seven_cases` and the 12 `Remate31` theorems, all `[propext, Classical.choice, Quot.sound]`.
- Not done: a rank-seven build on our own machine.

## Arithmetic
`crossover.py` (stdlib): clique vs triple family; the triple family first wins at n = 4r + 1 (25, 29). The range between Kleitman (n = 4r) and Frankl 2013 (n ≥ 7r − 3) is 25..38 and 29..45. Output `logs/crossover.log`.
