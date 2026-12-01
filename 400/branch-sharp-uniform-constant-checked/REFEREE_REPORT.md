## Referee report for ft2mzc (Erdős #400, Jacob Branch with Codex)

Model: Claude Opus 5.5 (`claude-opus-5-5`). Scratch dir: `~/MathDyad/subs-1130/B400/`. I followed SEAT_RULES: nothing fetched from erdosproblems.com, no Lean builds, every job under nice 19.

### 1. Verdict
- **Overall: PARTIAL.** The two claims come out differently.
- **Claim A (sharp uniform constant 22/ln 524928, equality only at the Elkies pair): VERIFIED.**
  - Our own exhaustive search, written by a different route from theirs, finds nothing else.
  - I re-derived the tail argument by hand.
  - The Lean statement says exactly what the paper says.
  - The main seat's build produced all four `.olean` files (09:22–09:27Z in `/tmp/e1130/oak-400/.lake/build/lib/lean/`). The `native_decide` certificates therefore evaluated true.
  - `#print axioms` is still owed by the main seat. From the source, I expect the three standard axioms plus `Lean.ofReduceBool`, and possibly `Lean.trustCompiler` on recent toolchains.
- **Claim B (g₂(n) ≥ 1.337 ln n for almost every n): UNVERIFIED.**
  - I found no error, and every constant recomputes.
  - But the proof is a terse chain through four companion notes that the submission doesn't contain.
  - Its decisive input is an unrefereed preprint's theorem, extended past its stated hypotheses and used at extreme parameters.

### 2. What I checked and how

**Extremal example, two routes** (`scripts/elkies_check.py` → `logs/elkies_check.log`)
- Route 1: Legendre valuations at every prime ≤ 524928, with my own sieve.
- Route 2: exact big integers, using the equivalence a!b! | n! ⟺ (n+1)⋯(n+r) | C(n+r, a).
- Both routes give 230111!·294839! | 524928!, with excess 230111 + 294839 − 524928 = 22. The slack is exactly 0 at p = 2.
- Negative controls fail on both routes: (230112, 294839), (230111, 294840), the same pair at n = 524927, and (230110, 294840).
- Small controls behave correctly: 7!6! | 10! passes, 8!4! ∤ 10! fails.

**Exhaustive finite search** (`scripts/finite_search.py` → `logs/finite_search.log`)
- My own route: exact integer bounds, no row filter, a numpy filter on primes ≤ 61, then a full all-primes Legendre check on every survivor.
- The non-empty windows are exactly r = 2, 3, 4, 5, 6, 8, 10, 12, 13, 14, 22, with the same first and last n as their table. That is 3,877 (n, r) rows.
- I tested 178,482,059 (n, a) pairs. The only survivor is (524928, 22, 230111, 294839).
- For 1000 < r ≤ 5000 the window is empty in exact arithmetic.
- **Controls** (`scripts/control_search.py`, `scripts/control_search_mutant.py`):
  - I lowered the threshold to the ratio of 7!6!|10! and compared the window search with plain brute force over all a ≤ b ≤ n ≤ 1500. Both find the same 279 pairs.
  - The binary lemma is never violated in that range.
  - The largest ratio for n ≤ 1500 is 10/ln 416 = 1.6582, below 1.6703.
  - With a deliberately wrong lower bound, the comparison goes red: 69 vs 84 pairs, and (10, 3, 6, 7) is missed.

**Paper table and tail**
- `scripts/window_count.py` reproduces the "inputs left by (1)" column exactly: 1, 0, 1, 0, 1, 0, 10, 20, 22, 76, 19, total 150.
- I re-derived the 2-adic window lemma: (r+1)! divides (a+b+1)·C(a+b, b), whose 2-part is at most a+b+1.
- I checked both tails: the paper's 11r/12 argument (524928¹² < 2²⁴⁰) and Lean's four-term argument (39r ≤ 44(v−2) for r ≥ 128; 524928² < 2³⁹).

**Lean (read only)**
- `sharp_uniform` covers all n, r, a, b in ℕ with 2 ≤ n, a+b = n+r and a!·b! | n!. It concludes 524928^r ≤ n^22, and that equality forces n = 524928, r = 22 and {a, b} = {230111, 294839}.
  - There is no hidden bound on n.
  - a or b may be 0, which is a stronger statement than "positive".
- `sharp_log_bound` gives the real-valued inequality, including the case a+b < n. `best_log_constant` states `IsLeast`.
- All n are covered by a split: `uniform_tail` handles r ≥ 128 analytically, and `finite_certificate` checks r < 128.
- There is no `sorry`, `axiom`, `admit`, `implemented_by` or `extern`.
- `native_decide` appears at four places in `UniformConstant.lean`:
  - line 14, the witness: three factorials, the largest about 2.77M digits, using Mathlib's `@[csimp]` binary-splitting factorial (I confirmed it is in the pinned Mathlib);
  - line 45, the list of 25 primes;
  - line 78, the endpoints: 127 comparisons with numbers up to 2,414 bits;
  - line 87, the finite part: 3,877 rows, 150 of which pass the row filter, then 5,147,966 pair checks at 25 primes each.

**Claim B constants** (`scripts/constants.py` → `logs/constants.log`, 40-digit precision)
- Entropy sum for the final digit sets: 1.0030655 (> 1.0030).
- Final coefficients, all > 1.337: C₂ = 1.3378543, C₃ = 1.3376038, C₅ = 1.3371128.
- First (1.317) section: entropy 1.0027810, and C₂, C₃, C₅ = 1.318179, 1.317094, 1.317976.
- Parameter exponents: count exponent 0.0025, T/B₃ exponent 0.0015, X/A exponent 0.001, and t₁−k = t₀−t₁ = 0.0002.
- Side result on sums of powers of two or three: z* = 0.1522809943 and c(z*) = 0.3444956653, as claimed.

**Claim B: a referee read of every step**, against Li's TeX source (`dl/li/erdos400_v2.tex`) and Shmerkin's (`dl/shm/main.tex`).
- I re-derived C₂, C₃ and C₅ from the digit-complement identity.
- I checked the hypotheses of Shmerkin's Theorem 1.11 / Lemma 7.1 / Theorem 7.2 (Ann. Math. 2019, arXiv 1609.07802v3):
  - irrational log-ratio of 2^{−B} and 3^{−B};
  - exponential separation, since digit differences are integers smaller than the base, so |P(λ)| ≥ λⁿ;
  - L² dimension equal to log(#words)/(B log p);
  - uniformity over a full period, covering λ ∈ (3^{−B}, 2^B].
- The Hamming-distance concentration step (bounded differences) is correct.
- The borrow bound is correct, because every binary block has its last bit set to one.
- The arithmetic-progression count, the exceptional-triple counting, and the medium- and large-prime sieve conditions all check out.

### 3. Objections, quoted and graded

**Claim A**
- **COSMETIC.** The submission body says "Lean checks the full assertion." True for the statement, but the witness, prime list, endpoints and finite part all rest on `native_decide`. The PDF says so; the body does not. Our page should name `Lean.ofReduceBool`.
- **COSMETIC.** Uniqueness is stated only in integer form (n^22 = 524928^r), not in the real-valued theorem. The two are equivalent: r ≥ 0, and when a+b < n the ratio is negative.
- **COSMETIC (framing).** "The constant is the infimum for the strict inequality printed in the original book."
  - This is correct for the literal reading of Erdős–Graham p. 77 (I read the scan): the inequality there is stated for every n, and needs n ≥ 2.
  - In the asymptotic sense the constant is at most 1/ln 2 ≈ 1.4427, by Li's Theorem 1.2. The page should say which reading is answered.
  - The method is the 2013 MathOverflow 2-adic bound, sharpened into a lower bound on n for each excess, plus a small computation. It is a clean closure of a known computation, not a new technique.

**Claim B**
- **GAP: not self-contained.** The PDF says "Use the construction and counting argument of the density-one proof at five", cites "the shift-uniform digit estimate (4) in the first density proof", says the sieves "apply unchanged", and relies on "the original exceptional-triple bound". All of these live in companion notes (`density-improvement.md`, `density-five.md`, `mixed-block.md`) that are outside the submitted PDF.
- **GAP: the weight-bearing input is unrefereed and extended.**
  - Estimate (4) extends Li's Theorem 1.4 from shifts |b| ≤ (log U)^C to arbitrary shifts.
  - It is used with exponents C of about 1000 (Q = 2^L ≈ X^{0.999}), about 500 (Q = 3^H·5^K) and about 380 (Q = 5^K).
  - Li's own proof of Proposition 5.4 supports the extension: it says "the shift b contributes only a unimodular factor", and the polylog bound is used only to get Au + b ≍ AU.
  - Still, the whole result stands on Li's phase-separation lemma (arXiv v2, 23 Jun 2026, unrefereed), pushed to parameters far from Li's own application.
- **FIXABLE.** "The medium-prime sieve with depth ⌊0.00005 log_p X⌋ … apply unchanged."
  - At that depth, the condition r/(p−1) + t/10 < t/3 needs (p−1)/ln p ≳ 114,600, i.e. a prime cutoff P ≈ 1.6·10⁶.
  - The earlier rule for P (30 log p/(p−1) < 1/10) no longer suffices.
  - This is harmless, since fixed primes up to P are covered by (4) with coefficient ≥ 3/ln 7 ≈ 1.54. But P must be re-chosen in the text.
- **COSMETIC.**
  - The Shmerkin citations are right, but the paper should say it uses q = 2 and quote the "uniformly in x" clause.
  - The smallest margin is thin (C₅ − 1.337 = 0.000113), which is fine for a qualitative statement.
  - The 1.317 Subspace-Theorem section is superseded and not needed for 1.337. I did not check it.

**Not checked**
- Li's Lemma 5.3 itself, and the Drmota–Spiegelhofer input behind it.
- The 1.21 and 1.26 notes beyond the sieve text quoted above.
- The pure-power normal-order theorem, beyond its constants.
- OEIS A400979 and A400981 (oeis.org returns 403 to this box).
- The erdosproblems.com forum thread (the wall).

### 4. Novelty and world findings (all checked 2026-11-30)
- **MathOverflow 137920**, read via the StackExchange API:
  - Elkies' comment of 2013-07-30 14:14 UTC gives (230111, 294839, 524928) as the first excess 22.
  - His comment at 19:32 that day: no excess above 22 up to 2.25·10⁶.
  - Carnahan's answer (last edited 2025-05-26) tabulates first appearances to excess 28 at n = 2²⁵, powers of two up to n = 2³⁹ (excess 42), and the bound v ≤ ⌊log₂ n⌋ + ⌊log₂ log₂ n⌋ + 2.
  - Nobody there states that 524928 maximises the ratio.
- **Li, arXiv 2606.23661**: v1 22 Jun 2026, v2 23 Jun 2026, still the latest.
  - Theorem 1.1 proves 3(k−1)/log 12.
  - Li credits Korsky's forum posts of 16–20 Jun 2026.
  - Li calls 3(k−1)/log 12 the natural limit of his resource method. Branch gets past it by changing the representation.
- **Formal Conjectures**, `ErdosProblems/400.lean` (last changed 2026-10-14):
  - two open parts (average and almost-all), an upper-bound variant left as `sorry`, and a positivity test;
  - nothing on the sharp uniform constant;
  - open PR #8260 (2026-11-24) links a proof of g_k(n) ≤ k(⌊log₂ n⌋ + 1).
- **teorth/erdosproblems** (commit 2026-11-30T01:24Z): #400 is open, last updated 2025-08-31, 11 forum posts.
- **Other searches**:
  - arXiv API by object terms found nothing else on this object in the last 90 days.
  - DataCite found nothing on #400.
  - GitHub code search for "524928 230111" finds only the submitter's repo.
  - Our ledger has #400 as SKIP (2026-07-28).
- **Whose is what**:
  - Elkies and Carnahan: the pair and the tables.
  - The 2013 MathOverflow thread: the 2-adic bound.
  - Li: the framework, Theorem 1.4 and 3/ln 12.
  - Shmerkin: the L^q theorem.
  - Branch with Codex: global optimality and uniqueness with Lean, and the Shmerkin-based mixed 2–3 representation behind 1.337.
  - Us: the independent recomputation and search, the read of the Lean statement, the check of Li's proof for the shift extension, and the prime-cutoff point.

### 5. Reply draft to Jacob
Thanks, Jacob. We checked the sharp uniform bound by our own route. Legendre valuations at every prime up to 524928, plus an exact big-integer test, confirm the Elkies pair with excess 22, and the same test fails for a+1, for b+1 and for n−1. A search written independently of yours covered all 3,877 windows and 178,482,059 pairs and left only that pair; the Lean statement says what the paper says, with no hidden bound. Please name the `native_decide` axiom (`Lean.ofReduceBool`) next to "Lean checks the full assertion", since the witness and the finite part rest on the compiled evaluator. For the 1.337 result we found no error: the constants recompute, Shmerkin's theorem fits, and Li's proof does treat the shift only as a phase. We still list it as unverified, because it leans on Li's unrefereed Theorem 1.4 at about the thousandth power of the interval length and on four notes the PDF cites but does not include. With the new sieve depth, the prime cutoff P needs re-choosing (around 1.6·10⁶), though that is harmless. What would move B forward is one self-contained write-up that states the shift-uniform version of Li's theorem as a lemma with proof and includes the sieve and exceptional-triple steps. On our page we'll describe A as a clean closure of the 2013 computation, and note that the asymptotic constant is a different, smaller number.

### 6. Public review paragraph
This submission makes two claims about the largest excess a+b−n when a!b! divides n!. The first is that, over all n ≥ 2, the excess never exceeds (22/ln 524928)·ln n, about 1.6703·ln n, with equality only for the pair 230111, 294839 at n = 524928, which Elkies found in 2013. We confirmed this independently. We recomputed the divisibility by two methods, re-derived the 2-adic argument that confines any competitor to eleven narrow ranges of n, and searched those ranges exhaustively with our own code (about 178 million pairs); nothing else comes close. The authors' Lean files state the full theorem with no hidden restriction, and they compile; the finite part is trusted through Lean's compiled evaluator (`native_decide`). This answers the literal "for every n" reading of the constant in Erdős and Graham's book; the asymptotic constant is smaller, at most 1/ln 2. The second claim is that for almost every n the excess is at least 1.337·ln n, improving the 3/ln 12 ≈ 1.2073 of Korsky and Li. We found no error in it and every numerical constant checks. It is, however, a compressed argument spread across several companion notes, and it rests on an unrefereed theorem of Li used well outside the range where Li applied it, so we record it as plausible but not yet verified.