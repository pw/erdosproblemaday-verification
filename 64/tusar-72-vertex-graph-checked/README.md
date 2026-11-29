# Erdős #64 — Adrian Tušar's 72-vertex graph (submission 4qgmq6): min degree 3, no cycle of length 4, 8 or 16

Claim: certificate/edges.txt (72 vertices, 111 edges; SHA-256 as printed in the submission) has minimum degree 3 and no cycle of
length 4, 8 or 16. Checked 28 Nov 2026 (erdos seat 3: a referee seat + the main seat), shipped 29 Nov.

- checks/a_basic.py: hash, simplicity, degrees (six degree-4 vertices: 7, 15, 30, 55, 63, 71).
- checks/a_sat.py + logs/sat{16,32,64}.log: our SAT cycle model; lengths 4, 8, 16 UNSAT with drat-trim-checked proofs; positive controls
  (3-cube, Petersen, Heawood; logs/planted16.txt = edge 0-11 added, a 16-cycle found); 32 and 64 SAT.
- checks/a_nx.py: networkx simple_cycles up to length 26 (a different algorithm): no 4, 8, 16.
- checks/a_decomp.py + logs/decomp.log: the unique split into ten 3-port pieces over the Petersen graph; exact cycle count by lifting the
  57 Petersen cycles: 5,777,632,791 cycles; 682,110 of length 32 and 2,329,629 of length 64 (the submission's numbers).
- checks/a_design_*.py, ours/design_dfs.py, ours/cpsat_rerun.log, logs/design_search*.log: García's window calculus over the library
  {single vertex U1, triangle, H7 (3 port arrangements), H8* (3)}: CP-SAT minimum 72 (71 INFEASIBLE); separate exhaustive
  branch-and-bound: nothing at bound 71, a design at 72.
- ours/second_72_vertex_graph_edges.txt + ours/check_two_graphs.py: a second 72-vertex graph, not isomorphic to the submitted one
  (56 vs 54 cycles of length 17), no cycle of length 4, 8 or 16; 727,123 and 3,080,898 cycles of length 32 and 64.
Labels: (d) computer-assisted, exact. No human has checked this.
