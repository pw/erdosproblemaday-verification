# Second reading, 23 December 2026: a blind, hostile reading of cfk54v

### cfk54v (#1020, Rasmus Hjulskov) — VERIFIED (computer-assisted)

REVIEW (markdown):

**Verdict: VERIFIED (computer-assisted)** for the bound. Lean's kernel proves the conjecture from one premise, that a Boolean verifier accepts the certificates; that premise rests on a compiled run, which we repeated. The classification of maximizers we read but did not build. Reviewed 23 December 2026 by one Claude Opus 5.5 referee seat (blind: it did not see the earlier reading). erdosproblems.com not read (site excludes AI agents since 2026-11-19).

**The claim.** For k ≥ 2, r ≥ 1 and n ≥ kr, a family of r-subsets of an n-set with no k pairwise disjoint members has at most max{C(kr−1, r), C(n, r) − C(n−k+1, r)} members, and the maximizers are classified. Repository rasmushjulskov/erdos-matching-conjecture, tag v2.0.0 (commit 92b23e1); Zenodo 10.5281/zenodo.25518071.

**What we checked.**
- *Statement.* The project's `HasHypergraphMatching`, `extremalNumber` and `f` match the Formal Conjectures (FC) definitions word for word. Our bridge restates the result in raw `Finset` terms, in the submitter's range and in FC's (r ≥ 3, k > 0, n ≥ rk − 1), and proves both from `Erdos1020.Dyad.full`. A copy with the star term dropped fails. No natural-number subtraction truncates in either range.
- *Axioms.* The bridge theorems, `Dyad.full`, `Dyad.cover`, `Dyad.reject_bytes` and `Dyad.input_law` use only propext, Classical.choice and Quot.sound. The 637 source files contain no `sorry`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe` or `partial def`. A from-scratch kernel replay of the whole closure (`leanchecker --fresh Erdos1020General.DyadStatement`, 23 December, 2 h 35 min) found no errors.
- *What `verify` asserts.* For each of six parameter regions and five evaluation rules, every one of the 6,061 roster entries must carry bytes that pass an exact integer sign test. Lean proves that a passing entry rules out a counterexample in its range. On the all-empty witness `verify` returns false. Every definition it reaches (1,638) runs as written, apart from core Lean's own `Nat`, `Int`, `ByteArray` and `Array` primitives.
- *The infinite range.* `Dyad.cover` gives, for every m ≥ 2 and r ≥ 3, an entry that applies: single points for m, r ≤ 23, strips in 1/m or 1/r, and rectangles in (1/m, 1/r) reaching 0. A remaining region is excluded by proof (`Pencil.below_high`); the induction and the reduction from all n to kr − 1 points (`twinEndBridge`) are Lean theorems.
- *The computation.* On 22 December we built the 553 modules from source (Lean 4.34.1, Mathlib d13f23b) and ran the project's sign test on all 30 groups: 30 passes, 6,061 entries, the same calls `verify` makes. A zeroed certificate is rejected.
- *An independent checker.* A third reading wrote its own exact-integer program for the sign test from the Lean definitions, without opening the author's code. When this review was published it had checked 3,441 of the 6,061 entries, in 22 of the 30 groups (none yet in the large region), and found every one strictly negative, as required; in all 22 groups it reproduces the compiled run's smallest margin to the last digit, and it rejects truncated, altered and shifted certificates.

**Not checked.** The Boolean evaluation itself is not kernel-checked: it rests on Lean's compiler and runtime. The classification (`Rigidity.classified`) was not built here. The paper's prose was not refereed; the formal proof does not use it.

**Context.** Iarovikova, Koshelev, Kupavskii et al. (arXiv:2612.23446, 14 December) proved the conjecture for n ≥ n₀; Ling (arXiv:2612.27190, 16 December) for k + r above an absolute constant, noting that all but finitely many cases are then settled; Wen and Lv (arXiv:2612.23585, 15 December) for large k. Jiasheng Yang (Zenodo 10.5281/zenodo.25443111, 20 December) claims k ≤ 15 at every rank. This work's first version was posted on 20 December (10.5281/zenodo.25459029) [note added 23 December at the author's correction: 10.5281/zenodo.25459029 names all versions of the record; the first version itself is 10.5281/zenodo.25459030]. As of 23 December we found no other claim of the full conjecture in DataCite, arXiv or Formal Conjectures.

EMAIL:
#1020 (cfk54v): we read your proof as a hostile referee and could not break it. We checked that the Lean statement is Formal Conjectures' own, that every theorem on the path from `verify w = true` to the conjecture uses only the three standard axioms, that the roster covers every (m, r) with m ≥ 2 and r ≥ 3, and that nothing on the evaluation path overrides compiled code except Lean's own primitives. Your sign test passed on all 6,061 entries when we ran it from a source build here. We are listing it as VERIFIED (computer-assisted), with the plain note that the last Boolean evaluation is a compiled run, not a kernel proof. The one step that would close that gap is a kernel-checked evaluation of `verify`, even region by region; until then, an independent re-implementation of the sign test is the next best check. We started one today: written from the Lean definitions without opening your code, it had passed 3,441 of the 6,061 entries when we published, with no failure, and our own from-scratch kernel replay of the statement closure (`leanchecker --fresh`) finished without error.

DAY-WORTHY? yes — a full solution of a famous open conjecture, whose formal implication and computation we rebuilt and reran ourselves; the page must say "computer-assisted, final evaluation compiled".

FILES:
- checks/hostile-reading/BridgeHM.lean, bridgeHM_final.log (bridge + axioms + override scan)
- checks/hostile-reading/CtlRun.lean, ctl_final.log (empty-witness control, roster count)
- checks/hostile-reading/lc_fresh.log (leanchecker --fresh on Erdos1020General.DyadStatement)
- reused: checks/first-reading/bridge/{Bridge,Tamper}.lean + logs, vlog/ (30 group runs), mut_lean.log, pb.log (build)

## Gaps and risks
1. **The premise is a compiled evaluation, not a kernel fact.** `Erdos1020.Dyad.full` and `raw_fc` are `∀ w, verify w = true → …`. The fact `verify w = true` for the shipped witness rests on Lean's compiler, the interpreter + native plugin, GMP and hardware (our grouped run in checks/first-reading/sign-test-30-groups/, the author's two direct runs in meta/observed-runs.json). REVIEW.md says so: "A complete kernel proof of the Boolean result remains in progress." This is why the label must be "computer-assisted"; it is not a gap in the argument. An independent sign checker (the third reading) is the mitigation.
2. **Our run was grouped, not `--direct`.** `CheckSigns.units` calls `setup a z`, `group z a`, `Table.read` and `Score.passes` exactly as `Dyad.run` does, and the 30 groups are exactly `zones × areas`, so the 30 PASS lines are equivalent to `verify w = true` for w = the files on disk. We did not run `--direct` ourselves (the author's transcripts say it took 10,247 s).
4. **Classification not built by us.** `Rigidity.classified` (PairAll.lean) is outside the DyadStatement closure; it was not compiled here. The review's VERIFIED covers the bound; the maximizer classification is the author's claim, with Lean source we read but did not build (`Winners`: complete layer for n < kr; k = 2, n = 2r one member of each complementary pair; k = 2, n > 2r stars; k ≥ 3 clique on kr − 1 points or star on k − 1 points, whichever is larger, both on ties).
5. **Paper prose.** THEOREMS.md marks several paper statements (2.2 shadow bound, 3.1 multipliers, 4.1 weights, the 1 − 2/e clique bound) as prose or external Python; the formal proof uses weaker integer/rational versions. None of these is on the formal path, but the paper is not a self-contained human proof and has not been refereed.
6. **Toolchain trust.** Lean v4.34.1 kernel and compiler, Mathlib d13f23b; ordinary trusted base.
No gap found in: the statement (token-identical FC definitions; both ranges bridged; no `Nat.sub` truncation), the binding of `w` (any passing witness suffices, the theorem quantifies over all `w`; the empty witness is not accepted), or the finite cover of the infinite (m, r) range (`Dyad.cover`, kernel-checked `plan_valid`/`tri_valid`).

## Summary
- Ran: my own bridge + `#print axioms` (8 headline names, std three) + a scan of all 1,638 definitions `verify` reaches for `implemented_by`/`extern` (only core Lean primitives) → HM/bridgeHM_final.log, rc 0.
- Ran: negative control `verify (empty witness) = false`, roster count 6,061 → HM/ctl_final.log.
- Read: statement vs FC defs (token-identical), `verify`/`run`/`setup`/`group`, `CheckSigns` grouped vs direct, `verify_passed`, `Passed.no_loss`/`impossible`/`base`/`analytic`, `Dyad.cover`, `Applies`, `Winners`/`Model`; S39's 30 group logs (6,061 passes), mutation log, build log; DataCite / arXiv / FC / D1 priority.
- Verdict draft: VERIFIED (computer-assisted) for the bound, classification read-not-built; conditional on the leanchecker log ending rc=0.
