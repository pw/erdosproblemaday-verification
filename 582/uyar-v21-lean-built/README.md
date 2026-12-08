# Erdős #582: Ali Uyar's version 2.1 Lean proof of F_e(3,3;4) <= 652, built here 7 Dec 2026

Source: github.com/aliuyar1234/edge-folkman-652, tag v2026.12-lean4 = commit 266cabba156243f2cd1d0547ceb9e3bc2519e34a;
certificate archive from his release, SHA-256 f719d0b8c8b30d8cc5eb873733503ce40999f2fb9c7a9e6e1db5a57bbd454c24 (= his pin).
Lean 4.34.0, no Mathlib, no native_decide/sorry/axiom in the 454 source files (grep); heavy checks are `decide +kernel`.

- logs/lake_build_582.log: `lake build` 460 jobs, "Build completed successfully", 9,028 s; Verify.lean audits 61,999
  declarations; `Folkman.Solution.fe334_record : FolkmanUpper 652` depends on [propext, Classical.choice, Quot.sound].
- scripts/check582.lean + logs/run_check582.log (ours): the claim restated in our own words (loopless symmetric
  adjacency on Fin 652, no four pairwise adjacent vertices, every colouring symmetric on edges has a one-colour triangle)
  derived from fe334_record with the standard axioms; the deliberate control `FolkmanUpper 651 := fe334_record` fails.
- scripts/cmp_graph.py (+ negctl): the graph in his Lean source equals the G_652 our 5 Dec bundle rebuilt from v1
  (42,103 edges, sorted-edge-list SHA-256 0d647801...); one extra apex bit changes it.
- scripts/group_bad.lean + logs/run_group_bad.log: a copy of certificate Group0000.bin with one bit flipped is rejected
  by `decide`; group_good (untouched copy) compiles.
- NOT yet in this bundle: `lake env leanchecker Folkman Verify` (started 11:41Z 7 Dec; result to be added).

## 8 December 2026: leanchecker
`lake env leanchecker Folkman Verify` (Lean 4.34.0, normal mode, LEAN_NUM_THREADS=3, under memguard) re-checked
the compiled declarations of both modules: exit 0, no error lines, 4,670 s (`logs/leanchecker.log`). Control: a
non-existent module is rejected (`logs/leanchecker_missing_module_ctl.log`, rc 1). We did not run a tampered-olean
control for this step (the build tree was deleted afterwards to free disk).
