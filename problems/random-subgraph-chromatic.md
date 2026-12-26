# Expected chromatic number of random subgraphs (arXiv 1811.02018, Conjecture 2): no counterexample

## Statement

Berkowitz, Devlin, Lee, Reichard, Townley, 2018. For p <= 1/2 and every graph G with chi(G) = k: E chi(G_p) >= E chi((K_k)_p).
Known. True for k < 4 and for planar G. The authors' numerical evidence is Mycielski graphs with k = 4, 5, 6 only.
Status, checked 24 December 2026. Open: GitHub code and issues, Zenodo, arXiv, web, and the two graph-theory-AI repositories (they treat Bukh's weaker question; no search on Conjecture 2).

## What is known

### Why it looked breakable

At p = 1/2 every odd cycle ties with K_3 exactly (E = 2), so graphs built from odd cycles start level with the complete graph.

## What we checked

### Exact search

E chi(G_p) never rises when an edge is removed, so only edge-critical k-chromatic graphs need testing. `src/randsub/expchi.cpp` counts the j-colourable edge
sets of each size exactly (integers, table of 2^e bits), then compares with K_k at p = 0.01, 0.02, ..., 0.50. (A grid, so this is not a proof for every p in between.)

| k | Edge-critical graphs tested (besides K_k) | Smallest excess over K_k at p = 1/2 |
|---|---|---|
| 4 | all with n = 6-10 (1, 2, 5, 21, 150) | 0.0718, `FQjRo`, n = 7, e = 11 |
| 4 | n = 11 with 18-23 edges (1,221) | 0.1004 |
| 4 | n = 12 with 20-21 edges (1,505); n = 13 with 21-22 edges (810) | 0.1109; 0.1299 |
| 5 | n = 7-9 (1, 2, 21); n = 10 with 22-28 edges (162); n = 11 with 24-25 edges (20) | 0.1432, `HQhTVh]`, n = 9, e = 19 |
| 6 | n = 8, 9 (1, 2); n = 10 with 27-28 edges (2) | 0.1626 |

No excess was negative at any grid point. Checks: K_4 gives 151/64, odd cycles give 2; the counts for k = 4, 5 match the published numbers of critical graphs as remembered.

### Large k (heuristic, not a proof)

Replace each vertex of a fixed graph R by a clique, scaled so that chi = k. For constant p both sides are about k / (2 log_b k), and the correction favours K_k, because
the cliques are smaller than k. For p = c/k with small c the question becomes whether such a blow-up has fewer triangles than K_k; C5, Petersen, Clebsch, Paley 13 and
triangle-free random graphs all have more. So no route to a counterexample is visible there either.
