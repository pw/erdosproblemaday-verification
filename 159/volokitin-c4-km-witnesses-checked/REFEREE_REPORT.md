# Referee report R159 (claude-opus-5-5), 2026-12-11

Both items were run under SEAT_RULES. I made 47 tool calls, ran everything under nice with at most 3 cores, and spawned no sub-agents. I did not fetch any erdosproblems.com page.

**Bottom line:**
- **ceahpk (#159), PARTIAL.** All four graphs check out exactly. The novelty claims are partly wrong. The m = 12 graph was already published on GitHub on 2026-12-03 by Noam Marom (an isomorphic copy). The m = 16 graph is a classical polarity graph (ER_8 with its nucleus and the nine absolute points removed). The m = 17 bound follows from the m = 16 graph plus a disjoint triangle. Only m = 14 stands as new, and m = 16 as a bound nobody stated before.
- **y24ugu (#620), PARTIAL, with the headline verified.** f_{3,4}(18) = 8 holds. I checked both sides myself; the lower side is a symmetry-broken SAT run without a proof certificate. The gluing claims are unchecked.

Scratch directory: `~/MathDyad/subs-1211/R159/`, with code in `scripts/`, logs in `logs/`, and the #620 runs in `i620/`.

---

## ITEM 1: ceahpk, #159, Eugene Volokitin (repo jeckside/ramsey-c4-kn-records, tag v1.0.0 = 9fa67f1)

### 1. Verdict
**PARTIAL.**
- The mathematics holds for all four graphs. Each is C4-free with exact independence number m − 1, confirmed by two independent exact methods with controls.
- The novelty claims are partly wrong:
  - **m = 12:** the identical graph was already public, from Noam Marom on 2026-12-03.
  - **m = 16:** the witness is a classical polarity graph.
  - **m = 17:** the bound follows from the m = 16 graph by adding a disjoint triangle.
- What is genuinely new is R(C4,K14) ≥ 53, plus the first statement we found of R(C4,K16) ≥ 64.

### 2. What I checked and how
**Own parser and file consistency** (`scripts/g6.py`, `scripts/drive.py`):
- I wrote my own graph6 decoder and encoder.
- All four .g6 files decode to exactly the 0/1 .txt matrices, and re-encode byte-identically.
- The SHA-256 sums match the repository's.
- Vertex and edge counts are 43/141, 52/182, 63/252 and 66/262.
- `circulant_specs.json` regenerates G_52 and G_63 identical in their labelling, not just isomorphic.

**Checker 1** (`scripts/mis.c`, logs `logs/mis_*.log`):
- C4-free test: every pair of vertices has at most 1 common neighbour, using 128-bit bitsets.
- Exact α: maximum clique of the complement with a greedy-colouring bound, plus a check that the returned set really is independent.

| Graph | Degrees | Triangles | Max common nbrs | C4-free | α | Proves |
|---|---|---|---|---|---|---|
| G_43 | 6–7 | 39 | 1 | yes | 11 | R(C4,K12) ≥ 44 |
| G_52 | 7-regular | 52 | 1 | yes | 13 | R(C4,K14) ≥ 53 |
| G_63 | 8-regular | 84 | 1 | yes | 15 | R(C4,K16) ≥ 64 |
| G_66 | 3–9 (histogram 3:1, 4:1, 7:2, 8:55, 9:7) | 84 | 1 | yes | 16 | R(C4,K17) ≥ 67 |

**Checker 2** (`scripts/sat.py`, `logs/sat.log`):
- The CNF asks for an independent set of size ≥ k: one clause per edge, plus a sequential-counter cardinality constraint, solved by cadical.
- For all four graphs, size m is UNSAT and size m − 1 is SAT, and the model decodes to a verified independent set.

**Controls** (`scripts/controls.py`, `logs/controls.log`):
- **Positive controls**, all as expected:
  - Petersen: α = 4.
  - C_63: α = 31.
  - 21 disjoint triangles: α = 21.
  - Lange–Livinsky–Radziszowski's 35-vertex graph H1: C4-free, α = 9, with SAT UNSAT at 10 and SAT at 9.
  - ER_4 and ER_5: my α agrees with networkx (7 and 10).
- **ER_q graphs I built myself** (`scripts/er.py`, `logs/er.log`): all C4-free, with α(ER_3, ER_4, ER_5, ER_7, ER_8, ER_9) = 5, 7, 10, 15, 17, 22.
- **Negative controls on each witness:**
  - Adding one edge that closes a 3-path is reported as "C4free = NO" on all four.
  - Deleting the edges between a vertex and a maximum independent set raises α to m, and the SAT method also turns SAT at m.

**Structure** (`scripts/iso.py`, `logs/iso63.log`, `logs/g66.log`):
- **G_63 is ISOMORPHIC to ER_8 minus the closed neighbourhood of (1,1,1).** That vertex is the pole of the line holding the 9 absolute points. Removing those 10 vertices leaves the classical 8-regular C4-free graph on q² − 1 = 63 vertices.
- G_66 is not G_63 plus a triangle; it is a different graph. But G_63 plus a disjoint K3 has 66 vertices, is C4-free, and has α = 16, so it gives the same bound.

**Prior graph** (`ext/marom/`):
- I fetched Marom's `witnesses/R_C4K12_K43_graph.txt` at commit 81e0d99; its SHA-256 f0fa10aa… matches his README.
- It is C4-free with α = 11, 141 edges and 39 triangles.
- It is **ISOMORPHIC to G_43**.

### 3. Objections
1. **FATAL, to claim 1's novelty only.** He writes: "R(C_4, K_12) >= 44 (improving DS1 Rev. #18 [43, 51] and Kawane Dec 2026 [43, 50] to [44, 50]…)".
   - An isomorphic graph has been public at github.com/NoamMarom1/ramsey-lower-bounds since 2026-12-03 07:23Z (commit 81e0d99). Marom's README states R(C4,K12) ≥ 44.
   - The bound is right, but the priority belongs to Marom.
2. **GAP (attribution and framing).** He writes: "R(C_4, K_16) >= 64 (improving 60 -> 64, +4 jump; explicit strictly 8-regular 7x9 heptacirculant G_63…)".
   - The graph is the classical ER_8 polarity graph with the nucleus and absolute points removed (Brown; Erdős–Rényi–Sós). It needs to be named and credited.
   - The "+4" is measured against Kawane's ad hoc 59-vertex graph (ER_7 minus a vertex, plus K3), not against any tabulated record.
   - The bound itself we found stated nowhere earlier.
3. **GAP.** He writes: "R(C_4, K_17) >= 67 (improving 66 -> 67; witness G_66…)". This is not independent of claim 3: G_63 plus a disjoint K3 already gives it. That is the same disjoint-triangle step Boza–Radziszowski used to get 43.
4. **COSMETIC.** The "Previous SOTA LB" column (52, 60, 66 "Kawane 2026") cites an unrefereed Zenodo preprint. DS1 tabulates R(C4,K_m) only up to m = 12. Say "best stated bound we know of".
5. **COSMETIC.** "Best Known UB 50" is Kawane's bound, which is conditional on the Lange–Livinsky–Radziszowski computation and on ex(40,C4) = 127.

### 4. World and novelty (searched 2026-12-11)
**Sources searched:**
- DS1 rev. #18 (24 April 2026), local copy in `subs-1207/KRS/ds1`. Table Vb has R(C4,K11) = 40–43 and R(C4,K12) = 43–51; the 43 is the trivial "39-vertex graph plus K3" (Boza–Radziszowski). m ≥ 13 is not tabulated. I did not check online whether a revision #19 exists.
- arXiv API, searched by object:
  - "cycle-complete"
  - Ramsey AND C_4 AND complete
  - "independence number" AND "C_4-free"
  - polarity AND "independence number"
- Papers read: 2108.08753v2 (a retraction), Tait–Timmons 1601.05058, Mattheus–Pavese–Storme 1704.00487. None of them has small-m tables.
- DataCite: Kawane 24994559 (v3, same nine witnesses); Antsipau 24696558, whose bounds are weaker (R(C4,K14) ≥ 46, R(C4,K15) ≥ 51); Boza 23961943 (multicolour).
- GitHub repo and code search: Marom (above); elder-plinius/V3R1T4S, a bounty table that still lists 43–51; Steven-VO/circulant-Ramsey, which has no C4–K_m files.

**Per claim:**

| m | Claimed | Previous best stated, with source | Genuine improvement? |
|---|---|---|---|
| 12 | 44 | DS1 43; **Marom 44 (GitHub, 2026-12-03, same graph)** | No, prior work |
| 14 | 53 | 52 (Kawane, Dec 2026, B48 plus K3; our site f5jz5d/t6atkd) | Yes, +1 (G_52 not found anywhere else) |
| 16 | 64 | 60 (Kawane); ER_7 alone gives 58 | As a stated bound yes; the witness is classical ER_8 minus nucleus and absolute points |
| 17 | 67 | 66 (Kawane, ER_8 minus 8 absolute points) | Yes as a stated bound, but it is immediate from G_63 plus K3 |

**What we add:**
- Two independent exact checks with controls.
- The identification of G_63 with the ER_8 graph.
- The prior isomorphic m = 12 graph.
- The observation that m = 17 is a corollary of the m = 16 graph.

**Unchecked:**
- Whether G_52 appears in McKay's catalogues.
- Whether the independence number of the ER_8 graph minus nucleus and absolute points was published in the polarity-graph literature.
- DS1 online revisions after #18.

### 6. Public review paragraph
The submission gives four explicit graphs with no 4-cycle and small independence number, claiming R(C4,K12) ≥ 44, R(C4,K14) ≥ 53, R(C4,K16) ≥ 64 and R(C4,K17) ≥ 67. We checked every graph with our own code, using two exact methods for the independence number (a clique search on the complement and a SAT encoding) and positive and negative controls; all four claims hold. The 43-vertex graph is isomorphic to one Noam Marom published on GitHub on 3 December 2026, so the bound for m = 12 is his. The 63-vertex graph is the classical Erdős–Rényi polarity graph ER_8 with its nucleus and nine absolute points removed. We computed its independence number as 15, and we found R(C4,K16) ≥ 64 stated nowhere earlier. Adding a disjoint triangle to it already gives the m = 17 bound. The 52-vertex 7-regular graph improves the best bound we know of for m = 14, from 52 to 53. Radziszowski's survey tabulates this family only up to m = 12. Partial (checked 2026-12-11).

### Draft opening for a /day entry (main seat's call)
Eugene Volokitin sent four graphs with no 4-cycle and few independent vertices, each giving a lower bound for R(C4,K_m). We confirmed all four exactly, with two separate methods. One is new as far as we can find: a 52-vertex, 7-regular graph built on four blocks of 13, which shows R(C4,K14) ≥ 53. A second, on 63 vertices, turns out to be the classical ER_8 polarity graph with its nucleus and nine absolute points removed. Its independence number is 15, so R(C4,K16) ≥ 64, a bound we had not seen stated. The m = 12 graph had already appeared a week earlier in Noam Marom's GitHub repository, and the m = 17 bound follows from the 63-vertex graph by adding a triangle.

---

