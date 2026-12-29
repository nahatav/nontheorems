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

### Cubic vertex-transitive graphs, 29 December 2026

For a vertex-transitive graph it is enough to look for cycles through one vertex. `src/erdosgyarfas/egc.c` did this
for all 111,360 connected cubic vertex-transitive graphs to 1280 vertices (the Potočnik–Spiga–Verret census). Of
these, 5,756 have a 4-cycle, 16,624 have an 8-cycle but no 4-cycle, and 88,880 have a 16-cycle as their first
power-of-2 cycle. Exactly 100 have no 4-, 8- or 16-cycle, and every one of those has a 32-cycle. A second program
(networkx `simple_cycles` with a length bound, on the ball of radius 8) confirmed the 100. This repeats a result of
J. J. Gebendorfer (Zenodo, [doi:10.5281/zenodo.18631619](https://doi.org/10.5281/zenodo.18631619), 13 February
2026), who found the same 100 graphs. It is not new. A. Marszałek's Machina Mundi collection (Zenodo,
[doi:10.5281/zenodo.25737575](https://doi.org/10.5281/zenodo.25737575)) also reports the census to 1280 vertices, and
the census of cubic symmetric (arc-transitive) graphs to 10,000 vertices.

`src/erdosgyarfas/eg6.c` then ran on all 1,939,864 cubic Cayley graphs to 5000 vertices in the graphsym.net lists
(2,499 files, one per even order from 4 to 5000). Each one has a cycle of length 4, 8, 16 or 32 through vertex 0:
39,585 have a 4-cycle, 185,799 an 8-cycle but no 4-cycle, 1,694,924 a 16-cycle first, and 19,556 a 32-cycle first.
None needed 64, no search ran out of budget, and every graph read was connected and cubic. We found no earlier check of
all cubic Cayley graphs from 1282 to 5000 vertices; the arc-transitive ones among them are inside Marszałek's census,
and C. Kwok (Zenodo, [doi:10.5281/zenodo.25749060](https://doi.org/10.5281/zenodo.25749060)) treats the special
families Cay(PSL₂(p), {A, A⁻¹, S}). This is a record extension, not a counterexample. A second program,
`src/erdosgyarfas/eg7.c` (new sparse6 parser, iterative search from a start vertex that changes from graph to graph,
every cycle checked edge by edge), gave the same counts file by file and the same list of 19,556 graphs that need 32,
and networkx re-read 3,584 sampled graphs and confirmed their cycles.
