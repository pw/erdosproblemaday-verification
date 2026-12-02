Seat L (Claude Opus 5.5, claude-opus-5-5), 1 December 2026: statement-faithfulness, loophole read and numerics for submission nfa8a9. Written before the main seat's kernel build finished.

# nfa8a9: Erdős #424, the set has natural density 2/3 (Dominik-O22, commit 20da16f)

## 1. Verdict
**UNVERIFIED until the main seat's kernel build passes. Every check the kernel cannot do passed.**
- Both top statements are exactly Formal Conjectures' (FC) statement, plus a strictly stronger one.
- The definitions are FC's own, and the bridge to Korsky's set is proved.
- I found no forbidden constructs.
- My own count to 4·10^9 reproduces their 0.543.
- If `/tmp/e1201` ends with a clean build and the axiom list `propext, Classical.choice, Quot.sound`, this becomes VERIFIED.
- Build state when I last looked (09:34Z): attempts 1 and 2 were killed by the 30 GB memory cap (exit 137, 09:10Z and 09:20Z). Attempt 3 had built 9,020 of 9,110 jobs. I did not see the result.

## 2. What I checked
- **(a) FC at 9097e2f**, `FormalConjectures/ErdosProblems/424.lean` and `FormalConjecturesForMathlib/Data/Set/Density.lean`:
  - `generatedSet` is the union over `sequenceSet n`, where `sequenceSet 0 = {2,3}` and each step adds the products `xy−1` with `x ≠ y`.
  - `HasDensity S α` means `partialDensity S univ b → α`, where the partial density is `ncard(S ∩ Iio b)/ncard(Iio b)`. That is ordinary natural density.
  - `HasPosDensity S` means "there is some α > 0 with `HasDensity S α`".
  - So `erdos_424.variants.exact_density` asks only that **some positive density exists**, not that it equals 2/3. It is labelled `research open`, and still is on FC main (last edit to 424.lean: 2026-10-29). The main `erdos_424` is `research solved`, with a lower-density statement.
- **(b) The bridge.** `E424/Defs.lean` sets `def A : Set ℕ := Erdos424.generatedSet`, which is FC's set by definition. `exact_density` names `Erdos424.generatedSet.HasPosDensity` directly. `mem_A_iff` proves FC's set equals Korsky's inductive `Korsky424.Generated`, in both directions, by induction.
- **(c) Hypotheses and forbidden constructs.**
  - Both top theorems (`Main.lean` lines 276 and 306) have no hypotheses at all.
  - The repo has no `namespace Set` or `namespace Erdos424`, so nothing can shadow FC's names. It declares no `instance`.
  - I grepped `E424/` and the Korsky file for `sorry`, `admit`, `native_decide`, `axiom`, `opaque`, `implemented_by`, `@[extern`, `unsafe`, `debug.`/`skipKernelTC`, `local instance`, `macro`, `elab`, `syntax`, `run_cmd` and `#eval`. There are no hits except a harmless `attribute [local irreducible] K2 H1 xi` and the word "opaque" in a comment.
  - The only non-E424 imports are `Mathlib` and FC's `424` file.
- **(d) `fetch_korsky.sh`.**
  - It downloads `plby/lean-proofs@8822f7dd…/src/latest/ErdosProblems/Erdos424.lean` and checks a sha256. My download matches it: `6e0d8229…0637`, 6,417 lines. FC's `formal_proof` link points to the same commit.
  - The script renames the namespace `Erdos424` to `Korsky424` (there is exactly one such `namespace` line) and drops the closing alias.
  - The proof does **not** import only Korsky's top theorem. It uses internal lemmas, mainly `exists_loopSequence_count_at_scale` (the outline's "Input K": every K+1 consecutive exponents contain a good one), `loopSequenceWordFamily_data`/`_card` and `eval_generated_of_lt`. All of these are proved inside the same kernel-checked file, so this does not matter for correctness.
- **(e) The proof outline** (`docs/proof-outline.md`).
  - The strategy is coherent. If s ∈ A and s ≡ 2 mod 3, then "sy−1 missing" forces "y missing", so f(n−1) ≤ f(n/s). That turns an average identity (Lemma 18: the residue classes mod 54 cancel because r ↦ ρr−1 permutes them) into near-equality.
  - From there: almost-invariance of the missing indicator under n→n+1, 2n, 3n; a fourth-moment bootstrap to polylog local constancy; a Dirichlet-polynomial high/low band split; and Korsky's positive lower density forcing the constant to be 0.
  - Section 12 lists false steps in the text: the Lemma 35 step (1), a missing factor in Lemma 36, the constant 280 in Lemma 8, T7 without λ ≤ 1, and Lemma 26's 2η. All are said to be repaired in Lean. The outline does not overclaim, since it says so at the top. But it is **not a proof** a reader can check without the Lean.
- **(f) Numerics.**
  - Script: `scripts/a424.c`. It is a doubling-block sieve: A ∩ [L,2L) depends only on pairs a<b in A with ab ∈ [L+1, 2L], and both a and b are below L.
  - Positive control: the first 10,000 terms match the OEIS A005244 b-file exactly (a(10000) = 27,939; `logs/first10000.txt`).
  - Negative control: allowing a=b produces a different set (14,412 elements up to 30,000, against 10,769; `logs/neg.txt`).
  - Results (`logs/a424_1e9.log`, `logs/a424_4e9.log`). "Class 0" and "class 2" mean the share of each residue class mod 3 that lies in A.

    | x | \|A∩[1,x]\| | fraction | class 0 | class 2 |
    |---|---|---|---|---|
    | 10^6 | 457,597 | 0.457597 | | |
    | 10^7 | 4,952,268 | 0.495227 | | |
    | 10^8 | 51,899,126 | 0.518991 | | |
    | 10^9 | 535,276,614 | 0.535277 | | |
    | 4·10^9 | 2,171,760,021 | **0.542940** | 0.721347 | 0.907473 |

    Class 1 mod 3 has no elements. The 4·10^9 fraction matches their 0.543.
  - Their stated obstruction, checked in `scripts/obstr.c` and `logs/obstr_1e8.log`. Up to 10^8, 6,992,352 of the 33,333,333 numbers n ≡ 0 mod 3 (20.977%) have n+1 with no prime factor ≡ 2 mod 3, and **none** of them is in A. As a control, the same property in class 2 does not exclude membership: 1,193,125 of 3,666,876 such n are in A.
  - Order of magnitude (mine): the obstruction's share is about 0.90/√(log x), fitted at 10^8. It drops below 1% only when log x ≈ 8,100, i.e. x ≈ 10^3500. So numerics are consistent with 2/3 but cannot corroborate it.

## 3. Objections
- "I have not repeated these steps from a fresh checkout; the built files are the same ones, apart from one comment and one unused file." **GAP, fixable.** The submitter has not reproduced the build at the pinned commit. Our build is the only test of it.
- "The outline in `docs/proof-outline.md` is the text the Lean was written from. Its known errors are listed at its end." **GAP, for human acceptance only.** No correct human-readable proof exists; the outline has acknowledged false steps. Truth rests entirely on the 25,000 lines of Lean.
- "Integers all of whose prime factors are 1 mod 3 force a deficit of order at least (log x)^{-1/2} in the class 0 mod 3." **COSMETIC.** What is meant is n ≡ 0 mod 3 with n+1 built only from primes ≡ 1 mod 3. That is true, and I confirmed it above.
- `fetch_korsky.sh` writes to a fixed `/tmp/Erdos424.korsky.lean`. **COSMETIC.**
- The pinned commit is already superseded: 121c039 ("Independent input instead of Korsky's formalisation") and 723f972 ("Lean 4.35 modules, Mathlib only"), both 2026-11-30. **We have not refereed those.**

## 4. Novelty and world (searched 2026-12-01)
- Korsky, arXiv 2608.07910: v1 (8 Aug 2026) is the only version. It proves positive lower density only and says nothing about whether the density exists or its value.
- arXiv API queries returned nothing on this set after Korsky: Hofstadter + density, "ab-1", `abs:Hofstadter` in math.NT and math.CO, A005244, "Erdos problem 424", "smallest set" + density.
- FC issues/PRs for 424: #4553, #4577, #4589, #5383, #6075, #6076 and #2918 are all about the lower-density reading or linking Korsky. No exact-density work. `exact_density` is still open on main.
- GitHub has only positive-lower-density work besides this repo: S-Vaisanen/erdos-424-lean (July 2026, Lean 4.19) and a vibemathing candidate repo.
- DataCite and MathOverflow: nothing.
- Not checked: Tao's blog, the Palomar registry, and OEIS A005244's comments (the text endpoint returned 403).
- Credit:
  - Not theirs: positive lower density and the affine-word construction (Korsky), and its Lean proof (Alexeev and Codex).
  - Theirs: the existence of the density and its value 2/3, which is new as far as we found.
  - Ours: an independent count to 4·10^9 and the class-by-class confirmation of the obstruction.

## 5. Reply draft
(omitted from the public bundle: private correspondence)

## 6. Public review paragraph
The submission proves in Lean that the smallest set containing 2 and 3 and closed under (a,b) ↦ ab−1 for distinct a and b has natural density exactly 2/3. Formal Conjectures lists the existence of a positive density as open; this goes further and gives the value. We checked that the two top theorems are stated on Formal Conjectures' own definitions with no hypotheses, that the set is the catalogue's set, and that no unsafe constructs appear. The proof uses internal lemmas of Alexeev and Codex's formalisation of Korsky's positive-lower-density theorem, downloaded at the commit the catalogue links. The argument shows that "n−1 is missing from the set" almost always agrees with "n/s is missing" for many divisors s in the set. That makes the missing set almost invariant under shifts and dilations, and analytic arguments then force it to have density zero. The accompanying outline has acknowledged errors that are repaired only in the Lean, so the formal proof is the authority. An independent count reproduces the reported proportion, 0.54294 up to 4·10^9. Convergence to 2/3 is far too slow to be seen numerically, because numbers one less than a product of primes ≡ 1 mod 3 are never in the set. [Written before our kernel build; see the bundle README for the build results.]
