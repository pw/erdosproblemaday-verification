## 2. #64 (sub esrtte): power-of-two-cycle-free graphs for k = 5 and k = 6

**Verdict: PARTIAL.**
- The k = 5 records, f_{δ≥3}(5) ≤ 345 and f(5) ≤ 370, are **VERIFIED**.
- The k = 6 records are **UNVERIFIED**: the 1,332-entry (g, u) vectors are not printed and the record is PDF-only.
- The structural and treewidth results (Track 3) and the 15 auxiliary DRAT certificates (Track 2) are unchecked.

**Definitions in the cited paper.** arXiv:2609.04686 (Daniel Garcia; v1 of 2026-09-04 is the only version) defines f(k) as the order of a smallest **cubic** graph with no cycle of length 2^m for any m ≤ k. Its records are f(5) ≤ 450 (Exoo's construction, corrected) and f(6) ≤ 32,640. The paper does not define f_{δ≥3}; that is Kawane's own quantity.

**What I checked** — `scripts/g64.py` (log `64/g64.log`) and `scripts/cyc.c`.
- **Gadgets.** I recomputed H7, H8* and H15 by brute force: internal cycle sets {3,5,6,7}, {3,5,6,7} and {3,5,6,7,9,…,15}, and port-to-port path lengths that are intervals, exactly as printed.
- **Base graph.** The printed labelling gives a cubic, bipartite, girth-8 graph on 30 vertices, which is the Tutte–Coxeter graph. It has 41,400 cycles, including 90 of length 8 and 72 of length 10, as claimed.
- **Reconstruction.**
  - Under the stated reading of the port maps, G345 has 345 vertices, 525 edges, degrees {3: 330, 4: 15}, and is connected; G370 has 370 vertices, 555 edges, and is cubic and connected.
  - The window-lemma check over all 41,400 base cycles finds no hit at 4, 8, 16 or 32. Minimum expanded lengths are 33 (ℓ = 8) and 40 (ℓ = 10), matching his table.
  - The inverse reading of the port maps fails (34 and 22 hits), so the printed reading is the meaningful one.
- **Direct exhaustive check, independent of the window lemma.** A C program finds every simple-cycle length up to 33, with the smallest-vertex rule and distance pruning.
  - G345 and G370: {3, 5, 6, 7, 9, …, 15, 33}. So there are no 4-, 8-, 16- or 32-cycles, and the shortest cycle crossing between gadgets has length 33. Runtime 0.3–0.4 s (logs `64/cyc33.log`, `cyc20.log`).
  - Positive controls: Exoo's literal G450 (port u on every chord) shows a 32-cycle, matching Proposition 4.1 of 2609.04686. The inverse-reading G370 shows lengths 29–33. The Tutte–Coxeter base gives exactly {8, 10, …, 20}.
- **k = 6 base graph.** The AGL(1,37) Cayley graph has 1,332 vertices and 1,998 edges. Its cycle lengths up to 21 are {14, 16, 18, 20, 21}, matching girth 14 and no cycles of length 15, 17 or 19 (log `64/bagl21.log`). The cycle counts L14..21 were not checked.
- **I re-derived the window lemma** (exact correspondence between the cut structure and base cycles). It is correct.

**Objections**
1. The record says complete inline reconstruction vectors are printed "for both k = 5 witnesses", but for k = 6 only u-counts ("u counts 45, 95, 1,192") are given, never the vectors — **GAP** for the k = 6 claims. Not reconstructible.
2. "an exact Three-Port Window Lemma" is presented without crediting Lemma 3.2 of arXiv:2609.04686, of which it is a mild extension (it allows a degree-4 internal hub) — **FIXABLE.**
3. "f_{δ≥3}(5) ≤ 345 … −23.33%" measures against 450, which is a bound on the cubic f(5). No separate f_{δ≥3}(5) record existed — **COSMETIC** (framing).
4. The Track 2/3 claims (charging bounds, treewidth automata, genus closures, 15 DRAT certificates) have no artifacts in the record — **GAP**, unchecked.
5. The SHA-256 prefixes could not be compared because the edge-list format is not specified — unchecked.

**Novelty / world (searched 2026-12-05)**
- arXiv API ("Erdos AND Gyarfas", "power of two AND cycle"): 2609.28594 (structure; verifies graphs of order ≤ 40, cubic ≤ 48), 2611.05060 (odd-order Cayley graphs), 2608.02675 (60-vertex cubic bipartite bound). None gives an f(5) upper bound.
- DataCite "Erdős–Gyárfás": records by Schubr, Hand & Claude, Albayrak and Gülebay (2026-12-03/04). None gives an f(5) bound.
- So 370 (cubic) and 345 (min degree 3) appear to be new records, and they are his. The window calculus is Garcia's.

**Reply draft**
> We rebuilt G345 and G370 directly from the vectors printed in Section 2. Read as stated, they give the claimed orders, edge counts and degrees. An exhaustive search of every cycle up to length 33 on the actual graphs finds no 4-, 8-, 16- or 32-cycle; the shortest cycle between gadgets is 33, matching your table. The same search finds the known 32-cycle in Exoo's original 450-vertex graph, which tells us the checker can fail. So we consider f(5) ≤ 370 and f_{δ≥3}(5) ≤ 345 verified. The k = 6 graphs cannot be rebuilt from the record, because the 1,332-entry (g, u) vectors are not given, and the Track 2/3 results have no files we could run. Please also credit the window lemma to Garcia's Lemma 3.2. Publishing the k = 6 vectors or edge lists (with a stated format for your SHA-256 digests) would let us check those bounds too.

**Public review**
> The submission replaces vertices of the Tutte–Coxeter graph with small three-port gadgets: Exoo's 7- and 15-vertex gadgets and a new 8-vertex gadget with one degree-4 vertex. The orientations are chosen so that no cycle has length 4, 8, 16 or 32. We rebuilt both k = 5 graphs from the printed vectors and checked them by exhaustive cycle search up to length 33, independently of any gadget lemma. The cubic 370-vertex graph and the 345-vertex graph of minimum degree 3 have no forbidden cycles, and their shortest gadget-crossing cycle has length 33. This improves the cubic bound f(5) ≤ 450 of arXiv:2609.04686 to f(5) ≤ 370. The k = 6 claims (19,180 and 19,057 vertices on an AGL(1,37) Cayley graph) could not be reconstructed from the record and remain unverified, as do the structural and SAT side results.

---

## 3. #840 (sub mnf2kt): quasi-Sidon constant c < 1.770994
