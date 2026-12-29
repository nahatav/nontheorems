# Strong Target Conjecture for graph pebbling (arXiv 2112.09753; Conj. 10 of arXiv 2504.10460): disproved by others

## Statement

For a connected graph G and a demand D (D(v) pebbles wanted at v), with t = |D| and s = number of vertices with D(v) > 0:
pi(G,D) <= pi_t(G) - (s - 1), where pi_t(G) = max over v of pi(G, t pebbles on v). The weak form drops the (s - 1).
A move removes 2 pebbles from a vertex and adds 1 to a neighbour; pi(G,D) is the least k such that every configuration of k pebbles can reach D.

## What is known

### Status, checked 28 December 2026

Disproved by William Lundberg ([hexagonmath.org/2612.08613](https://hexagonmath.org/2612.08613v2), December 2026),
reported to us in issue 1 of this repository. His graph J_9 has 92 vertices, 493 edges and diameter 10. Every placement
of 2,159 pebbles can deliver two pebbles to any one vertex, so pi_2(J_9) <= 2,159, but 240 pebbles on each of nine
sources (2,160 in all) cannot put one pebble on each of two vertices X and Y at once. So pi(J_9, e_X + e_Y) >= 2,161,
which breaks the weak form and hence the strong form. The paper also gives a 914-vertex example and three infinite
families. The proofs are formalised in Lean 4 ([github.com/wlundberg/target-pebbling-lean4](https://github.com/wlundberg/target-pebbling-lean4)):
its `Strong` predicate is pi(G,D) + s <= pi_t(G) + 1, the statement above, the refutation theorem uses no `sorry` and no
added axioms, and the repository's full Lean replay passed on 28 December 2026. We read the statements and checked these
points; we did not rebuild the Lean proof ourselves.

The counterexample is far beyond the graphs we searched (at most 9 vertices), so our search below is consistent with it.

### Status before that, checked 24 December 2026

Open. Known for trees, powers of paths, complete multipartite graphs and some diameter-2 classes.
1337isnot1337/solved-conjectures issue 311 is working on proofs (last update 23 December). No counterexample and no systematic search found in
GitHub issues, GitHub code, Zenodo, arXiv or the web.

## What we checked

### Exact search

`src/pebbling/target.cpp`: all minimal configurations that reach D (moves run backwards), then the largest configuration above none of them (branch and bound).

| Connected graphs | t | Demands with s >= 2 | Skipped | Failures, strong / weak |
|---|---|---|---|---|
| n = 3-6, all | 2, 3, 4 | all | 1 (n = 6, t = 4) | 0 / 0 |
| n = 7, all 853 | 2 | 17,892 | 1 | 0 / 0 |
| n = 7, all 853 | 3 | 65,296 | 5 | 0 / 0 |
| n = 7, all 853 | 4 | 167,475 | 28 | 0 / 0 |
| n = 8, all 11,117 | 2 | 310,408 | 31 | 0 / 0 |

"Skipped" counts graphs or demands over the size cap (60,000 minimal configurations, or more than about 125 pebbles on one vertex); those are NOT checked.
The bound is met with equality often (about one demand in ten to one in five), so it is sharp, but nothing exceeds it.

Checks: `verify/check_pebbling.py` (forward play from the definition) agrees on 150 random cases, n = 3-5; C5 = 5, C7 = 11, P5 = 16, Q3 = 8 reproduced.

n = 9, t = 2: a random 320 of 400 parts, stopped early: 169,700 graphs, 6,094,224 demands, 416 skipped, no failure.

## Result

No counterexample in the range we searched; the conjecture was disproved by Lundberg on a 92-vertex graph.
