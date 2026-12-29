# Total colouring conjecture (Behzad 1965, Vizing 1964)

## Statement

The vertices and edges of any graph can be coloured with Δ + 2 colours so that adjacent vertices, adjacent
edges, and a vertex and its edges all get different colours. Open. Proved for Δ ≤ 5 (Kostochka) and for Δ ≥ 3n/4
(Hilton and Hind 1993), so a counterexample has Δ ≥ 6 and at least 9 vertices. We found no published exhaustive check of
small graphs. Checked 28 December 2026: Δ = 6 is claimed proved in hexagon 2612.00547 (December 2026, Lean).

## What we checked

`src/totalcol/tc.c` colours the total graph with Δ + 2 colours by exact DSATUR backtracking and verifies
every colouring it finds. Controls (`tc all`): K₄, C₄ and C₅ need Δ + 2, K₅ does not, matching the known values.

| n | Result |
|---|---|
| 8 | all 4,731 connected graphs with Δ ≥ 6 have a (Δ + 2)-total colouring |
| 9 | all 185,380 connected graphs with Δ ≥ 6 have one (the open range here is Δ = 6) |
| 10 | all 8,375,875 connected graphs with Δ = 6 or 7 (the open range) have one |
| 11 | all 869,368,023 connected graphs with Δ = 6, 7 or 8 (the open range) have one |

Together with the theorems above, this covers every graph with at most 11 vertices: components with fewer
vertices are covered by the smaller rows, Δ ≤ 5 is Kostochka's theorem and Δ ≥ 9 > 3n/4 is Hilton and Hind's. The
11-vertex run went through the 890,871,363 connected graphs with Δ ≤ 8 in 8 parts on the cloud machine, about 7 hours
in total. Unreviewed.
