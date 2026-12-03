# Erdős #757 — Ouahchi, "Sidon subsets of (4,5)-sets: the constant is at least 8/15": refereed twice

Submission v9t3ae (Amin Ouahchi, 1 December 2026). Paper + author's checks: github.com/aminouahchiao-lab/erdos-757-8-15-Proposed-Improved-Bound
at commit c820c6797cb36e4bc1f39d9a0bd1597b78195f92 (not copied here). Page: https://erdosproblemaday.com/day/757-lower-bound-eight-fifteenths-refereed-twice

Claim: every linear F7-free 3-uniform hypergraph has 15·tau <= 3n + 4m + 2c; hence every (4,5)-set A has a Sidon subset of size
>= (8|A| + 6c)/15, so c* >= 8/15. Both readings here are AI seats (Claude Opus 5.5) — the same model that refereed the proof for the author and drafted his paper, so not independent of it; the proof was found by Claude Fable 5.2 (the paper's AI statement). No human has checked every step.

## referee1-2dec/ (first referee, 2 December; read line by line in the paper's order)
- my757.py — own enumeration of linear F7-free 3-graphs: 1,140 classes on <= 10 points, no violation, the stated equality cases;
  with the F7 filter off the violation appears (my757_n7_nof7.txt); 11 points, m <= 10 (my757_n11_m10.txt).
- anneal757.py — adversarial search (logs anneal_n14/n18; anneal_nof7_n9 = control without the F7 condition, gzipped).
- f7_45.py — F7 cannot occur among the 3-term progressions of a (4,5)-set (exact computation, with controls).
- reduce757.py — h(A) = |A| - tau(H(A)) on random (4,5)-sets; fails on non-(4,5)-sets (control).
- check_8_15_run.txt — the author's script, run here: passes.

## referee2-3dec/ (second referee, 3 December; read in REVERSE order, new code)
- gen11.py — nauty (pynauty 2.8.8.1) canonical-form enumeration: <= 10 points 1,140 classes + 7 connected equality cases;
  11 points m <= 10: 16,287 classes (15,180 with all 11 vertices) — the paper's count; 11 points all m: 31,771 classes,
  connected-on-11 minimum phi = 3; 12 points m <= 11: 418,860 classes, minimum phi = 2; F7 control phi = -2. Logs gen7*, gen10, gen11*, gen12*.
- f7lin.py — exact rational row reduction over all 243 middle assignments: F7 impossible among 3-APs of a (4,5)-set; F7 minus any edge realisable; controls.
- sets45.py — (4,5)-sets with 20–60 elements (S_K, greedy, random subsets); h solved directly (RC2) = N - tau every time; non-(4,5) control differs.
- algfam.py — CP-SAT certificates of phi >= 0 over ALL connected sub-hypergraphs of 32 algebraic systems (maximum F7-free parts of AG(2,3),
  Fano plane, cyclic STS(13), F7-free parts of the other STS(13), 21 circulants); AG(2,3) with F7 kept gives -2 (control). algfam_run1.txt =
  a first run that allowed disconnected optima (artifacts), superseded.
- glue.py — 154,866 gluings of the proof's own gadgets onto small blocks: none negative (table in glue.txt).
