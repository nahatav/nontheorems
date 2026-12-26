# The 1-2 conjecture (Przybyło and Woźniak, 2010)

## Statement

Every graph has weights w: V ∪ E → {1, 2} such that adjacent vertices u, v have different sums
w(v) + Σ w(e) over the edges e at v. Weights {1, 2, 3} suffice (Kalkowski); true for complete, 3-colourable and 4-regular
graphs. A full proof is claimed in arXiv 2506.14253 (2025, many revisions; not checked here). The related 1-2-3
conjecture is proved (Keusch 2024). We found no published exhaustive check of small graphs.

## What we checked

`src/onetwo/ot.c`: a random walk on conflicts, then a complete backtracking search over the edges if the
walk fails. Every weighting the backtracking returns is recomputed and verified. Connected graphs suffice, because
weightings of components combine.

| n | connected graphs | result |
|---|---|---|
| ≤ 8 | 12,113 | all have a weighting; backtracking alone (no random walk) also finds one for every graph |
| 9 | 261,080 | all have a weighting (backtracking alone also tested) |
| 10 | 11,716,571 | all have a weighting |
| 11 | 1,006,700,565 | all have a weighting (19 needed the backtracking search) |

Consistent with the claimed proof. Unreviewed.
