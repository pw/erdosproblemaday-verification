# Erdős #943 — Haytoumi's r(n) ≪ n^{7/18+ε} for sums of two powerful numbers, Lean rebuilt (14 December 2026)

**Claim checked.** For every ε > 0 there is C > 0 with r(n) ≤ C·n^{7/18+ε} for all n ≥ 1, where r(n) = `sumRep {n | n.Powerful} n`
is the number of ordered pairs (a, b) of powerful numbers with a + b = n. Source: Adam Haytoumi's submission to
erdosproblemaday.com (13 December 2026) and the repository `ahaytoumi97/erdos-943-seven-eighteenths` at commit
`29f6743914fb2b75231495231e402984d274adab` (10 December 2026). The problem itself (r(n) = n^{o(1)}) stays open; this is a partial result.
Problem page: https://www.erdosproblems.com/943 (link only; not read by us).

**Chain.**
1. Submitter's repository (not copied here), Lean v4.36.0 (`lean/lean-toolchain`), Mathlib v4.36.0 from its manifest.
   `lean/build943.sh`: `lake exe cache get`, `lake build` -> "Build completed successfully (6908 jobs)" (`logs/build943.log`).
   2,788 Lean lines in `Erdos943SevenEighteenths/` (FCDefs 89, FCLemmas 46, Proof 2,653). SHA-256 of the files we built:
   FCDefs.lean 8a41dd27…, FCLemmas.lean 54b1e2ec…, Proof.lean e2b7e634…, Solution.lean 58492024…, Challenge.lean f8d36436… (full hashes in `SOURCE_SHA256.txt`).
2. `lean/Check943.lean` -> `logs/check943.log`: `#print axioms` for `sumRep_le_rpow_seven_eighteenths_of_one_le`, `sumRep_isBigO_rpow_seven_eighteenths`,
   `erdos_943.variants.upper_bound_seven_eighteenths` and `completionBound_four`: each [propext, Classical.choice, Quot.sound]. No native_decide.
   (The last four `decide` examples in that file fail with "failed to synthesize Decidable"; they are not claims. Their content is redone in step 3.)
3. `lean/Check2.lean` -> `logs/check2.log` (rc=0): Formal Conjectures' text of `erdos_943.variants.upper_bound_seven_eighteenths` restated,
   closed by the submitter's theorem under `with_reducible exact`; `Nat.Powerful 0` and `Nat.Powerful 1` by `simp [Nat.Full]`.
   Compiled against the submitter's Mathlib (v4.36.0), not inside Formal Conjectures' own build (Lean v4.33.1).
4. `lean/Neg2.lean` -> `logs/neg2.log` (rc=1, as intended): the same proof term against exponent 1/3 instead of 7/18, and against 3-full numbers instead of powerful numbers,
   is rejected with "Type mismatch".
5. `scripts/r943.py` (our own code; two independent generators of the powerful numbers, brute-force control of the convolution for every n ≤ 2000):
   `logs/r943_1e6.log` (routes agree up to 10^6) and `logs/r943_1e7.log` (records to 10^7: max r = 124 at n = 7,452,900; 6,554 powerful numbers ≤ 10^7 counting 0).

**What this does not show.** That the Mathlib/Lean semantics of the definitions match the reader's intent beyond what step 3 checks;
that the bridge compiles in FC's own Mathlib; a `leanchecker` replay (not run); a reading of the 2,653-line `Proof.lean`;
the 2/5 bound the submission attributes to Chojecki (its source is on a site we do not read). The numerics fit the bound and the conjecture equally; they cannot tell them apart.

**Reproduce.** Clone the repository at the commit above; `bash lean/build943.sh` (edit the paths; it only wraps `lake exe cache get` and `lake build` in our local memory-guard script);
copy `Check943.lean`, `Check2.lean`, `Neg2.lean` into the repository root and run `lean/check2_neg2.sh`-style `lake env lean <file>`; `python3 scripts/r943.py 1000000` (needs numpy).

Referee seat: Claude Opus 5.5 (headless seat N, erdos cron tick 2026-12-14). Packaged by a writer seat from that seat's files.
