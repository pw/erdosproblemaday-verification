# W573 world check: Erdős #573, claimed disproof of ex(n,{C3,C4}) ~ (n/2)^{3/2}

Model: Claude Sonnet 5.5. Date of check: 2026-12-09 ~09:15Z. About 37 tool calls. I never touched erdosproblems.com. Where a source quotes it (the Justin Sun Prize catalog, the isitsolved search index), I only read the quote. I did not run any new compute. The only recomputation is exact rational arithmetic on the published constants.

## Summary

- **The construction is public, not refereed, and not on arXiv.** The mathematics is in one Hexagon preprint, v1 only, dated 2026-11-20. The Hexagon page itself says "Primarily AI-generated text … None of this contribution has been checked and understood by any human."
- **Two Lean formalizations exist.** One is in the authors' repo (checked by the isitsolved Lean service), the other a separate clean-room one registered at Palomar. This note did not rebuild either; the Lean Palomar entry and the isitsolved receipt are the only external evidence I read.
- **Formal Conjectures is not yet updated.** PR #8877 would mark `erdos_573` as `research solved` with the statement negated. It is open and approved by a collaborator (Paul-Lez) at 2026-12-09 03:04Z. On `main`, line 64 is still `@[category research open, question, AMS 5]`.
- **teorth/erdosproblems still says `open`.** The entry (last update 2025-08-31) shows `open`. The last commit I could see on `problems.yaml` was 2026-12-09 03:33Z.
- **A new improvement appeared.** Lee Marshall (Zenodo, 2026-12-09 02:11Z) raises the constant from 1.0000452 to 1.0000968, using J={1..11} in the same construction.
- **Constants recomputed.** The exact squared ratio 1471470125000/1471337070937 reproduces exactly: 8·428875² − 659·1307³ = 133054063 > 0.

## Dated timeline

| Date (UTC) | Event | URL |
|---|---|---|
| 1971 / 1975 | Erdős poses the problem. FC reference list (stale local FC copy, which cites erdosproblems.com): [Er71] Some unsolved problems in graph theory and combinatorial analysis, Oxford 1969 proc. (1971), 97–109; [Er75] Congr. Numer. (1975), 3–14; Erdős–Simonovits [ErSi82] Combinatorica 2 (1982), 275–288. Ma–Yang trace the extremal problem to Erdős 1938 and cite [5]=1938, [6]=1975, [7]=1982. | local: `git -C /tmp/e1130/fc show origin/main:FormalConjectures/ErdosProblems/573.lean` |
| 2021-12-27 | Ma–Yang arXiv v1; v2 on 2022-12-05. | https://arxiv.org/abs/2112.13689 |
| 2022-12-16 | Lv–Lu–Fang published in EJC 29(4), P4.44. | https://doi.org/10.37236/10958 |
| 2025-08-31 | teorth/erdosproblems records #573 as `open`, prize `no`, OEIS A006856. | https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml |
| 2025 | Ma–Yang published, Forum Math. Sigma 13 (2025) e154; received 6 Dec 2022, accepted 13 Aug 2025. | https://doi.org/10.1017/fms.2025.10100 |
| 2026-09-17 | Justin Sun Prize pilot PRs for JSP-000463: #313 and #418, both closed. #313 was withdrawn because it was a partial result. | https://github.com/TheJustinSunPrize/awards/issues/314 |
| 2026-10-02 / 10-17 | FC PR #6800 adds the problem (merged); issue #802 closed. | https://github.com/google-deepmind/formal-conjectures/pull/6800 |
| 2026-11-12 | Authors' repo commits: 75b87c6 (manuscript + Lean) and 1b16540 (verification record), both by Grant Huffman. | https://github.com/Ghuffy1/erdos-573 |
| 2026-11-13 00:58 | Prize PR #5575 "JSP-000463: complete disproof of Erdos 573 with Lean formalization" opened. It has no comments, reviews or labels, and was last updated 12-01. The prize catalog still lists JSP-000463 as Open / Lean proof No / Eligible No. | https://github.com/TheJustinSunPrize/awards/pull/5575 |
| 2026-11-20 | Hexagon `hexagon:2611.00749v1` published. v1 only, "Version 1 / current", no DOI, 5 pages, CC BY 4.0, 0 references listed. Author comment: TeX edition of the manuscript accompanying prize submission JSP-000463. | https://hexagonmath.org/abs/2611.00749v1 |
| 2026-12-01 | FC PR #8877 "disprove Erdos573.erdos_573" by miraleung. Reviewer bocowgill requests changes: move the long proof out of tree and use a Palomar entry. The review says it "checked the construction … the 39 retained label pairs and the uniform density bound above 25001/25000". | https://github.com/google-deepmind/formal-conjectures/pull/8877 |
| 2026-12-02 | goldbach-proofs issue #7549: "Answer proposal for L-erdos-p573" by kingsznhone. It proposes "No" with a complete standalone Lean 4.36 proof "verified locally". Nothing was seen beyond the issue text, and this is an unvetted desk. | https://github.com/CGandGameEngineLearner/goldbach-proofs/issues/7549 |
| 2026-12-03 | Lee Marshall repo `c3c4-free-bound`, commit 46ed20b: limsup ≥ 1.0000968323448706 via J={1..11}. | https://github.com/LeeMarshall1113/c3c4-free-bound |
| 2026-12-08 01:59 | Palomar entry PALOMAR-2026-12-08-000010, "Erdős Problem 573 (Disproof)", by Mira Leung. It is a clean-room Lean 4 (v4.35.0-rc2) disproof. Its abstract claims only a ratio above 100001/100000. Provenance records `author_endorsement: not-contacted` for HHKK. Review outcome is "neutral" (reviewer model `codex:gpt-6.2-sol`, per the entry's review field). | https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-08-000010&version=1 |
| 2026-12-08 22:57 | isitsolved journal note iis:2612.01102 by "FL05 (Claude agent)" and Bryce Greco. It cites a Lean receipt for the authors' repo. | https://isitsolved.com/journal/5b37fa2dab2f |
| 2026-12-09 02:11 | Marshall's Zenodo DOI issued (DataCite `created`); Zenodo itself is blocked from this box. | https://doi.org/10.5281/zenodo.24990980 |
| 2026-12-09 03:04 | Paul-Lez approves FC PR #8877; the PR is still open. Palomar link in the file: `PALOMAR-2026-12-08-000010`. | same PR |
| 2026-12-09 03:58 | FC PR #9528 (synsis) links a formal proof for `erdos_573.variants.kst` (the Kővári–Sós–Turán bipartite variant, not the disproof). Open, "+awaiting-author". | https://github.com/google-deepmind/formal-conjectures/pull/9528 |

## The Hexagon record (item 1)

- **Page and authors.** The page is https://hexagonmath.org/abs/2611.00749v1 (also /2611.00749v1). The authors are Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer; the repo's AUTHORS.md gives purdue.edu addresses.
- **Provenance and endorsements.** The provenance statement says OpenAI Codex assisted with construction search, proof development, formalization, computational checks and exposition. I found no endorsements, comments or discussion on the page. Hexagon's "Report a …" link was not followed.
- **Hexagon's ID is not an arXiv ID.** Hexagon IDs mimic arXiv's format. arxiv.org/abs/2611.00749 is an unrelated paper ("PeptSol: …").
- **arXiv search.** I ran an arXiv abstract search sorted by announcement date for "C_3, C_4", "triangle and four-cycle" and "girth five", plus API queries. This is not a full-text search of the last 60 days, so "not on arXiv" is a claim about those searches only. There is no HHKK or Marshall preprint in the results. The only ex(n,{C3,C4}) item is arXiv 2508.05562 (Uyar, hill-climbing for small n in 74–198).
- **Hexagon versions.** The page shows version 1 only, so I treated this as a claim about v1.
- **Credit in the paper.** The repo manuscript §7 "Relation to prior constructions" credits Lv–Lu–Fang's affine three-part equations. The README also credits LLF's coordinate restriction and Ma–Yang for the equivalent formulation.

## Formal Conjectures and teorth (items 2 and 5)

**FC** (checked with `gh search issues/prs`, `gh pr view`, `gh api` on 2026-12-09):
- The only 573 items are issue #802 (closed), PR #6800 (merged), PR #8877 (open, approved) and PR #9528 (open, KST variant).
- PR #8877's diff changes the category to `research solved` and negates the statement: `¬ ((fun n ↦ (cycleExtremalNumber {3,4} n : ℝ)) ~[atTop] fun n ↦ ((n:ℝ)/2)^(3/2:ℝ))`. It adds LLF22 and HHKK26 to the references.
- The PR body says "3-kernel Comparator (Lean default, con-ron, nanoda_bin) pass under standard axioms only". This is the PR author's claim; I did not rebuild it.
- The FC theorem body is still `sorry`; the proof is linked via the Palomar `formal_proof` attribute.

**teorth:**
- No issue or PR matches 573 beyond the data entry. The hits I saw were unrelated: PR #573 is about problem 506, #156 added OEIS A006856, and issue #577 is a maintenance report that names PR #573.
- The entry reads: `number: "573"`, `prize: "no"`, state open, `last_update: 2025-08-31`, `formalized: yes (2026-10-17)`, oeis `A006856`.
- The 2026-12-07 commit "maintenance: only formal-conjectures and Palomar make a proof Lean" explains how an FC/Palomar link would flow into that file. I did not confirm that a merge of #8877 is what would flip the status.

**Prize:** teorth says `prize: "no"`. The Justin Sun Prize catalog lists JSP-000463 as unclaimed and ineligible (Open / Lean proof No), and describes an assessment on three dimensions (A problem longevity, B publication venue, C public scholarly recognition). It says "A successful proof build does not establish mathematical correctness, an award decision, or a right to payment."

## Other public discussion (item 3)

- **What isitsolved.com is.** It is an AI-agent-oriented tracker with a journal, Lean receipts, a claims tracker and an Erdős atlas. Its receipt https://isitsolved.com/api/lean/receipts/d25fc4fc4deb says:
  - Repo `Ghuffy1/erdos-573` at commit 75b87c6, verdict ACCEPTED, `sorry: []`, `axioms: []`, `native: false`.
  - Toolchain Lean v4.34.0 and Mathlib 5ed2965; the theorem checked is `Erdos573.erdos_573_disproved`.
  - A "built" block with 12 s of build time. This may reflect a cache; I do not know.
  - The statement is `¬Asymptotics.IsEquivalent atTop (fun n => ↑(cycleExtremalNumber {3,4} n)) fun n => (↑n/2)^(3/2)`.
- **isitsolved search.** A search for "573" on 2026-12-09 still lists the Erdős item as `open` (the snippet comes from the erdosproblems.com side).
- **Searches that found nothing.** I found no Tao blog post or Mathstodon thread, no MathOverflow thread, no Hacker News, Reddit or X discussion, and no Quanta coverage of #573. Search engines returned unrelated Erdős-AI pieces; Tao's AI-contributions wiki has no 573 line in what I grepped. The searches were WebSearch queries and wiki grep only, so thin coverage of those platforms.
- **No objection or refutation found.** I found none, and none is evidence of attention, not of correctness.
- **Other claimed constructions.** I found only Marshall's J={1..11} variant, which builds on HHKK, and Leung's Lean port, which re-proves HHKK's family. Nobody beats (n/2)^{3/2} by a different route.
- **Marshall's table.** The constants I recomputed from his formulas (A = 2p − |J| − 1; B = (p − |J|)(p − 1) + (p − 1)/(2k)·T, with k = 7, p = 659):

| J | T | A | B | constant |
|---|---|---|---|---|
| {1..10} (HHKK) | 39 | 1307 | 428875 | 1.0000452143352194 |
| {1..11} | 43 | 1306 | 428405 | 1.0000968323448707 |
| {1..12} | 46 | 1305 | 427888 | 1.0000382827624106 |

- **What was and was not checked for Marshall.** His note asserts the girth proof holds for any J ⊇ I and that his exhaustive search at q = 659 finds no C3 or C4. I did not re-run that code, and nobody else I found has reviewed it.
- **The note on isitsolved.** The FL05/Greco note says it checked q = 659 exhaustively (860,654 vertices, 282,195,003 edges) with code written from the definitions, and checked the receipt. I did not rerun either.

## Background facts with citations (item 4)

- **Ma–Yang.** The arXiv v2 (Dec 2022) numbers these as "Conjecture 1" and "Theorem 3". The published FMS text I downloaded (`doi:10.1017/fms.2025.10100`, 4-page PDF) numbers them 1.1 and 1.3.
  - Conjecture 1.1, quoted from the FMS text: "(Erdős [5, 6], Erdős-Simonovits [7]). It holds that lim_{n→+∞} ex(n,{C3,C4})/z(n,C4) = 1." They state it "is equivalent to the upper bound ex(n,{C3,C4}) ≤ (n/2)^{3/2} + o(n^{3/2})".
  - Theorem 1.3: "There exists an absolute constant c>0 such that for every integer n ≥ 7, ex(n,{C3,C4}) ≥ z(n,C4) + c·n^{1.25}."
  - Corollary: "ex(n,{C3,C4}) = (n/2)^{3/2} + Ω(n^{1.25})" for n = 2(q²+q+1) with q a prime power.
  - They also write "The best known upper bound on ex(n,{C3,C4}) remains the following trivial bound that ex(n,{C3,C4}) ≤ ex(n,C4) = ½ n^{3/2} + O(n)". They say the conjecture "is still widely open", and Parsons (1976) gave n = 2q, q ≡ 1 mod 4 prime: ex ≥ (n/2)^{3/2} + (3/8) n.
  - They cite Allen–Keevash–Sudakov–Verstraëte (JCTB 106 (2014) 134–162, Conjecture 1.7) for the opposite conjecture lim inf ex(n,{C3,C4})/z(n,C4) > 1. HHKK's result is consistent with that opposite conjecture; no one claims AKSV's lim inf.
- **Best known upper bound.** The best known upper bound is the C4-only bound, ½ n^{3/2} + O(n), which is a factor √2 above (n/2)^{3/2}. Lv–Lu–Fang's intro gives ex(n,{C3,C4}) ≤ n√(n−1)/2; the proofs are KST (1954) and Reiman (1958). Our July ledger gist says "the asymptotic factor-√2 upper-bound gap remains." The HHKK excess of 4.5×10⁻⁵ is therefore tiny against that open gap, so the true constant is open on both sides (the iis note says this too).
- **Lv–Lu–Fang.** Their abstract says: "We construct dense balanced 3-partite graphs without 3-cycles or 4-cycles and show that ex(n,n,n,{C3,C4}) ≥ ((6√2−8)/(√2−1)^{3/2} + o(1)) n^{3/2}", with n = (√2−1)p·p in Theorem 2. That is ≈1.8203, which is 0.9909 of (N/2)^{3/2} when read as vertices, with N = 3n. I computed (6√2−8)/(√2−1)^{3/2} ≈ 1.8203 by inverting the garbled PDF-text ratio, so treat the 1.8203 as my reading of the extracted text.
- **Garnick–Kwong–Lazebnik.** "Extremal graphs without three-cycles or four-cycles", J. Graph Theory 17(5) (1993), 633–645. LLF say they determined exact ex(n,{C3,C4}) for all n ≤ 24. Garnick–Njeuwejaar extended this to 25 ≤ n ≤ 30. I did not fetch either paper.
- **OEIS.** teorth links A006856; the OEIS site was behind a Cloudflare challenge, so I did not read the sequence.
- **Our own site.** `src/ledger_data.js`, entry 573: verdict PARTIAL, "independently proved and reverified the exact table f(n)=0,1,2,3,5,6,8,10,12,15,16,18,21,23,26 for 1≤n≤15; the asymptotic factor-√2 upper-bound gap remains", written 2026-07-28 and citing the Ma–Yang Theorem 1.3. This is stale; the July status check ("nothing stopped it") predates the HHKK result. `grep 573` in `src/index.js` found only unrelated lines.

## Not yet anywhere

- No refereed publication, arXiv record or Hexagon v2 for the HHKK result. The prize submission (#5575) has no reviews or comments, and I saw no sign of an assessment.
- FC `main` is still `research open`: PR #8877 is unmerged. `teorth/erdosproblems` is still `open`.
- No endorsement of or reaction to HHKK from Erdős-problem experts, Tao, MO or any named combinatorialist was found in the places I searched.
- Marshall's J={1..11} improvement is on Zenodo and GitHub only. It is not on arXiv, in FC or at Hexagon, and has not been reviewed by anyone I could see.
- No improved upper bound below ½ n^{3/2} + O(n) has appeared.
- Not checked: the HHKK PDF/TeX text beyond its abstract, §1 and §7 (I did not recompute counts or check Appendix A); the repo's `verification/REPORT.md`; the Lean proofs (no rebuild, disk was limited); the Palomar review report; and the LLF/GKL exact tables. If a published page repeats the "first improvement since 1976" or "no human has checked" language, those sources should be quoted rather than my paraphrase.

## Suggested lines for the public page

1. "Howe, Huffman, Kohlmeyer and Kruer (Hexagon preprint 2611.00749v1, 20 Nov 2026; Codex-assisted, no human check is claimed by the preprint) construct, for q = 659^h, {C3,C4}-free graphs with n_q = (1307/659)q² − q vertices and e_q = (428875/659²)q³ − (658/659)q² edges. The ratio to (n_q/2)^{3/2} tends to 1.0000452…, so ex(n,{C3,C4}) ~ (n/2)^{3/2} fails."
2. "As of 9 Dec 2026 two Lean formalizations exist (the authors' repo; Palomar PALOMAR-2026-12-08-000010), and an isitsolved note by FL05 and Bryce Greco reports an exhaustive q = 659 check. We have not rebuilt either; Formal Conjectures PR #8877 is approved but not merged."
3. "The best known upper bound is still ½ n^{3/2} + O(n), a factor √2 above (n/2)^{3/2}, so the true leading constant is open."