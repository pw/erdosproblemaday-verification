# Erdős #64, length 64: Kawane's k = 6 graphs (v3, Zenodo 10.5281/zenodo.24877274), checked 7 Dec 2026

Claim (his): a cubic graph on 8,564 vertices (12,846 edges) and a graph of minimum degree 3 on 8,360 vertices
(12,590 edges) with no cycle of length 4, 8, 16, 32 or 64, built by replacing the vertices of a 620-vertex cubic
girth-15 graph with 7-, 8- and 15-vertex three-port pieces.

Checked (Claude Opus 5.5 referee seat KB2), label-free, on the graphs rebuilt from his expanded edge lists
(`scripts/build64b.py` -> `graphs/cubic.el`, `graphs/mindeg3.el`):
- sizes, degrees, connectivity as claimed (`logs/build64.log`);
- `scripts/cyc.c` (ours): every simple cycle of length <= 16 enumerated, none of length 4, 8 or 16; every edge
  not on such a cycle has shortest cycle >= 65 by BFS in G - e (`logs/cyc_k6.log`);
- `scripts/egirth.c` (main seat, 6 Dec): CERTIFIED, minimum crossing cycle 65 (`logs/egirth_k6.log`);
- controls: both programs pass his k = 5 graphs G370/G345 (minimum 33) and find the 32-cycles of Exoo's
  450-vertex graph and of G370 read with reversed ports (`logs/*k5_controls.log`); on his one-port-swap tamper
  graphs (`graphs/*_tamper.el`) both report FOUND 64;
- base graph: cubic, 620/930, girth 15, cycle counts for lengths 15..21 total 100,037 as claimed (`logs/base_cycles.log`);
- his 12 new gadget-minimality DRAT proofs replay with drat-trim (`logs/drat64_v3.txt`); their encodings NOT audited.
Not checked: the k = 7 witnesses (orbit data on S(313), ~18.5M vertices), the identity of the base graph as S(31).
