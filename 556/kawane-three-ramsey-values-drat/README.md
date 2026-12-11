# Erdős #556: R(C4, C6, K4−e) = 14, replayed (11 December 2026)

Reid Ryo Kawane's submission kv2a92 gives exact values of eight three-colour Ramsey numbers. Version 2 shipped full CNF formulas and DRAT proofs for three of them. We replayed R(C4, C5, K4−e) ≤ 15 on 8 December and R(C4, C6, C9) ≤ 13 on 9 December (scripts `audit_1209/`). On 9 December he sent a trimmed binary DRAT for the third, R(C4, C6, K4−e) ≤ 14 (Zenodo, "Erdos 556 Binary DRAT v3"). This bundle is the replay of that one.

## The formula (`audit14.py`, log `logs/audit14_v2cnf.log`)
CNF sha256 c01b122a… (6,628 variables, 71,327 clauses), the same file as in version 2, matching his SHA256SUMS.
- (a) The clause multiset equals his builder `build_unrestricted_cnf(14, ['C4','C6','K4e'])`, whose lex-leader symmetry breaking we proved sound on 8 December.
- (b) Our own enumeration of every C4 in colour 0 and every K4−e in colour 2 (9,009 clauses): none is missing.
- (c) Each of the 180,180 six-cycles of K14, coloured 1, is refuted by unit propagation in the formula; controls (a C5, a path P6, and a C4 in colour 1) are not refuted.
- (d) Nothing is over-constrained: the 60,030 non-symmetry clauses are 3,003 C4 clauses, 6,006 K4−e clauses, 5,976 definitions of path helpers and 45,045 pair clauses, and every pair clause closes a genuine six-cycle.

## The proof
- `logs/drat_k14.log`: drat-trim (binary mode, backward checking) on the 554,806,010-byte proof (sha256 0ffc1445…, matching his SHA256SUMS): **s VERIFIED** in 595 s, 8,264,099 of 8,313,762 lemmas in core, 346,999,044 resolution steps, 0 RAT lemmas. drat-trim also wrote an LRAT proof (3.1 GB, not kept).
- `logs/cake_k14.log`: cake_lpr, the CakeML-verified LRAT checker, on that LRAT: **s VERIFIED UNSAT** in 76 s.
- `logs/cake_k14_negctl.log`: negative control. The same LRAT with one hint removed from the final empty-clause step is rejected ("Checking failed at line 12339758"). cake_lpr exits 0 either way, so we read its output.

With the K13 colouring (verified 7 December), R(C4, C6, K4−e) = 14. Three of his eight values are now verified by us: R(C4, C5, K4−e) = 15, R(C4, C6, C9) = 13 and R(C4, C6, K4−e) = 14. The other five upper bounds are solver observations without certificates.
