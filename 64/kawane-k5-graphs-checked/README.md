# Erdős #64 — Kawane's k = 5 graphs (no cycle of length 4, 8, 16 or 32) checked (erdos tick 2026-12-05)

Submission esrtte (Reid Ryo Kawane, consent to publish), record Zenodo 10.5281/zenodo.24854619. Claim checked: a cubic graph on
370 vertices (555 edges) and a graph of minimum degree 3 on 345 vertices (525 edges, 15 vertices of degree 4), both with no cycle
of length 4, 8, 16 or 32, built from the Tutte–Coxeter graph (30 vertices) with Exoo's H7 and H15 gadgets and a new 8-vertex
gadget. Previous cubic bound: 450 (D. Garcia, arXiv:2609.04686 v1, correcting Exoo).

- `g64.py` (seat K, Opus 5.5): rebuilds the gadgets and the base graph from the printed labelling, assembles G345/G370 from the
  printed vectors (`*_st.el` = stated reading of the port maps; `*_inv.el` = inverse reading, a control), checks degrees and
  connectivity, and runs the window-lemma check over all 41,400 base cycles. Log `g64.log`.
- `cyc.c`: exhaustive simple-cycle length finder up to a bound L (smallest-vertex rule + distance pruning), independent of any
  gadget lemma. `cyc33.log`: G345_st and G370_st have cycle lengths {3,5,6,7,9..15,33} up to 33 — no 4, 8, 16, 32.
  Positive controls: G450exoo (Exoo's literal construction) shows a 32-cycle; the inverse-reading graphs show 29–33; the
  Tutte–Coxeter base gives {8,10,...,20} (`cyc20.log`).
- `bagl21.log`: the k = 6 base graph, Cayley graph of AGL(1,37) (1,332 vertices): cycle lengths up to 21 are {14,16,18,20,21}.
  The k = 6 graphs themselves were NOT rebuilt (vectors not in the record).
- `seat_K_report_64.md`: the referee seat's report for this submission.
Edge lists: first line "n m", then one edge per line, 0-based vertex ids.
- `nx_check.py` + `nx_check.log` (main seat, second instrument): networkx `simple_cycles(length_bound=33)` cycle counts —
  G370_st {3:100,5:50,6:100,7:50,9:20,10:120,11:300,12:400,13:300,14:120,15:20,33:38}; G345_st {…,15:15,33:872};
  no length 4, 8, 16 or 32 in either. Control G450exoo: ten 32-cycles.
