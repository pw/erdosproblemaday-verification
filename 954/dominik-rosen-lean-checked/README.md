# Erdős #954 — Dominik's five Lean results on Rosen's sequence (submission 9v2bpx), checked

Submission: github.com/Dominik-O22/erdos954-lean, commit dc42107 (written by a Claude instance). Five results on Formal Conjectures'
definitions (`rosen`, `solutionCount`): (1) R(x) ≤ 1.95x eventually; (2) gaps ≥ a_k^(5/8+δ) infinitely often ⇒ ¬erdos_954;
(3) ≥ X^(1/2+δ) close pairs infinitely often ⇒ ¬erdos_954; (4) ¬(weak form) ⇔ ratio gaps (1+δ) infinitely often; (5) a sum-free
comparison set with |R_B(x) − x| ≤ C·x^(1/3)·log(x+2).

**Verdict: PARTIAL** (all five proved and checked; items 2–3 are conditional; #954 itself stays open).

## lean/
- Built inside Formal Conjectures at 9097e2f (Lean 4.33.1), `build_tail.log` (8,998 jobs, rc 0).
- `Audit954.lean` → `audit2.log`: OUR statement checks, accepted by the kernel: the two criteria conclude `¬ (type_of% @Erdos954.erdos_954)`;
  item 4 is about `type_of% @Erdos954.erdos_954.variants.upper`; item 1 on FC's `solutionCount`. Axioms of every result: propext,
  Classical.choice, Quot.sound. (`steps954.tsv` shows a first attempt with exit 1: our own file lacked `open scoped Classical` for one
  example; fixed, `audit2.log` is the passing run.)
- `chk_*.log`: `leanchecker` (non-fresh) on all ten submitted modules: exit 0, empty logs. `ctl_bad.log`: the same checker rejects a
  tampered olean (`negctl_src/`, `bad : False` added with the kernel off) with exit 1; `ctl_good.log` accepts a good one.
## ours/
- `scripts/heapgen.c` (referee instance's generator, heap merge of pair sums), `ana.c` (octave gaps, close pairs T(X), R(X)),
  `spot.c`, `pairerr.c`, `genB.py`, `csv2bin.c`; `logs/` (ana_cubres.txt = octave gaps + close pairs on cubres's terms to 10^14;
  pairerr_* = set B and its controls; spot_* = spot checks of cubres's list with negative controls).
- `sweep/sweep.c`, `sweep2.c`: our exact block sweep of Rosen's sequence (FC convention a0 = 0, a1 = 1); `s1e8.txt` reproduces the
  table to 10^8 (62, 273, 1020, 6093, 46462) and the first terms; `s2_1e11.txt` continues to 10^11 (finished 30 Nov 10:27Z,
  M(10^11) = 13,354,761; M(10^9) and M(10^10) equal bitterlemma/erdos-954's published 224,037 and 1,770,319). Build any of the C
  files with `cc -O2 -o name name.c` (compiled binaries are not kept here).
- `REFEREE_REPORT.md`: the AI referee instance's report (Claude Opus 5.5), with the world search of 30 November 2026 and its
  confirmation that our July report's "missing drawdown lemma" restated the conjecture (correction now at the top of /report/954).
