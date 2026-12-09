I found no FATAL errors. The mathematics, the numbers and the Lean claims all match the primary sources. Three things need fixing before this publishes: the credit to Mira Leung, some wrong sentences in the construction summary, and a summary and title that let a reader think our exhaustive search checked a graph that actually beats the bound.

Checked and correct (no action): 659 prime and p − 1 = 2·7·47; |H| = 94 with −1 in H; the 94th powers 1, 307, 144, 12, 389, 55, 410; n and e; 8·428875² − 659·1307³ = 133054063 and the L² fraction; the ratios at h = 1, 2, 3; 860,654 vertices and 282,195,003 edges; 1,099 Lean lines; 2,485 build jobs; the axioms; the FC bridge (rfl, standard axioms); the "#592" source comment; the missing REPORT.md; Ma–Yang (Thm 1.3 is n^1.25 for n ≥ 7; AKSV Conj. 1.7 is liminf > 1; the trivial upper bound "remains" the best known); Marshall's 1.0000968 (DataCite record); PR #8877 approved 9 Dec 03:04Z by Paul-Lez and not merged; the community database says open, with last_update 2025-08-31.

## 3. Credit

**3a. GAP. Leung's work came first and already covers one of our "adds".**
- Quoted: "On the same day Mira Leung registered a separate Lean proof on the Palomar registry, and a pull request to Formal Conjectures (#8877) proposes marking the problem solved"
- Quoted: "What we add: … a Lean link to the exact Formal Conjectures statement"
- The PR was opened 1 Dec 02:51Z. Its first commit, "feat(ErdosProblems/573): disprove erdos_573", is dated 30 Nov 13:32Z. Both are earlier than the isitsolved note (8 Dec 22:57Z).
- Her package is a clean-room formalization. Its `Challenge.lean` is said to match `Erdos573.erdos_573` in FC, and the PR body reports a pass from a 3-kernel Comparator (Lean default, con-ron, nanoda).
- So the earliest Lean proof of the FC statement's negation is hers. What we add is narrower: a bridge from the *authors'* theorem to a verbatim copy of the FC statement.
- Replacement: "Mira Leung's pull request to Formal Conjectures (#8877, opened 1 December) proves the negation of the Formal Conjectures statement with her own clean-room formalization, which she reports passes three kernels; she registered it on Palomar on 8 December. Reviewers approved the PR on 9 December; it is not yet merged."
- And in "What we add": "a second Lean link to the Formal Conjectures statement, this time from the authors' own theorem".

**3b. FIXABLE. "the kernel re-check" is listed as ours, but it is the authors' own step.**
- The authors' README lists `lake env leanchecker --verbose Erdos573` as a reproduction step. AUTHORS.md says their record "includes … Lean kernel checks."
- Replacement: "our replay of their kernel check, with a tamper control showing the checker can fail".

**3c. FIXABLE. The planned Marshall clause would duplicate Marshall.**
- Quoted: "[EDITOR NOTE: a clause about our exhaustive check of Marshall's J = {1, …, 11} graph at q = 659 goes here …]"
- His Zenodo description already reports "the full girth check at p = 659, J = {1..11} (859,995 vertices, 281,885,273 edges) finds no 3-cycles and no 4-cycles".
- The clause should say ours is a second, independent run of a check he reports. The placeholder must also come out before publishing.

**3d. FIXABLE. The summary credits no other checker.**
- Quoted: "We checked it three ways: … Everything holds."
- The isitsolved note ran the same three checks a day earlier: hand check, exhaustive q = 659 check, Lean rebuild. Leung formalized it independently.
- Add: "isitsolved (FL05 and Bryce Greco) and Mira Leung checked it independently before us."

**3e. COSMETIC. Provenance.**
- Quoted: "built with OpenAI Codex, by their statement"
- This matches the manuscript. Hexagon's own provenance fields read "Primarily AI-generated text" and "Human understanding: no parts". Consider quoting those fields too.

## 2. Factual errors

**2a. FIXABLE. "Edge type" is wrong (twice).**
- Quoted: "the isitsolved note's method, which checks one vertex per edge type"
- Quoted: "an exhaustive check of the q = 659 graph by edge type"
- The note checks the vertex (T, 0) for each of the 1306 vertex *types* (slope classes) and uses translation in the intercept.
- Replacement: "one vertex per slope class (1,306 of them), using the graph's invariance under shifting intercepts".

**2b. FIXABLE. The broken-hypothesis tests did not always produce cycles.**
- Quoted: "Breaking one hypothesis at a time … produces 4-cycles or triangles exactly as the proof predicts."
- In sweep.log, 98 of 316 broken instances came back clean:

| Mode | Broken hypothesis | Clean | Cycles found |
|---|---|---|---|
| 1 | J misses part of I | 35 | 49, all 4-cycles |
| 2 | I not coset representatives | 37 | 47, all 4-cycles |
| 3 | every leaf edge kept | 21 | 60, all triangles |
| 4 | −1 outside the subgroup | 5 | 62, all 4-cycles |

- What holds is that every cycle found was of the predicted kind.
- Replacement: "…produced short cycles in 218 of 316 broken instances, always of the kind the proof predicts: 4-cycles when J misses part of I, when I is not a set of coset representatives, or when −1 is outside the subgroup; triangles when every leaf edge is kept."

**2c. COSMETIC. The sweep's primes were not random, and not every instance checked every vertex.**
- Quoted: "with random primes, subgroups, coset representatives, sets J and linear functionals: all 547 valid instances have no triangle and no 4-cycle"
- The primes are a fixed list from 3 to 53 (h = 2 up to 37², h = 3 up to 7³).
- 23 of the 547 checked each class at four intercepts and rely on the same translation symmetry the page contrasts against isitsolved.
- Replacement: "for every prime from 3 to 53 (and fields up to 1,369 elements), with random subgroups, …; every vertex was checked in 524 instances, and every class at four intercepts in the other 23 (enough by translation symmetry)".

**2d. FIXABLE. The scope of the leanchecker check is overstated.**
- Quoted: "leanchecker re-checked the compiled proof with the kernel and passed"
- The run was normal mode ("replaying Erdos573"). Mathlib's .oleans came from `lake exe cache get` and were trusted, not replayed.
- Also, the bundle README says the tamper file was rejected "in normal and --fresh mode", but only `negctl_Bad_normal.log` is in the bundle.
- Replacement: "leanchecker replayed every declaration of the authors' module through the kernel and passed (Mathlib's prebuilt files were trusted, not replayed)". Then fix or remove the bundle README's --fresh claim.

**2e. FIXABLE. The referee read has no receipt.**
- Quoted: "A referee seat … read the manuscript and all 1,099 lines of the Lean file and found no error"
- `referee/` holds only `exact_checks.log`, `sweep.log` and `indep_out.txt`. There is no written referee report.
- Add the report to the bundle, or say the read is unreceipted.

## 4. Construction summary and readability

**4a. FIXABLE. "Vertices are pairs (slope, intercept) in F × F." This is wrong as written.**
- n ≈ 1.983q² is more than |F × F| = q². Root and leaf slope sets overlap; for example μ = 14 gives leaf slopes with reciprocal trace 14, which is outside J, so those slopes are also roots.
- The manuscript says parts are "disjoint, tagged … Tags distinguish root vertices from leaf vertices even when their first coordinates coincide."
- Replacement: "Each vertex is a tagged pair (slope, intercept) in F × F; the root class and the 94 leaf classes are kept separate even where their slopes coincide, so the vertex set is a disjoint union of 95 copies of (slope set) × F."

**4b. FIXABLE. "so on the roots this is the point–line incidence graph of the affine plane"**
- It is only part of that graph, and "on the roots" does not parse.
- Replacement: "so these edges are point–line incidences in the affine plane over F: the root (a, x) is the line Y = aX + x, and the leaf (d, y) is the point (d, y)."

**4c. FIXABLE. "The roots removed from the full plane (about 11/659 of them)" has the wrong fraction.**
- Starting from the full affine plane (q² points, q² non-vertical lines, ratio 1), the construction drops 10q/p + 1 line slopes, which is about 10/659 of the lines. It also drops q/p point x-coordinates (those whose reciprocal has trace 0, plus 0), which is 1/659 of the points. 11/659 is the total, measured against q².
- Replacement: "Dropping about 10/659 of the lines (the roots) and 1/659 of the points (the leaves) costs a little…"

**4d. FIXABLE. "In bipartite graphs with no 4-cycle that is the right order of growth"**
- "Order of growth" only says Θ(n^{3/2}). The next clause ("can ever buy a constant factor") needs the constant to be exact.
- Replacement: "and among bipartite graphs with no 4-cycle it is asymptotically the most possible (Kővári–Sós–Turán)".

**4e. COSMETIC. Leaf-class wording.**
- "all 94 leaf classes have different slopes" → "the 94 leaf slope sets are pairwise disjoint".
- "within each pair of leaf classes, (b, y) is joined to (c, z)" → add "(b = 1/(μv) from the first class, c = −1/(μw) from the second)".

## 1. Overclaims and open questions worded as settled

**1a. FIXABLE. Summary paragraph 2: "It does."**
- The factor is gained only along n = (1307/659)q² − q, and liminf is untouched.
- Replacement: "It does, at least along a sparse sequence of n."

**1b. FIXABLE. Summary paragraph 3 and the title: what the exhaustive search covers.**
- Quoted: "our own exhaustive search of the q = 659 graph … Everything holds"
- Quoted: "by an exhaustive search of its first case"
- That graph's ratio is 0.99966, below 1. A reader of the summary or title alone will think we exhaustively verified a counterexample.
- Add: "(that first graph still falls just short of (n/2)^{3/2}; the excess starts at q = 659², where the written proof, the small-field tests and the Lean proof cover it)".

**1c. COSMETIC. "lies between L/2^{3/2} ≈ 0.353569 and 1/2"**
- Correct for HHKK's L, but the page itself reports Marshall's 1.0000968, which gives about 0.353588.
- Add: "(about 0.353588 with Marshall's J, once confirmed)".

**1d. COSMETIC. "Ma and Yang's Conjecture 1.1 is false"**
- Ma–Yang attribute it to Erdős and to Erdős–Simonovits.
- Replacement: "the conjecture of Erdős that Ma and Yang state as Conjecture 1.1 is false".

**1e. COSMETIC. Status labels.**
- The "CLOSED DEC 9, 2026" badge sits beside "Community database OPEN as of 2025-08-31". Readers may take CLOSED as the problem's status, and 2025-08-31 is the entry's `last_update`, not our read date.
- Replacement: "Community database: open (read 9 Dec 2026; entry last changed 31 Aug 2025)".

**1f. COSMETIC. "which are far apart"**
- Quantify it: "consecutive orders differ by a factor of about 659² ≈ 434,000".

**1g. COSMETIC. "no other construction beating (n/2)^{3/2}"**
- Add: "other than Marshall's variant of the same graphs".

**1h. COSMETIC. The family scan is analytic.**
- Add "computed from the counting formula" to "our scan of every prime below 20,000". The scan did not build or check graphs.

## 5. Title and three-paragraph summary

**Title. FIXABLE.**
- It is two sentences (there is a full stop after "no"), though it is mailed as one.
- It has LaTeX "^{3/2}" in a plain-text mail.
- "exhaustive search of its first case" implies the case searched beats the bound.
- Proposed: "Erdős #573 has a negative answer: Howe, Huffman, Kohlmeyer and Kruer's AI-assisted graphs with no triangle and no 4-cycle beat (n/2)^(3/2) edges by a fixed factor along a sparse sequence of n, and we re-read the proof, searched its smallest graph exhaustively and rebuilt their Lean proof."

**Summary.**
- Paragraph 1 stands alone and is accurate.
- Paragraph 2 needs fix 1a.
- Paragraph 3 needs fixes 1b and 3d.
- Paragraph 3's "no shortcuts" reads as a dig at isitsolved's symmetry-based check. Drop it, or say "every vertex, without using symmetry".

**Not verified:** "Our July report computed the exact values for n ≤ 15". It is not in the primary sources I was given, and I didn't find it in the site data.