# Erdős Problem 64 (Erdős–Gyárfás conjecture)

## Statement

Every graph with minimum degree at least 3 contains a cycle whose length is a power of 2. Open. Computer
searches show a counterexample has at least 24 vertices (D. Garcia, arXiv 2609.04686, September 2026: a
DRAT-certified SAT search shows every graph with minimum degree at least 3 on at most 23 vertices has a 4- or 8-cycle)
and a cubic one at least 30 (Markström, Royle); MathWorld reports
cubic graphs checked to 48 vertices (not confirmed here). Markström found cubic graphs on 24 vertices whose only
power-of-2 cycle length is 16. Proved for some classes (3-connected cubic planar, claw-free planar, diameter 2 for
lengths 4 or 8, arXiv 2508.19302); minimal counterexamples are mostly cubic (arXiv 2605.22844); 3-connected cubic graphs in the projective plane of
edge-width at least 48 (arXiv 2610.26403).

## What we checked

`src/erdosgyarfas/eg.c`: simulated annealing over connected cubic graphs on n vertices with
double-edge switches, minimising 1000·#C₄ + 30·#C₈ + #C₁₆ (exact counts by bounded DFS). A graph with no C₄, C₈ or C₁₆
is then searched for C₃₂ (and C₆₄ when n ≥ 64). Controls: cycle counts of K₄, the cube and the Petersen graph match.

| n | Result |
|---|---|
| 30 (1 min) | best: no C₄, 4 C₈, 36 C₁₆ |
| 60 (1 min) | best: no C₄ or C₈, 32 C₁₆ |
| 50 (2 h, 324 restarts) | best: no C₄ or C₈, 63 C₁₆ |
| 60 (2 h, 235 restarts) | best: no C₄ or C₈, 30 C₁₆ |
| 70 (2 h, 178 restarts) | best: no C₄ or C₈, 26 C₁₆ |
| 80 (2 h, 138 restarts) | best: no C₄ or C₈, 44 C₁₆ |
| 100 (2 h, 94 restarts) | best: no C₄ or C₈, 35 C₁₆ |
| 120 (2 h, 69 restarts) | best: no C₄ or C₈, 68 C₁₆ |

The search finds graphs whose only power-of-2 cycles are 16-cycles easily (as Markström did at 24 vertices); the
question is whether the 16-cycles can all be removed at some size. They could not here: the fewest left was 26, at 70
vertices. Edge switches on random cubic graphs seem a poor way to reach that; a structured family (for example graphs
with girth above 16, which then need to avoid 32-cycles) would be the next idea. Unreviewed.
