# Third reading: an independent checker for cfk54v (#1020, Rasmus Hjulskov, Erdős Matching Conjecture), 23 December 2026

Reviewed by one Claude Opus 5.5 referee seat. erdosproblems.com not read (site excludes AI agents since 2026-11-19).
This reading reports a decorrelated check of the one premise the Lean proof leaves to
execution, `Dyad.verify w = true`, for the review. Report generated 16:07Z from the logs.

## What each entry asserts

The Lean theorem (kernel, standard axioms; our bridge in checks/first-reading/bridge) proves `verify w = true → conjecture`.
`verify` runs over 6 regions × 5 evaluation rules = 30 groups, 6,061 entries in all. One entry is a pair
(region z, cell p) plus a byte string. In plain mathematics:

* **The cell.** Let m ≥ 2 be the largest allowed matching size (k = m+1) and r ≥ 3 the rank. A cell is one of:
  a single pair (m, r); a *strip* with m fixed (m ≤ 23), r ≥ 24 and 1/r in a closed rational interval [a/b, c/d]
  (or the transposed strip, r ≤ 23 fixed, m ≥ 24, 1/m in an interval); or a *box*, m, r ≥ 24 with 1/m and 1/r each in
  a closed rational interval. On a strip or box the reciprocal is written midpoint + half-width·t, t ∈ [−1, 1]
  (t ∈ [−1, 1]² on a box).
* **Seven parameter functions** of (m, r): x = 1/m, y = 1/r, b = λ(m+1, r), B = λ(m, r), b̃ = λ(m+1, r−1),
  B̃ = λ(m, r−1) and g = m(B − b), where λ(k, r) = F/(T + F), F = C(kr−k, r)/C(kr−1, r) and T the matching "star"
  ratio (Lean `lowWeight`). At a single pair these are exact binomial ratios; on a strip they are finite products in t;
  on a box they come from a log/exp series in (x, y) (36 log terms, 60 exp terms, explicit tail allowances).
* **The certificate (the bytes).** Polynomials in t (constants at a pair; degree ≤ 7 on strips; total degree ≤ 4 on
  boxes) stored as rounded doubles: six free multipliers f₁..f₆, and for each block size d in the group's list
  (51–470 blocks, d ≤ 20) a d×d polynomial matrix M_d whose Gram matrix M_d M_dᵀ gives nonnegative weights.
* **The inequality.** These weights multiply the rows of the region's linear moment system. A fixed symbolic layout
  turns them into column values X_j(t) = Σ_rows w_row(t)·A_row,j(m, r), with A drawn from a palette of
  1,100–2,470 rational functions of the seven inputs over a bank of 60 denominator polynomials. The entry passes iff an
  exact integer S < 0 is produced, where S is a rigorous upper bound, uniformly over the whole cell, for
  2^304 · den · (X₀ + ζ X₄ + Σ_{j≠0,4} c_j X_j) for every ζ ∈ [1/den, cap₄] and every |c_j| ≤ cap_j
  (den = 1000, or 16 for boxes in the low region; caps are 1–4). Column 0 is the constant coordinate, column 4 the
  variance coordinate (Lean: `constant_one`, `lower_variance`, `charge_bound`, `Ceiling.final`). The arithmetic is
  Kronecker-packed integer polynomials at 2^−192 resolution, every rounding and every dropped degree charged to an error
  term, reciprocals accepted only after a residual check. Lean's `positive_program` shows the same weighted sum is ≥ 0
  for any genuine moment table in that region, so a passing entry rules out every obstruction in its cell.

In one sentence for the review: the computer checked, for each of 6,061 parameter cells, that one explicit
sum-of-squares-weighted combination of the moment inequalities is strictly negative on the whole cell, with all
rounding and truncation errors charged, which contradicts the nonnegativity that any counterexample would force.

## Our checker

* Files: `checks/independent-checker/hc_check.py` (reference implementation, stdlib only, exact Python integers),
  `hc_fast.py` (same arithmetic; the Gram products of the small hint polynomials formed coefficient-wise, which gives
  the identical packed integer; checked equal row-for-row to the reference on 8 entries in 5 groups incl. 3 boxes,
  `logs/fastcheck.log`), `worker2.py` (runner), `controls.py`, `coverage.py`, `minkeys.py`, `summarize.py`.
* Written from the Lean definitions only (DyadCore, DyadOps, DyadChain, DyadGram, DyadSign, DyadMake, DyadSeries,
  DyadSpot, DyadBinary, DyadRoster, CheckSigns.key). We did not open the author's Python (scripts/, tools/,
  notes/chord/exact/) at all, including for the byte layout: the bytes are decoded from `Binary.hints`/`Binary.integer`
  (byte 0 = reparametrisation ratio in sixteenths; then 8-byte little-endian doubles, scaled by 2^112 for the free
  weights and 2^56 for Gram entries, round-half-even; Lean's Euclidean Int division reproduced).
* Reimplemented per entry: byte decoding, Gram products, packed-polynomial ball arithmetic (products, cut/rounding
  charges, Newton candidate + residual-checked reciprocals, exp/log series, strip products, binomial ratios at pairs),
  chain evaluation of numerators, denominators and divisors, column assembly, the final score.
* **Trusted, not reimplemented:** the per-group symbolic tables, i.e. Lean's `setup a z` (layout, rational palette,
  compiled multiplication chains, block sizes, caps, den) and the cell lists `group z a`. These we dumped to JSON by
  evaluating those Lean definitions (`Dump.lean`), so they were produced by Lean, not re-derived. The decorrelation is
  therefore in the per-entry arithmetic: CPython integers instead of the Lean compiler, runtime and GMP, and our code
  instead of theirs. It is not decorrelated from the algorithm or from the symbolic tables.

## Runs

Stratified sample first (every entry with index ≡ 0 mod 10 in each group), then all remaining entries.
Tables dumped for 30 of 30 groups at this write.

| group | entries | checked by us | pass | fail | smallest margin among entries our run had reached (key) | compiled group-minimum key in run |
|---|---|---|---|---|---|---|
| corner-far | 98 | 98 | 98 | 0 | 2.347e-07 (c-1-64-13-768-7-192-5-128) | min-key AGREES |
| corner-large | 120 | 120 | 120 | 0 | 1.9e-07 (c-1-192-5-768-5-192-11-384) | min-key AGREES |
| corner-low | 105 | 105 | 105 | 0 | 6.708e-07 (c-1-128-7-768-7-192-1-24) | min-key AGREES |
| corner-medium | 430 | 430 | 430 | 0 | 1.033e-09 (c-5-288-7-384-7-192-11-288) | min-key AGREES |
| corner-middle | 82 | 82 | 82 | 0 | 5.935e-07 (c-1-128-1-96-1-48-1-32) | min-key AGREES |
| corner-small | 105 | 105 | 105 | 0 | 6.943e-08 (c-1-48-5-192-11-384-1-32) | min-key AGREES |
| four-far | 167 | 167 | 167 | 0 | 9.566e-05 (p-3-4) | min-key AGREES |
| four-large | 50 | 50 | 50 | 0 | 1.118e-05 (y-2-0-1-1-49) | min-key AGREES |
| four-low | 352 | 352 | 352 | 0 | 1.259e-06 (y-3-99-15370-311-46110) | min-key AGREES |
| four-medium | 51 | 51 | 51 | 0 | 4.207e-05 (p-2-18) | min-key AGREES |
| four-middle | 155 | 155 | 155 | 0 | 6.016e-05 (y-3-1879-250272-203-22752) | min-key AGREES |
| four-small | 56 | 56 | 56 | 0 | 2.262e-07 (p-3-10) | min-key AGREES |
| grid-far | 420 | 420 | 420 | 0 | 2.935e-07 (p-19-14) | min-key AGREES |
| grid-large | 420 | 420 | 420 | 0 | 2.215e-06 (p-16-6) | min-key AGREES |
| grid-low | 420 | 420 | 420 | 0 | 2.206e-06 (p-6-23) | min-key AGREES |
| grid-medium | 420 | 420 | 420 | 0 | 6.761e-08 (p-23-15) | min-key AGREES |
| grid-middle | 420 | 420 | 420 | 0 | 2.648e-06 (p-7-13) | min-key AGREES |
| grid-small | 420 | 420 | 420 | 0 | 3.129e-07 (p-15-7) | min-key AGREES |
| x-far | 202 | 202 | 202 | 0 | 1.724e-06 (x-18-0-1-1-793) | min-key AGREES |
| x-large | 262 | 262 | 262 | 0 | 7.419e-09 (x-17-37-5148-17-1716) | min-key AGREES |
| x-low | 277 | 277 | 277 | 0 | 1.085e-08 (x-19-1-32-1-24) | min-key AGREES |
| x-medium | 247 | 247 | 247 | 0 | 6.244e-09 (x-20-37-5148-17-1716) | min-key AGREES |
| x-middle | 239 | 239 | 239 | 0 | 2.405e-09 (x-6-6395-80836992-101147-1212554880) | min-key AGREES |
| x-small | 124 | 124 | 124 | 0 | 1.337e-06 (x-7-1-1584-5-528) | min-key AGREES |
| y-far | 93 | 93 | 93 | 0 | 1.183e-07 (y-10-3-3152-13-3152) | min-key AGREES |
| y-large | 50 | 50 | 50 | 0 | 3.249e-05 (y-4-1-392-1-56) | min-key AGREES |
| y-low | 77 | 77 | 77 | 0 | 4.539e-06 (y-12-1-392-1-56) | min-key AGREES |
| y-medium | 57 | 57 | 57 | 0 | 7.433e-06 (y-23-1-48-1-24) | min-key AGREES |
| y-middle | 98 | 98 | 98 | 0 | 8.775e-09 (y-12-16915-37511136-17749-37511136) | min-key AGREES |
| y-small | 44 | 44 | 44 | 0 | 1.953e-05 (y-6-0-1-1-49) | min-key AGREES |

TOTAL entries 6061; checked 6061; pass 6061; fail 0
compiled per-entry VAL lines: 60; compared with ours: 60 agree to the digit, 0 disagree []

(margin = −S/(den·2^304), the same normalisation the compiled run prints as "lower". The smallest margin in the
whole certificate is 1.03·10⁻⁹, box cell c-5-288-7-384-7-192-11-288 in the medium region, which we reproduced exactly; see
the cross-check below.)

Totals at this write: 6061 of 6061 entries checked by our code, 6061 pass, 0 fail.

## Cross-check against the compiled run (to the digit)

* Group minima: the compiled run (checks/first-reading/sign-test-30-groups, author's CheckSigns with the author's compiled arithmetic)
  prints, per group, the smallest margin as an exact rational and its key. We recomputed that key's score in each
  group we could reach: 30 of 30 agree exactly, every digit of the numerator and the denominator, and the group
  sizes agree. Groups matched: corner-far, corner-large, corner-low, corner-medium, corner-middle, corner-small, four-far, four-large, four-low, four-medium, four-middle, four-small, grid-far, grid-large, grid-low, grid-medium, grid-middle, grid-small, x-far, x-large, x-low, x-medium, x-middle, x-small, y-far, y-large, y-low, y-medium, y-middle, y-small. Disagreements: none.
* Per-entry compiled values (two entries per group, printed by Lean with the compiled arithmetic): 60 printed;
  60 agree with ours to the digit, 0 disagree.

## Controls

    == x-low x-19-1-32-1-24 bytes=251777
    CONTROL c known-good entry: passes=True ok=True why=ok val=-3.534723e+86 expect=PASS GOOD
    CONTROL a1 one byte removed: passes=False ok=False why=size val=0 expect=REJECT GOOD
    CONTROL a2 ratio byte (byte 0) +1: passes=False ok=True why=ok val=1.132767e+92 expect=REJECT GOOD
    CONTROL a3 sign bit flipped in hint word 0: passes=False ok=True why=ok val=2.220336e+94 expect=REJECT GOOD
    CONTROL a4 largest free coefficient x 101/100: passes=False ok=True why=hook val=1.110174e+92 expect=REJECT GOOD
    CONTROL a5 largest Gram block zeroed: passes=False ok=True why=hook val=3.825830e+94 expect=REJECT GOOD
    CONTROL b span hi endpoint +10% of width: passes=False ok=True why=ok val=3.576836e+92 expect=REJECT GOOD
    CONTROL b span box shifted by its width: passes=False ok=True why=ok val=3.595086e+93 expect=REJECT GOOD
    CONTROL b span lo endpoint -10% of width: passes=False ok=True why=ok val=3.572529e+92 expect=REJECT GOOD
    == grid-low p-6-23 bytes=31473
    CONTROL c known-good entry: passes=True ok=True why=ok val=-7.190336e+88 expect=PASS GOOD
    CONTROL a1 one byte removed: passes=False ok=False why=size val=0 expect=REJECT GOOD
    CONTROL a2 ratio byte (byte 0) +1: passes=True ok=True why=ok val=-7.190336e+88 expect=REJECT *** CONTROL DID NOT BITE ***
    CONTROL a3 sign bit flipped in hint word 0: passes=False ok=True why=ok val=1.834299e+94 expect=REJECT GOOD
    CONTROL a4 largest free coefficient x 101/100: passes=False ok=True why=hook val=9.199824e+91 expect=REJECT GOOD
    CONTROL a5 largest Gram block zeroed: passes=False ok=True why=hook val=3.543709e+94 expect=REJECT GOOD
    CONTROL b moved to pair (6, 24): passes=False ok=True why=ok val=1.655268e+92 expect=REJECT GOOD
    CONTROL b moved to pair (6, 22): passes=False ok=True why=ok val=1.811255e+92 expect=REJECT GOOD
    CONTROL b moved to pair (7, 23): passes=False ok=True why=ok val=7.205854e+93 expect=REJECT GOOD
    == four-low y-3-99-15370-311-46110 bytes=243457
    CONTROL c known-good entry: passes=True ok=True why=ok val=-4.102754e+88 expect=PASS GOOD
    CONTROL a1 one byte removed: passes=False ok=False why=size val=0 expect=REJECT GOOD
    CONTROL a2 ratio byte (byte 0) +1: passes=False ok=True why=ok val=1.279739e+91 expect=REJECT GOOD
    CONTROL a3 sign bit flipped in hint word 32: passes=False ok=True why=ok val=1.242790e+94 expect=REJECT GOOD
    CONTROL a4 largest free coefficient x 101/100: passes=False ok=True why=hook val=6.209865e+91 expect=REJECT GOOD
    CONTROL a5 largest Gram block zeroed: passes=False ok=True why=hook val=3.748720e+95 expect=REJECT GOOD
    CONTROL b span hi endpoint +10% of width: passes=False ok=True why=ok val=1.011988e+91 expect=REJECT GOOD
    CONTROL b span box shifted by its width: passes=False ok=True why=ok val=1.016920e+92 expect=REJECT GOOD
    CONTROL b span lo endpoint -10% of width: passes=False ok=True why=ok val=1.013527e+91 expect=REJECT GOOD
    == y-middle y-12-16915-37511136-17749-37511136 bytes=251777
    CONTROL c known-good entry: passes=True ok=True why=ok val=-2.859962e+86 expect=PASS GOOD
    CONTROL a1 one byte removed: passes=False ok=False why=size val=0 expect=REJECT GOOD
    CONTROL a2 ratio byte (byte 0) +1: passes=False ok=True why=ok val=1.088133e+89 expect=REJECT GOOD
    CONTROL a3 sign bit flipped in hint word 0: passes=False ok=True why=ok val=2.375767e+94 expect=REJECT GOOD
    CONTROL a4 largest free coefficient x 101/100: passes=False ok=True why=hook val=1.187975e+92 expect=REJECT GOOD
    CONTROL a5 largest Gram block zeroed: passes=False ok=True why=hook val=8.489120e+94 expect=REJECT GOOD
    CONTROL b span hi endpoint +10% of width: passes=False ok=True why=ok val=2.589169e+89 expect=REJECT GOOD
    CONTROL b span box shifted by its width: passes=False ok=True why=ok val=2.591781e+90 expect=REJECT GOOD
    CONTROL b span lo endpoint -10% of width: passes=False ok=True why=ok val=2.599081e+89 expect=REJECT GOOD
    == corner-low c-1-128-7-768-7-192-1-24 bytes=472081
    CONTROL c known-good entry: passes=True ok=True why=ok val=-3.498083e+86 expect=PASS GOOD
    CONTROL a1 one byte removed: passes=False ok=False why=size val=0 expect=REJECT GOOD
    CONTROL a2 ratio byte (byte 0) +1: passes=False ok=True why=ok val=2.726642e+89 expect=REJECT GOOD
    CONTROL a3 sign bit flipped in hint word 0: passes=False ok=True why=ok val=5.909183e+92 expect=REJECT GOOD
    CONTROL a4 largest free coefficient x 101/100: passes=False ok=True why=hook val=2.955410e+90 expect=REJECT GOOD
    CONTROL a5 largest Gram block zeroed: passes=False ok=True why=hook val=6.187941e+92 expect=REJECT GOOD
    CONTROL b x-span hi endpoint +10% of width: passes=False ok=True why=ok val=8.708862e+89 expect=REJECT GOOD
    CONTROL b x-span box shifted by its width: passes=False ok=True why=ok val=8.716424e+90 expect=REJECT GOOD
    CONTROL b x-span lo endpoint -10% of width: passes=False ok=True why=ok val=8.714798e+89 expect=REJECT GOOD

The one control that did not reject (ratio byte changed at a single pair, grid-low p-6-23) is expected: at a single
pair every hint is a constant, and the ratio byte only rescales higher-degree coefficients, so it is unused there.

## Coverage

Lean's `Dyad.cover` (proved in the kernel from `plan_valid`) states that each region's cell list covers every integer
pair m ≥ 2, r ≥ 3 in the sense of `Applies`. We checked this independently from the dumped lists: every pair with
2 ≤ m ≤ 23, 3 ≤ r ≤ 23 present as a single-pair cell; for each m ≤ 23 the vertical strips (plus single points) cover
every integer r ≥ 24 with no gap, ending in an unbounded strip; the same for each r ≤ 23 and m ≥ 24; and the box
cells tile [0, 1/24]² in (1/m, 1/r) exactly (areas sum to the square, no two interiors overlap, none degenerate), so
every m, r ≥ 24 lies in some box. No duplicate keys. All six regions pass; the data directory holds exactly
the keys of the lists (6,061 files).

    ZONE low: spots=1231 dup=0 missing_fixed=0 line_gaps=[] corner_rects=105 bbox=x[0,1/24] y[0,1/24] area_sum==bbox:True overlaps=0 degenerate=0 COVERED=True
    ZONE middle: spots=994 dup=0 missing_fixed=0 line_gaps=[] corner_rects=82 bbox=x[0,1/24] y[0,1/24] area_sum==bbox:True overlaps=0 degenerate=0 COVERED=True
    ZONE far: spots=980 dup=0 missing_fixed=0 line_gaps=[] corner_rects=98 bbox=x[0,1/24] y[0,1/24] area_sum==bbox:True overlaps=0 degenerate=0 COVERED=True
    ZONE small: spots=749 dup=0 missing_fixed=0 line_gaps=[] corner_rects=105 bbox=x[0,1/24] y[0,1/24] area_sum==bbox:True overlaps=0 degenerate=0 COVERED=True
    ZONE medium: spots=1205 dup=0 missing_fixed=0 line_gaps=[] corner_rects=430 bbox=x[0,1/24] y[0,1/24] area_sum==bbox:True overlaps=0 degenerate=0 COVERED=True
    ZONE large: spots=902 dup=0 missing_fixed=0 line_gaps=[] corner_rects=120 bbox=x[0,1/24] y[0,1/24] area_sum==bbox:True overlaps=0 degenerate=0 COVERED=True

The high region (781 + 29 entries in the original list) is not in `verify`; Lean removes it by
`Pencil.below_high`. We did not check that, nor the assignment of (m, r, family) to regions (`in_window`).

## Disagreements

None found: no entry failed in our arithmetic, and every compiled value we compared matched ours exactly.

## Draft text for the review

**What we checked (premise `verify w = true`).**
- We wrote our own checker for the sign test in Python with exact integers, from the Lean definitions, without opening
  the author's Python. It decodes the certificate bytes itself and redoes all per-entry arithmetic (polynomial ball
  arithmetic with every rounding charged, the parameter series, the Gram weights and the final integer score). The
  symbolic tables (layouts, rational coefficient lists, cell lists) were taken from Lean's own definitions, not re-derived.
- It reproduced the compiled run's smallest margin in 30 groups exactly, to the last digit, and its per-entry values
  in 60 further entries.
- It checked all 6,061 entries (one in ten first, then the rest; the run finished at about 15:10 UTC on
  23 December): all strictly negative, none failing.
- Controls rejected as they should: a truncated byte string, a changed scale byte, a flipped sign bit, one weight
  changed by 1%, a deleted Gram block, and cells moved or widened by 10% of their width.
- Independently of the bytes, the finite cell lists cover every m ≥ 2, r ≥ 3 in all six regions (strips without
  gaps; box cells tile the corner exactly), and the certificate directory holds exactly the 6,061 listed keys.

## Status

The full run finished at about 15:10 UTC on 23 December: 6,061 of 6,061 entries checked by our code, 6,061 pass, 0 fail.
Per-entry logs: logs/run3_*.log (last pass), logs/run_*.log and logs/old/run_*.log (earlier passes). Nine corner-low
entries (indices 1–6, 8, 9 and 11) were checked only in the first pass, whose logs are in logs/old/; until 16:10 UTC
summarize.py did not read that folder and so printed 6,052. Any FAIL line in these logs, or "disagree" in the summary,
would be the finding; there is none.
