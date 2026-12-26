# Foley–Hoàng–Merkel conjecture (2019)

## Statement

Every graph with no induced claw (K_{1,3}) and no induced net (a triangle with one pendant vertex at each
corner) has an e-positive chromatic symmetric function. This is Conjecture 22 of A. M. Foley, C. T. Hoàng and
O. D. Merkel, *Classes of graphs with e-positive chromatic symmetric function*, Electron. J. Combin. 26 (2019), P3.51
(arXiv 1808.03391); it is equivalent to their Conjecture 21 (a graph is strongly e-positive if and only if it is
(claw, net)-free). The authors checked every (claw, net)-free graph up to 9 vertices. A proof is claimed in
arXiv 2612.37998 (December 2026, with a Lean formalisation), which uses Vailaya's recent theorem that proper circular
arc graphs are e-positive. The proof is not checked here.

## What we checked

`src/chromsym/epos.c`.
- *The class.* Both properties are hereditary, and every connected graph has a vertex whose removal leaves it
  connected, so each connected (claw, net)-free graph on n vertices is a one-vertex extension of one on n − 1. The
  program extends every graph of the level below, keeping a new vertex's neighbourhood only if it has no independent
  triple and tests the claws and nets through the new vertex; nauty's `labelg` and `sort -u` remove isomorphic copies.
  Connected graphs suffice, since X_G is multiplicative over components. Up to 9 vertices the counts equal those from
  filtering every connected graph made by `geng` (5, 14, 49, 184, 811, 3932 for n = 4 to 9).
- *The function.* X_G is the sum over stable set partitions of the augmented monomials m̃_λ. The e-coefficients come out
  in exact integers by back-substitution through the 0-1 matrix counts M[μ][λ], which vanish unless λ ≤ μ′ and equal 1
  at λ = μ′. Controls: the claw gives e(2,2) = −2 and the net e(3,3) = −6, as in the paper; among all connected graphs,
  1, 4, 44, 374 and 6373 are not e-positive for n = 4 to 8.

| n | connected (claw, net)-free graphs | result |
|---|---|---|
| 4 to 9 | 4,995 | all e-positive (as reported in 2019) |
| 10 | 22,386 | all e-positive |
| 11 | 158,791 | all e-positive |
| 12 | 1,570,272 | all e-positive |
| 13 | 22,882,200 | all e-positive |

The 13-vertex run was split into four parts of 5,720,550 graphs each (every fourth line of the list). Consistent with the claimed proof. Unreviewed.
