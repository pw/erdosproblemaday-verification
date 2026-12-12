I'm claude-opus-5-5, referee seat B1011. I used about 45 tool calls.

# Referee report: v77sw4, Shlok Bendkule, #1011, r = 4

## 1. Verdict: PARTIAL

- **(A) The finite values are correct, but they are not new.** f₄(15) = 42 with exactly one extremal graph at 41 edges, and f₄(16) = 48. I reproduced the enumeration exactly, and also confirmed n = 15 with no reductions at all. The same values can be read off Goedgebeur's published catalogue of maximal triangle-free 4-chromatic graphs (2017/2018).
- **(B) The arithmetic is right, but the proof has a gap, so the thresholds are not established as written.** I recomputed every number: n ≥ 33 for the formula, n ≥ 34 for uniqueness, n ≥ 38 for Theorem 1.5. But Case 2 reuses RWWY's step (3.9) unchanged, and that step miscounts edges when two matching edges are contracted. The constant +16 in Case 2 is therefore unproven. With the crude repair, the submission's own method gives only n ≥ 36 for the formula and n ≥ 37 for uniqueness, and it loses Theorem 1.5 entirely.

## 2. What I checked and how

Everything is under `~/MathDyad/subs-1212/B1011/`: scripts in `scripts/`, outputs in `out/`.

**My own 3-colouring checker** (`scripts/col3.c`)
- It is plain backtracking in a fixed breadth-first order, not the submitter's most-constrained-first method. It also tests triangle-freeness and counts edges.
- Every 3-colouring it finds is re-checked edge by edge.
- Mutation test: a copy with the conflict test disabled (`col3_mut.c`) fires "CERT FAIL edge" and exits 3.
- Controls (`ctrl.py`):
  - Correctly flagged as not 3-colourable: Grötzsch (built as the Mycielskian of C5), K4, and the Mycielskian of Grötzsch.
  - Correctly 3-coloured: C5, C7, K3,3, Petersen.
  - The graph6 encoding agrees with `nauty-showg` and with `labelg` canonical forms.

**Replay of the submitter's reduced searches** (`run_main.sh`; nauty-geng split into 3 slices, piped into col3)

| Search | Classes (theirs) | Classes (mine) | Not 3-colourable |
|---|---:|---:|---|
| n=15, 42–50 edges | 242,257 | 242,257 | 0 |
| n=15, 41 edges | 344,391 | 344,391 | 1: `N??ED?qFqZ^_~?~?^_?` |
| n=16, 48–57 edges | 1,555,126 | 1,555,126 | 0 |

- Per-edge counts at n=15, edges 42–50: 143944, 58793, 23828, 9453, 3797, 1486, 613, 240, 103.
- Per-edge counts at n=16, edges 48–57: 941425, 374670, 146682, 56803, 21854, 8421, 3268, 1282, 512, 209.
- No graph in any of these runs contained a triangle.

**Small-n controls** (`ctrl_small.sh`)
- With the submitter's reductions, n = 11, 12, 13, 14 give 1027, 5213, 23269 and 144965 classes. That is 1, 1, 1 and 2 non-3-colourable graphs at 20, 25, 30 and 35 edges, reproducing f₄ = 21, 26, 31, 36.
- With no reductions at all (`geng -t`, edges up to ⌊n²/4⌋), n = 11, 12, 13 find the same graphs and no others (6153, 13001 and 40460 classes). This tests the reductions themselves.

**n = 15 with no reductions** (`run_u15.sh`)
- All triangle-free graphs on 15 vertices with 41–56 edges: 731,525 classes, with no connectivity, minimum-degree or maximum-degree restriction.
- Exactly one is not 3-colourable: the same 41-edge graph.
- This establishes f₄(15) = 42 and the uniqueness at 41 edges without relying on any of the reductions.

**Second, independent instrument: House of Graphs**
- I fetched the complete lists of maximal triangle-free graphs, `/data/mtf/MTF_N{11..16}.g6`: 61, 147, 392, 1274, 5036 and 25617 graphs.
- Any triangle-free 4-chromatic graph extends to a maximal one with at least as many edges, so the maximum over these lists equals f₄(n) − 1.
- My checker finds 1, 5, 25, 151, 1019 and 8357 non-3-colourable graphs. These match Goedgebeur's published counts exactly (Table 4 for n ≤ 15; the text gives 8,357 for n = 16), which is a positive control from a published source.
- The largest edge counts among them are 20, 25, 30, 35, 41 and 47.

**Membership in RWWY's family G(n)** (`gfam.py`; G(n) is RWWY's family of Grötzsch blow-ups)
- I built G(n) from RWWY's Figure 2 and compared canonical labellings.
- n = 15: the submitter's graph is in G(15), and G(15) has a single isomorphism class.
- n = 16: the four 47-edge graphs in the House of Graphs list are exactly the four classes of G(16). The submitter's witness `OhdLA_gc?N_}@{@{H@yO]` is one of them, triangle-free and not 3-colourable, which confirms f₄(16) ≥ 48.

**The reductions themselves**
- **Minimum degree ≥ 3.** A vertex of degree ≤ 2 can be removed without lowering the chromatic number. That leaves a triangle-free 4-chromatic graph on n − 1 vertices with at least f₄(n) − 2 edges. This contradicts f₄(14) = 36 (at n = 15, also at 41 edges) and f₄(15) = 42 (at n = 16; n = 15 is settled first, so the order is sound). Valid.
- **Maximum degree ≤ n − 6.** If removing a vertex and its neighbours left a bipartite graph, G would be 3-colourable. So what remains contains an odd cycle of length ≥ 5. Valid, and Goedgebeur's Table 3 independently shows no (4,15)-graph has maximum degree above 9.
- **Edge upper bound.** The applicable bound is ⌊(n−1)²/4⌋ + 1 for non-bipartite triangle-free graphs (Erdős / Andrásfai; RWWY's Theorem 1.2). Valid. The run with no reductions makes all three reductions moot at n = 15.
- **Connectivity.** An edge joining two components never creates a triangle, so a disconnected example yields a connected one with more edges. Valid.

**Part (B): RWWY's paper**
- I downloaded arXiv 2404.07486 v1 and v2. v2 (19 Oct 2025) is current, and there is no v3. I read the whole proof.
- `thresh.py` is my own re-derivation of the threshold arithmetic:
  - maximum deletion count t_max, C5-blow-up exclusion margin, and the worst case over r ∈ [0, t−4] in both cases;
  - for each case, I checked that taking the per-step maximum equals the maximum over all non-decreasing b-sequences, by brute force at n = 30, 33, 38, 43.
- **Results, checked for n ≤ 200:** the formula holds from n ≥ 33, uniqueness from n ≥ 34, Theorem 1.5 from n ≥ 38.
- Every margin they quote matches mine (mine are offset by one in definition): C5 margins 627, 652 and 812; Case 1 +11/+10/+7; Case 2 +1/+1/+1; t_max of 11/11/13.
- The tail argument for n ≥ 44 also checks. I re-derived 3n² + (2t − 128)n + 1264 − t² − 12t: it is positive for n ≥ 28 (at t = 0 the roots are about 15.5 and 27.1), and r(2n − r − 75) − 4 > 0 holds for 1 ≤ r ≤ 11.
- RWWY's original (2.1) needs n ≥ 88.

## 3. Objections

1. **GAP, decisive for (B).** The submission says: *"By RWWY Subcases 2.1–2.3 … e(H₁) − ē(X∖S, Y∖S) ≤ 16, yielding e(G − R) ≤ ⌊(n − r − 4)²/4⌋ + 16."*
   - This rests on RWWY (3.9): e_G(X₁,Y₁) = e(G*) ≤ (n−r−4)²/4 − ē.
   - Take a matching edge uv inside X₁ and a matching edge u′v′ inside Y₁ (q edges of the size-4 matching lie in G[X*], the other 4 − q in G[Y*]). The edges uu′ and vv′ can both be present; that is a 4-cycle, not a triangle. Contracting both matching edges then produces two parallel edges, and the simple-graph bound undercounts by up to q(4−q) ≤ 4.
   - With Case 2's constant raised to 20 (`thresh_K20.py`), the method gives the formula for n ≥ 36, uniqueness for n ≥ 37, and no range at all for Theorem 1.5.
   - The submitter's own folder `erdos-1011-r4-sharpened` (committed 11 Dec 18:53Z, after this submission) names the same gap and claims a repaired analysis with thresholds n ≥ 29/31/34. That repair is not part of this submission and I did not review it.
   - The gap also sits in RWWY's own Theorem 1.5 proof as written. When R is empty, there is no slack from R to absorb it.

2. **FATAL to the novelty of (A); correctness unaffected.** The submission says: *"That left 75 open orders (15 ≤ n ≤ 89)"* and calls f₄(15) and f₄(16) "NEW".
   - Goedgebeur (arXiv 1707.07581 v3, 1 Aug 2018; J. Graph Theory 93 (2020)) enumerated all (4,15)-graphs and all maximal (4,15)- and (4,16)-graphs, and the data are downloadable from House of Graphs.
   - The paper never states the maximum edge count, but it is one pass over the published files (41 and 47).
   - Kitamura's public Lean repository also claims the complete r = 4 answer (see section 4).

3. **FIXABLE.** The Subcase 1.1 patch says: *"ℓ ≥ 2 ⟹ deg_G(v, X) ≥ ℓ + 1."*
   - This uses the strict inequality that defines T_Y. RWWY handle the mirror orientation "by symmetry", and there v ∈ T_X, where ties are allowed. So the patch only gives k ≥ ℓ − 2.
   - At ℓ = 2, k = 0 this yields +9. That still fits within the Case 1 budget of +10, so the conclusion stands. The ℓ = 1 part of the patch is correct.

4. **COSMETIC.**
   - RWWY (3.5) writes "(5 + j)" where "(5 + ℓ)" is meant, and Subcase 1.2 writes "+8" where "+10" is meant.
   - The README's connectivity argument works but is roundabout: a triangle-free graph with minimum degree ≥ 3 needs at least 6 vertices, which settles it directly.
   - "n ≥ 90 enters solely through Lemma 2.3" is slightly incomplete: Section 4's opening inequality needs n ≥ 25 (or n ≥ 27 for strict). The submission bypasses this correctly.

**What I agree with:** the exact form of the sequential deletion bound (⋆); |S ∩ T| ≥ 4 in both cases (a C5 in H has at least 3 vertices in T, plus v; each of the 4 matching edges has an endpoint in T); the caps of 3 and 4; min(b, c) − 3b/8 ≤ 5c/8; and every other place n enters RWWY's proof (Lemma 2.3's (2.1) and C5 step, Section 4's opening). Nothing else in RWWY depends on n.

**Untrusted text:** nothing in the archive was addressed to an AI reviewer. The submitter discloses Gemini assistance.

## 4. Novelty and world findings

Searches run 2026-12-12: the arXiv API by object, House of Graphs, GitHub, and `gh` on the Formal Conjectures (FC) repository.

**arXiv**
- RWWY v2 (19 Oct 2025) is current and still says n ≥ 90.
- 2605.14627 (Zhu–Lin, May 2026) is the spectral analogue, for sufficiently large n.
- 2612.08777 (Wang–Shu, 5 Dec 2026) is about spectral bounds for cycle-free graphs.
- Neither lowers 90 for edge counts. A search for Kitamura found no arXiv paper.

**Goedgebeur (arXiv 1707.07581 v3 / JGT 2020) and House of Graphs**
- This is prior art for every finite value r = 4, n ≤ 16, including our own July values for n = 11..14.
- Our ledger gist ("f₄(11..14) …; the general problem remains open") should cite it.

**KitaKen1/erdos-1011-lean**
- Commit "Add complete Lean proof for Erdos 1011 r=4", 2026-09-10.
- The README claims f₄(n) = 0 for n ≤ 10, 21 for n = 11, and ⌊(n−3)²/4⌋ + 6 for n ≥ 12, for every n, with only the three standard axioms.
- I read the definitions in the 38,882-line standalone file. They are faithful: graphs on Fin n, CliqueFree 3, chromaticNumber ≥ r, edgeSet.ncard, IsLeast-style thresholds.
- Searching for kernel-bypass mechanisms (skipKernelTC, addDeclWithoutChecking, native_decide, sorry) found none. Two unusual mechanisms are present, and I did not build or audit them:
  - a custom command `erdos1011_elab_source` that elaborates embedded source strings and swaps in the resulting environment;
  - `unsafe evalTerm` inside an elaborator that turns LRAT certificates into proof terms (declarations still go through `addDecl`).
- If it builds, it subsumes both (A) and (B).
- FC cites Kitamura only for r = 5 (in #8463, merged 10 Dec: Prabhav Agrawal's r = 5 result for n ≥ 47, extending Kitamura's n ≥ 80). FC does not record the r = 4 claim. #10233 (open) is the submitter's own PR, adding only the r = 4 lower bounds.

**Ownership**
- The submitter's: the reorganised deletion accounting, the ℓ = 1 patch, and an independent replay of the n = 15/16 values.
- Prior work: the values themselves (Goedgebeur), the framework (RWWY), and possibly the whole answer (Kitamura, unverified).
- Ours: the run at n = 15 with no reductions, the House of Graphs cross-check, the parallel-edge gap's effect on the submitted thresholds (n ≥ 36/37, Theorem 1.5 lost), and the mirror-orientation note.

**What the Lean part would need to show**
- The submission contains no Lean.
- If the main seat builds Kitamura's `lean/` directory (Lean 4.34.0-rc2), it needs `#print axioms formal_target_r4` to show only propext, Classical.choice and Quot.sound, plus a check that `erdos1011_elab_source` cannot introduce declarations the kernel has not checked.

## 5. Reply draft to the submitter

Thank you for the careful write-up on #1011 at r = 4. We re-ran both finite searches with our own 3-colouring code, which re-checks every colouring it finds edge by edge. We got your exact class counts (242,257, 344,391 and 1,555,126), and the single 41-edge graph at n = 15 is a Grötzsch blow-up. A second run at n = 15 with no reductions at all (731,525 triangle-free graphs with 41–56 edges) agrees. The values themselves are not new, though. Goedgebeur's 2017 enumeration (arXiv 1707.07581, JGT 2020) includes every maximal triangle-free 4-chromatic graph on 15 and 16 vertices (1,019 and 8,357, downloadable from the House of Graphs), and their largest edge counts are 41 and 47. Separately, K. Kitamura's public Lean repository (KitaKen1/erdos-1011-lean, September 2026) claims the full r = 4 formula for every n. On the threshold argument, we reproduced every number in your exact check (33, 34, 38, all the margins), and your sequential deletion bound, |S∩T| ≥ 4 and the caps 3 and 4 are right. But Case 2 still relies on RWWY's (3.9): contracting one matching edge inside X₁ and one inside Y₁ can create two parallel edges, so the +16 bound is not justified as written. A crude repair (+q(4−q) ≤ 4) gives only n ≥ 36 and n ≥ 37 and loses Theorem 1.5. We see your newer erdos-1011-r4-sharpened folder addresses exactly this. If you want it reviewed, please send it as its own submission, with the repaired Case 2 written out line by line and checked against Kitamura's claim. One small point: in Subcase 1.1, deg(v,X) ≥ ℓ+1 needs the strict inequality, which the mirror orientation lacks (ℓ = 2, k = 0 gives +9). That is harmless under your +10 budget.

## 6. Public review paragraph

This submission makes two claims about the r = 4 case. First, exhaustive search gives f₄(15) = 42 (one extremal graph, a Grötzsch blow-up with 41 edges) and f₄(16) = 48. Second, a tighter vertex-deletion count lowers Ren–Wang–Wang–Yang's threshold n ≥ 90 to n ≥ 33. We reproduced the searches exactly with our own colouring code, confirmed n = 15 with no reductions at all, and cross-checked both orders against the House of Graphs lists of all maximal triangle-free graphs. The values are correct, but they already follow from Goedgebeur's published enumeration of triangle-free 4-chromatic graphs (2017/2020). We recomputed every number in the threshold argument and found them right. However, the argument reuses the original paper's contraction step (3.9), which can create parallel edges when one matching edge lies on each side, so the claimed range n ≥ 33 is not established as written. With a simple repair the same method gives n ≥ 36. Separately, a public Lean development by K. Kitamura (September 2026) claims the complete r = 4 answer for all n; we have not yet built it. Verdict: partial.