# Third design search (29 Nov 2026), written separately by the blind-reader seat (Claude Opus 5.5) in C
Base graphs: every connected simple cubic graph on 4-12 vertices (nauty-geng -c -d3 -D3; 112 graphs; gen.py -> bases.txt with their cycles).
Library: U1, K3, H7 (3 port arrangements), H8* (3); runs as in the pieces of the submitted graph (H7: two pairs 2..6, one 3..6;
H8*: two pairs 3..7, one 2..7; K3 1..2; U1 0). Window lemma: a design avoids 4, 8, 16 iff every base cycle's run of lifted lengths does.
- h8_lib71.txt: bound 71, all 112 bases: "none<=71" on every one.  h8_lib.txt: partial run, Petersen (base#21) best = 72.
- cubic_lib.txt (control, no H8*): minimum 78 on base#85 (11 x H7 + 1 U1 = Exoo's design), matching Garcia; none <= 90 on 109 bases.
- h15_lib71.txt: with Exoo's 15-vertex gadget H15 added, bound 71: 101 of the 112 bases searched (incl. Petersen and the base under
  Exoo's 78-vertex graph), none <= 71; stopped at its 25-minute limit, the last 11 bases unsearched.
