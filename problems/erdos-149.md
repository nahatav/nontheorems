# Erdős Problem 149 at maximum degree 4 (Erdős–Nešetřil strong edge colouring)

## Statement

A strong edge colouring gives different colours to any two edges that share a vertex or are joined by an
edge. Erdős and Nešetřil conjectured that 5Δ²/4 colours suffice for even Δ. For Δ = 4 this is 20; the C₅ blow-up with
two vertices per class needs exactly 20. Settled for Δ ≤ 3. For Δ = 4 the best bound is 21 (Huang, Santana, Yu,
[EJC 2018](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v25i3p31)). Lv, Li and Yu proved 20 suffices
when two vertices of degree 3 lie within distance 4, so a counterexample is close to 4-regular.

James-Software/erdos-149 on GitHub (November 2026) proves reductions in Lean 4 (for example, minimum degree at least
3) and, under those reductions, reports an exhaustive search that excludes minimal counterexamples on at most 17
vertices, and degree-3 ones on at most 18. That covers more than our search below. We found it on 28 December 2026;
an earlier version of this page said no exhaustive check had been published.

## What we checked

`src/strongedge/sec.c` colours the square of the line graph with 20 colours by exact DSATUR and verifies
each colouring. A graph with at most 20 edges is trivially fine, so only graphs with at least 21 edges are read.
Controls: C₅ and the Petersen graph need 5; the C₅ blow-up needs 20 and is flagged when only 19 are allowed.

| n | connected graphs with Δ ≤ 4 and ≥ 21 edges | result |
|---|---|---|
| 11 | 5,705 | all 20-colourable |
| 12 | 1,032,644 | all 20-colourable |
| 13 | 37,111,262 | all 20-colourable |
| 14 | 646,541,804 | all 20-colourable |

Connected 4-regular graphs only, at larger sizes: all 805,491 on 15 vertices, 8,037,418 on 16 and 86,221,634 on 17
have a strong edge colouring with 20 colours. The totals match the counts of connected 4-regular graphs in OEIS
A006820. Non-regular graphs with maximum degree 4 on 15 to 17 vertices were not checked by us.

Unreviewed.
