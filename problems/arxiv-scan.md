# Scan of arXiv abstracts that state a conjecture

25,875 abstracts harvested; 2,861 have authors stating their own conjecture (`src/scan/filter.py`).
Two public projects (lefttosolve2/open-math-agents, oneski/left-to-solve-dossiers) already list about 3,400 arXiv papers. **Removing those leaves 1,884 candidates**; start there. About 190 of these have been listed so far.

| Paper | Conjecture | Outcome |
|---|---|---|
| 1304.6563 | intersecting partitions | false, refuted by others; smallest cases settled here: [notes](intersecting-partitions.md) |
| 2404.17428, Conj. 17 | intersection number of spanning trees | TRUE. Each cycle's tree path has two end edges and no two cycles share both, so pairs >= sum C(a_e,2) >= bound by convexity. Same proof posted earlier (trureturing issue 37506, 1 December). `verify/check_mstci.py` |
| 1304.7587 | Ehrhart roots of hypersimplices, -n/d < Re < 0 for n >= 2d | no counterexample, all n <= 66, exact Routh test (`src/ehrhart/hypersimplex.py`). Open as far as found |
| 2612.29742, Conj. 6.6 | averaged matching polynomial is real-rooted | no counterexample, all connected graphs with 4 to 9 vertices; deleting any vertex even interlaces (`src/tanhpoly/`). A proof candidate is mentioned in trureturing issue 46279 |
| 0906.1126 | colouring squares of products of two cycles | settled by others: true except (7,11) |
| 2303.17804 | triangular realisations of degree sequences | being worked on by others; not tested |

Untested, uncovered and finite: 1902.02575 (tripartite graphs and Seidel spectrum), 2202.05897 (Rudin-Shapiro autocorrelations), 1012.2928 (uncoverings by spanning trees),
2612.18870 (bonsai trees), 1609.09684 (planar triangulations), 1602.00935 (tournaments), 1308.6139 (self-complementary graphs), 1712.08666 (Euler numbers mod q).
