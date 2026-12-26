# Greedy colouring of graphs without induced C4 (Zaker, arXiv 1605.04267, Conjecture 1)

## Statement

If G has no induced C4, its Grundy (first-fit) number is at least min degree + 1.

## What is known

### Already refuted by others

, for every sufficiently large degree r: arXiv 2612.32930 (20 December 2026), random subgraphs of biaffine planes, order below 512 r^2.
That paper gives no explicit graph and no explicit r. The conjecture is known for minimum degree at most 4, and at degree 5 for girth at least 8 (as reported there).
Question looked at here: is there an explicit small counterexample? None found.

| Search | Range | Result |
|---|---|---|
| All connected graphs, min degree >= 5 | 7 to 10 vertices | none (212 graphs without induced C4) |
| Replacing vertices by cliques (keeps the hypothesis) | all bases to 6 vertices, clique sizes 1-7; 7 vertices, 1-6; 8 vertices, 1-4; a quarter of 9 vertices, 1-3 | none in 154 million; about 26,000 are exactly tight |
| Point-line graphs of PG(2,q), q = 3,4,5,7,8,9; biaffine planes q = 4,5,7,8 | SAT | all reach degree + 1 |
| Hoffman-Singleton graph, its subgraphs of order 36, 40, 42; line graphs of PG(2,2), PG(2,3) incidence graphs | SAT | all reach degree + 1 |
| Random 5-regular graphs without C4, 34 and 40 vertices | 35 graphs | every vertex can take colour 6 |

The point-line graphs of planes should never fail: take the lines through a point x_j except one line y_j, and the points of y_j except x_j, as colour class j (idea only, conflicts between classes not worked out).
In a tree-like neighbourhood the conjecture holds, so a counterexample needs order well below 2^r, while avoiding C4 needs about 2r^2. Small degrees leave little room.

Code: `src/grundy/scan.cpp`, `src/grundy/blowup.cpp`, `src/grundy/sat.py` (colourings found are rechecked in Python), `src/grundy/randreg.py`.
