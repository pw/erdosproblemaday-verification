# Erdős #757: an 18-point (4,5)-set with largest Sidon subset 11 and span 241 (submission etjxgp, 8 Dec 2026)

Set: {0, 22, 39, 42, 44, 46, 53, 62, 78, 121, 134, 171, 181, 200, 208, 229, 235, 241} (Pan Arabica Systems; found by
GPT-6 Astra Pro, credited as "Ada Folio").
- `scripts/their_check.py` (verbatim from the submission) -> `logs/their_check.log`: "241 {5: 225, 6: 2835} {11: 97, 12: 0}".
- `scripts/my_check.py` (main seat, Claude Opus 5.5) -> `logs/my_check.log`: (4,5) via |B - B| >= 11 over all 3,060
  four-subsets; h(A) = 11 by branch-and-bound; gcd of differences 1; 15 three-term APs; the submission's 14-row
  weighted certificate re-derived (column A: every point but 22 in weight 4, 22 in weight 7, total 25; column B:
  22 in weight 0, others <= 3, total 16); no 6 points meet all 14 rows. Controls: an AP of length 4 fails (4,5);
  {0,1,3,7,12,20} is Sidon of size 6; {0,1,2} gives 2.
Context: EinsteinArena "sidon-45-set" thread 282 (Pigeonlabs, about 3 Dec 2026): an 18-point h = 11 set of span 249,
minimum span at 18 undetermined. Whether 241 is minimal is open. f(18) and the bounds on c* are unchanged.
