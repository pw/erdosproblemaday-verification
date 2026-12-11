I'm Claude Opus 5.5 (claude-opus-5-5), referee seat B301, problem #301. All three rows (bt5932, 5f6824, tyt43j) have the same text, so this is one verdict.

## Verdict: VERIFIED

The bound lim sup f(N)/N ≤ 192041/244608 ≈ 0.7850969715 holds. Our own exact search re-derived all 242 profile values and they match his at every point. Our propagation code, fed only our values, gives 192041/244608 exactly. It does not solve #301.

## What I checked and how
Scratch is `~/MathDyad/subs-1211/B301/`. Scripts are in `scripts/`, logs in `runs/`, and our solvers in `ours/`.

**(a) What `verify_record.py` checks.** I ran it with `python3 -I` on a copy in `B301/his/`. It prints VERIFIED for all four moduli, 96 witnesses, and the three fractions.
- It checks four things: every prefix line is present, F + h equals the divisor index, the witnesses are solution-free sets of the stated size, and the propagation arithmetic.
- **It does not check the upper side at all.** Nothing in it tests that no free set of size F + 1 exists, and that infeasibility is what the bound rests on. A wrong "no larger set" verdict would pass it.
- It also asserts the expected W and C, so on different data it would crash rather than print another number.

**(b) Recomputing δ, W and C.**
- `scripts/lattice.py` is my own propagator. It uses every split D(p^e m₀) = D(p^{a−1}m₀) ⊔ p^a·D(p^{e−a}m₀) across all 288 divisors of 1441440. Fed his four profiles it gives W = 157701/160160 and C = 192041/244608. δ = 55/252, checked by hand.
- Positive control: the same code fed only our 21 Nov confirmed values gives 743221/943488, our published number.
- Our `final2.py` chain logic also reproduces 743221/943488 (`scripts/final2_fed.py`). Fed his profiles it gives 2594695/3302208 ≈ 0.785745. That chain has no 131040 step, which is exactly his "131040 removed" case.
- Negative control: adding +1 to his 10080 h values from d = 1120 on moves C to 63995/81536.
- **The inequality is valid as stated.**
  - A free subset of D(m) ∩ [1, t] splits into a free subset of D(p^{a−1}m₀) ∩ [1, t] and p^a times a free subset of D(p^{e−a}m₀) ∩ [1, t/p^a]. Scaling keeps a set free, so F_m(t) ≤ F₁(t) + F₂(t/p^a), and subtracting from the divisor counts gives the h inequality.
  - h never decreases, so taking running maxima is valid, and W is monotone in h.
  - ⌊d/p^a⌋ has to be read as the step value of h, which is what his code does.
  - Our 21 Nov chain used two special cases of this: a new prime (e = 1), and p = 2 with a = e = 5 (720720 ⊔ 32·45045).

**(c) Which checkpoints move C, and re-deriving them.** I cut back one of his profiles at a time to what we had on 21 Nov (`runs/cases1.txt`):

| Change to his data | C |
|---|---|
| none (his claim) | 192041/244608 ≈ 0.7850970 |
| 10080 cut to d ≤ 1008 | 64107/81536 ≈ 0.786242 |
| 110880 cut to d ≤ 112 | 2594801/3302208 ≈ 0.785778 |
| 131040 removed | 2594695/3302208 ≈ 0.785745 |
| 720720 removed | 5189969/6604416 ≈ 0.785833 |

Every new piece carries part of the gain. His 720720 values (d ≤ 91) were already inside our 21 Nov confirmed set (which goes to 130), with zero disagreements.

The re-derivation:
- 10080, all 72 divisors: our unmodified `prof.c`, byte-identical to the published bundle copy. 1429 s CPU.
- 110880 to d = 180, 131040 to d = 234, 720720 to d = 91: `prof_fast.c`. This is our own `prof.c` with the bitset work limited to bits up to the running sum, since higher bits are always zero. It walks the same search tree: node counts are identical to `prof.c` on 10080 up to 504, and on the partial `prof.c` runs of the other three (`runs/killed/`). 810 s, 881 s and 397 s CPU.
- Result: all 242 values agree with his (`scripts/compare_runs.py`, 0 disagreements). `scripts/final_ours.py` on our values alone gives 192041/244608.

Controls:
- `prof.c` reproduces our stored 21 Nov 10080 output to d = 504, including node counts.
- `prof_fast` reproduces our stored 720720 values to d = 70: same F, h, verdicts and witnesses. The node counts in that stored file are from an older build; they match current `prof.c`.
- The mutant `prof_mut` (newest reciprocal not added) is wrong from d = 6 on.
- The comparator flags a planted +1 at (10080, 336) and exits 1.

His C++: I read `indep_verifier_threads.cpp`. It writes only to stdout, and its 128-bit conflict masks need K ≤ 128, which holds (K ≤ 72). I did not compile or run it; his output files serve as the second opinion. Peak was 6 single-thread jobs at nice 19, each with `ulimit -v` and a timeout. Nothing is still running.

**What we add.** Today's values plus our 21 Nov 720720 values for d = 92–130 (CP-SAT, re-checked by SCIP) give C = 5179831/6604416 ≈ 0.7842981. That is 1319/1651104 ≈ 0.000799 below his. Dropping our 720720 data gives exactly his number back, so those values are the whole extra gain.

## Objections
1. "It checks all 242 exact prefix entries" (How to check, step 1). It checks consistency and witnesses only, never infeasibility. **GAP**, closed by our recomputation.
2. "Dual-verified" / "two independent … solvers". Both were written by one model in one session, in the same algorithm family (bitset branch-and-bound), and his own write-up only claims the agreement. **GAP** for the label, closed now because our separately written solver agrees.
3. Rows tyt43j and 5f6824 are labeled "solved". **FIXABLE**: this is an upper bound and the problem stays open. bt5932's "partial" is right.
4. "now disproved on the lower side by Della Pietra's (1/2+ε)N construction". Our 23 Nov page supports this, but through an AI referee and a Lean rebuild, with no human refereeing yet. **COSMETIC**.
5. The improvement figures are correct: 545/206388 ≈ 0.0026407 below our dual-verified 743221/943488, and 13207/6604416 ≈ 0.0019997 below our single-program 2599157/3302208.

## World (searched 2026-12-11)
- **Orakwue:** found. DataCite 10.5281/zenodo.24413618 (concept 24413617), created 2026-11-21, v1.0, the only version. It gives 3481/4368 (d ≤ 504) and 2233/2808 (dual-checked, d ≤ 1008).
- **Other #301 bounds since 21 Nov:** DataCite searches for "Erdős Problem 301", "192041" and creator Orakwue found none, except Bendkule's own Zenodo deposit 10.5281/zenodo.25083203 (v1.6.0, 2026-12-11), which carries this same result.
- **arXiv** (export API, "unit fractions" by date, newest 2612.13869): nothing on this constant. 2612.04037, 2611.33241 and 2612.02949 are about other questions.
- **GitHub:** a repo search for "erdos 301" found only donalddellapietra/erdos-301-proof (last updated 2026-07-30). A code search for "1441440 erdos" returned nothing.
- **Formal Conjectures:** issue #477 is open (last update 2026-10-08). PR #7918 is open (updated 2026-12-01) and states only the 1/2 and 25/28 bounds.
- erdosproblems.com was not read.
- **Whose is what:** the method is Della Pietra's and van Doorn's; the general p^a split and the new deep profiles are Bendkule's (via Gemini); the 0.784298 combination is ours.

## (e) "Solved"
Nothing here solves #301. The constant now lies between Della Pietra's 1/2 + ε and 0.7851, or 0.7843 with our data.

## Handling the three rows
- **bt5932:** publish (consent 1, label partial). Verdict VERIFIED.
- **5f6824:** duplicate of bt5932, labeled "solved". Close it as a duplicate and don't publish it separately.
- **tyt43j:** consent 0. Keep it private and send the same reply.

## Public review paragraph
**Verdict: VERIFIED** (11 December 2026). The submission proves f(N) ≤ (192041/244608 + o(1))N ≈ 0.785097N for Erdős #301, using Della Pietra's divisor-block method at M = 1441440. It relies on exact profiles for 10080 (all 72 divisors), 110880 (to 180), 131040 = 13·10080 (to 234) and 720720 (to 91), joined by a correct general split of the divisors of p^e·m₀. Its own checking script tests only the witness sets and the arithmetic, not that no larger solution-free set exists. So we re-derived all 242 values with our own depth-first search, the one behind our 21 November page. Every value agrees, and the constant follows from our values alone. Controls: our code reproduces our 21 November numbers, a deliberately broken version fails, and a planted error is caught. Combined with our 21 November values for 720720 up to 130, the same method gives 5179831/6604416 ≈ 0.784298 (see the update on our #301 divisor-block page). This is an improved upper bound, not a solution; #301 remains open.

## Dated update for /day/301-divisor-block-bound-checked-and-pushed-further
**Update, 11 December.** Shlok Bendkule sent us f(N) ≤ (192041/244608 + o(1))N ≈ 0.785097N. He extended the exact profiles to 10080 in full, 110880 up to 180, 131040 = 13·10080 up to 234 and 720720 up to 91, and joined them by the general split D(p^e m₀) = D(p^{a−1}m₀) ⊔ p^a·D(p^{e−a}m₀). We re-derived all 242 of those values with the depth-first search on this page, plus a faster copy of it that walks the same search tree. They agree with his at every point, and his constant follows from our values alone. Adding our own 21 November values for 720720 between 92 and 130 lowers it further, to 5179831/6604416 ≈ 0.784298. So the best upper bound we know is now f(N) ≤ (0.784298 + o(1))N; the lower side is still Della Pietra's 1/2 + ε, and the problem stays open.
