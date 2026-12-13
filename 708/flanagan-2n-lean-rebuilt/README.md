# #708 — Maxwell Flanagan's g(n) ≤ 2n Lean proof, rebuilt (13 Dec 2026)

Page: https://erdosproblemaday.com/day/708-two-n-for-every-n-flanagan-lean-rebuilt
Source: github.com/mfflanag1/erdos-708 at 67c87baa52d138f4d74a90188435cb289fb00c2b (lean/flanagan_commit.txt), Lean 4.32.1.

- lean/build.log, build.time, steps.tsv — `lake build`: 8,674 jobs, 3m42s, no errors.
- lean/axioms.log — `Erdos708.erdos708` (hypothesis RSHyp) depends on propext, Classical.choice, Quot.sound + four native_decide auxiliaries (check_ok, lcheck_ok, pp_sum_1000_q, recip_sum_8192_q).
- lean/fc708_pr8104.lean, fc708_pr4388.lean — the two open Formal Conjectures drafts (definitions source).
- lean/Bridge708.lean + bridge708.log — verbatim draft definitions; proves g n ≤ 2n, the (2+ε)n main statement (#8104) and parts i/ii (#4388), each conditional on RSHyp.
- lean/BridgeCtl708.lean + bridge708_ctl.log — control: 2n → 2n−1 is rejected.
- lean/leanchecker_attempt_steps.tsv — first leanchecker attempt killed by the memory guard (exit 143) while other jobs ran; not a result.
- lean/leanchecker/ — leanchecker on the whole root module exhausts memory (56 GB RSS in 70 s, killed twice; see leanchecker_rerun.time). Run per module under a 16 GB cgroup (per_module.sh): all 18 Erdos708.* modules exit 0 (permodule.tsv). Controls in the same workspace (steps.tsv, from lc.sh): tampered NegCtl.Bad exit 1, NegCtl.Good exit 0. --fresh not run.
- recompute/indep708.py + .log — our own exact recomputation of the four native_decide facts from the Lean definitions (with a failing control); semantic708.py + .log — row bounds vs true window sums.
- referee/ — referee seat's scripts and logs: rs_check (Rosser–Schoenfeld clauses to 1e7), strong.c (exhaustive strong form, widths ≤ 10; width 11 finished n ≤ 10 before its 3000 s limit, strong_10_11.log; n = 11 at width 11 is A = {1..11}, trivial since 11! divides any product of 11 consecutive integers), cover.c + val.py (solver control), small.py, lemma6.py, mid.py; verify.log / independent.log (submitter's scripts re-run).
