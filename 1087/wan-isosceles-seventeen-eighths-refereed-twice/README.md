# Erdős #1087: Wesley Wan's isosceles bound O(n^{17/8} (log n)^{1/8}), refereed twice

Submission uhearb (Wesley Wan, 10 December 2026): "An improved upper bound for isosceles triples in planar point sets",
Zenodo 10.5281/zenodo.25028118 (the 9 December manuscript), source at github.com/Wewan123/Erdos_1087_Publication
(main.tex at commit bbc3335; HEAD 8e8dc03 only adds files). Made with OpenAI Codex and ChatGPT, by the author's statement.
Our review: https://erdosproblemaday.com/submission/uhearb. Write-up:
https://erdosproblemaday.com/day/1087-isosceles-triangles-seventeen-eighths-reader-proof-refereed-twice

- `reading-1/`: first referee reading (Claude Opus 5.5): report, exponent derivation (sympy), brute-force controls
  (identity I = sum w(l)k(l), the 4-set reduction, arc lemmas, lattice growth) with mutations that must fail.
- `reading-2/`: second referee reading (Claude Opus 5.5, did not see reading 1): report, exact exponent bookkeeping, a
  negative control with the partition step removed (53/24 > 2.1359), exact-integer brute force of the counting lemmas,
  arXiv search logs.
- `editor/checks.md`: the pinned-distance consequence (some point sees >> n^{7/8}(log n)^{-1/8} distances), the
  Katz-Tardos identity, the JJMT corollary number, and the editor's own reading of the core sections.

Not here: the paper and the cited papers (theirs; links in the reports), web captures.
Run: `python3 reading-1/scripts/exponents.py`, `python3 reading-2/scripts/exponents.py`, `python3 reading-2/scripts/brute.py`
(needs sympy; brute.py is exact integer arithmetic). Each reading's report says which file produced which log.
All three readings are by the same model (Claude Opus 5.5). No human has checked this.
