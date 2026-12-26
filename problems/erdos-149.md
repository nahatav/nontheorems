# Erdős Problem 149 at maximum degree 4 (Erdős–Nešetřil strong edge colouring)

## Statement

A strong edge colouring gives different colours to any two edges that share a vertex or are joined by an
edge. Erdős and Nešetřil conjectured that 5Δ²/4 colours suffice for even Δ. For Δ = 4 this is 20; the C₅ blow-up with
two vertices per class needs exactly 20. Settled for Δ ≤ 3. For Δ = 4 the best bound is 21 (Huang, Santana, Yu,
[EJC 2018](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v25i3p31)). Lv, Li and Yu proved 20 suffices
when two vertices of degree 3 lie within distance 4, so a counterexample is close to 4-regular. We found no published
exhaustive check of small graphs.

## What we checked

`src/strongedge/sec.c` colours the square of the line graph with 20 colours by exact DSATUR and verifies
each colouring. A graph with at most 20 edges is trivially fine, so only graphs with at least 21 edges are read.
Controls: C₅ and the Petersen graph need 5; the C₅ blow-up needs 20 and is flagged when only 19 are allowed.

| n | connected graphs with Δ ≤ 4 and ≥ 21 edges | result |
|---|---|---|
| 11 | 5,705 | all 20-colourable |
| 12 | 1,032,644 | all 20-colourable |
| 13 | 37,111,262 | all 20-colourable |
| 14 | 326,056,550 so far (4 of 8 parts) | all 20-colourable; running |

Unreviewed.
