# Erdős #778, related question: the first player wins the clique game on boards of every clique number r ≥ 5

Erdős Problem a Day, 26 December 2026. Page: https://erdosproblemaday.com/day/778-clique-game-alice-wins-at-every-clique-number-from-five-lean-rebuilt
Submission reviewed: https://erdosproblemaday.com/submission/bx9bt3 (ToskElCalcetin; Lean by Claude Opus 5.6 by the submission's account; no human referee known to us).

## What is checked here

| File | What it is |
|---|---|
| `Bridge778.lean` | Our Lean file. It copies Formal Conjectures' five game definitions for #778, proves `aliceWinsClique_top_iff` (the submission's game on the board K_n is Formal Conjectures' `AliceWinsClique n`) and `every_clique_number_from_five` (for every r ≥ 5 a finite board of clique number exactly r on which Alice wins), then three controls that must fail. |
| `Bridge778.log` | Its compile log: the two axiom lines (`propext`, `Classical.choice`, `Quot.sound` only), then errors at lines 86, 92–93 and 101, all inside `namespace Controls` (line 76 on). |
| `check_defs.py`, `check_defs.out` | The five copied definitions equal Formal Conjectures' file at commit 685248b9d6c7d694d8f07fa39723ebd7d4c32768 (whitespace-normalised, doc comments ignored). A tampered copy (one `false` changed to `true` in `FirstWins`) is reported DIFFERENT. |
| `build_excerpt.txt` | Lines of the build log that name the #778 modules, the last line, and the number of lines containing "error" (0). The ⚠ marks are a Lean module-system notice about importing Mathlib, not errors. |
| `source_scan.txt` | Scan of the two #778 files for sorry, admit, added axioms, native_decide, implemented_by, extern, unsafe, skipKernelTC, opaque: 0 hits. |
| `leanchecker.txt` | Kernel replay of the module with `leanchecker` (non-fresh mode; no tampered-file control was run for the checker). |
| `run.sh` | How to reproduce. |

## Setup

Repository https://github.com/ToskElCalcetin/erdos-lean at 83d13e93c9f9e091d2312bdc49f5db4357361e78 (the #778 `Main.lean` and `Check.lean` are byte-identical to the submitted commit 11a8c87). Lean v4.36.0-rc1, Mathlib 625d8914199bc567cca9b91f90e8e5afafa5ae51 from the public cache (`lake exe cache get`). Our build covered the six results the reader submitted on 26 December (the repository holds more) in one run: 18,133 jobs, completed successfully.

## The controls

(a) Formal Conjectures' winning condition changed from `<` to `≤` (Alice wins ties): the bridge proof fails. (b) The corollary's derivation at r = 4: fails (the submission's theorem needs clique number ≥ 2 for G = K_(r−3)). (c) The corollary with clique number r + 1 instead of r: fails.

## Not run

Lean's fresh replay checker (`leanchecker --fresh`, which rechecks Mathlib too). The submission's Python program. We did not read the written proof line by line.
