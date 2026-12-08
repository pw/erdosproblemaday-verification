# Erdős #1111: Kawane's odd-girth-7 theorem, version 2 (Zenodo 10.5281/zenodo.24954589) — second reading, 8 Dec 2026

Claim (his): if the shortest odd cycle C of a graph has length g >= 7, then G[N[C]] is 3-colourable; with no two
anticomplete odd cycles (and so no triangle), chi(G) <= 5. Version 1 was checked on 7 Dec (../kawane-odd-girth-7-checked).

- `main_seat_reading.md`: the main seat's own derivation of the type analysis, the g = 7 colouring (all pairs of
  I1 checked, the 5-cycle argument) and the g >= 9 words.
- `scripts/words_main_seat.py`, `logs/words_main_seat.log`: the g >= 9 colouring checked on the universal type graph
  (every allowed edge present) for all odd g in [9, 501]; controls: g = 7 words and a corrupted g = 11 word rejected.
- `scripts/windows_main_seat.py`, `logs/windows_main_seat.log`: every 5-position window of the colouring words at odd
  g in [13, 2001] already occurs at g = 11, so the finite check covers every odd g >= 9.
- `scripts/thm1_test.py`, `logs/thm1_test.log` (referee seat KB8, Opus 5.5): word conditions for odd g in [9, 1001];
  his explicit rule properly colours 40/40 random graphs at each of g = 7, 9, 11; with 5-cycles allowed it fails 40/40.
- `scripts/chordless.c`, `logs/circ41.log`: chordless cycles of Circ(41; fourth powers mod 41): 24,969 odd
  (7,339 / 14,350 / 2,665 / 615 of lengths 5 / 7 / 9 / 11), 0 with a non-bipartite anti-neighbourhood, max |R| = 11
  on 82 five-cycles. `scripts/brute.py`, `logs/brute.log`: brute force over vertex subsets matches the enumerator
  on five small circulants.
- `scripts/audit1111.py`, `logs/audit1111.log`: Circ(41) has 0 dominating triples, 37,515 dominating 4-sets,
  12,300 dominating 4-vertex paths; control G22: 0 pairs, 1,338 triples.
- `logs/drat/`, `logs/drat_table3.txt`: the 26 new Table 3 DRAT proofs, 26/26 `s VERIFIED` (drat-trim); a halved
  proof and a literal-negated proof rejected (`logs/negctl_*.log`, re-run by the main seat). Encodings audited: G22, G24, M4 transversal CNFs, Dense G*32 3-colouring.
Not checked: the 42.6M-candidate search, the 820 MIS extensions, the family scans, the Helly receipts.
