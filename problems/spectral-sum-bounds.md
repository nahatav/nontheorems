# Two more spectral bounds: the signless Laplacian Brouwer bound and the second distance eigenvalue

Two related bounds on graph eigenvalues, checked exhaustively on small graphs. Both hold so far. The distance
Laplacian and distance signless Laplacian analogs of Brouwer's conjecture, which fail, are in
[distance-laplacian-brouwer.md](distance-laplacian-brouwer.md).

## 1. Signless Laplacian Brouwer bound (Ashraf, Omidi and Tayfeh-Rezaie 2013)

### Statement

For every graph with m edges and 1 ≤ k ≤ n, the sum of the k largest eigenvalues of Q = D + A is at most
m + C(k + 1, 2). R. Yuan and X.-D. Zhang ([arXiv 2609.31355](https://arxiv.org/abs/2609.31355), September 2026)
claim a proof. They also claim that equality holds only for k = 1, and only for a star K₁,ₐ or a triangle,
plus isolated vertices. That proof is recent and unrefereed, so the sharp equality claim is worth testing.

### What we checked

`src/remoteness/qb.c`, all graphs, connected or not: no violation and no equality outside the
stated cases for every graph with at most 9 vertices (274,668 at n = 9). As a control, `qb -l` (the Laplacian, which
is Brouwer's conjecture) finds Brouwer's known equality cases, such as K₆ at k = 5. All 12,005,168 graphs on 10 vertices:
no violation and no unexpected equality. The same holds for all 1,018,997,864 graphs on 11 vertices; the closest
non-equality case is 0.69 below the bound (k = 3).

## 2. Second largest distance eigenvalue (arXiv 1805.09661, Problem 4)

### Statement

For every connected graph on n vertices, λ₂(D) ≤ n/2 − 2, with equality iff G ≅ K_{n/2,n/2}. The
paper proves λ₂(D) ≤ n(d − 1)/2 − d for diameter d, which gives the bound for d = 2. So the open case is diameter ≥ 3.
Searched 25 December 2026 (web, arXiv): no later proof found.

### What we checked

`src/remoteness/d2b.c`, and a separate Python/numpy run that agrees: all connected graphs with
at most 9 vertices. No violation; equality only at K₂,₂, K₃,₃ and K₄,₄. The closest graph at odd n is 0.08 below the
bound at n = 9. All 11,716,571 connected graphs on 10 vertices: no violation, equality only at K₅,₅. All 1,006,700,565 connected graphs on
11 vertices: no violation; the closest is 0.068 below the bound.

### Local search beyond that

`src/remoteness/d2anneal.c`: simulated annealing on edge flips, restarting from random graphs and from perturbed K_{a,n−a}. In 20-second tests it finds the exhaustive optimum at n = 8 and 9 (excess −0.0826 at 9) and reaches equality at n = 12. 30-minute runs never exceed the bound: best excess −0.057 (n = 13), −0.050 (15), 0 (16, equality at K₈,₈), 0 (20,
K₁₀,₁₀), −0.030 (25) and 0 (30, K₁₅,₁₅).

### Diameter at least 3 (27 December 2026)

The odd-order near misses above are all K_{a,a+1}: its second distance eigenvalue is 2a − 1 − √(a² + a + 1), which
falls short of the bound by about 3/(8a) (−0.0574 at n = 13, −0.0498 at 15, −0.0300 at 25, as annealing found). But
K_{a,a+1} has diameter 2, the case the paper proves, so these near misses cannot become counterexamples.
`src/remoteness/d2_families.py` (floating point) looks at diameter 3 or more directly:

- K_{a,b} minus one edge, the closest family: short of the bound by about 2/a (−0.169 at a = b = 10, −0.0385 at 50,
  −0.00498 at 400), so it approaches the bound from below without reaching it.
- K_{a,b} minus a matching, minus a star, plus a pendant vertex, and minus random edge sets, for 3 ≤ a ≤ 25 and
  b = a, a + 1, a + 2: nothing closer than K_{a,b} minus one edge.
- Hill climbing over single edge flips that keep the diameter at least 3, from K_{a,b} minus an edge, plus a pendant
  vertex, and minus a perfect matching, for (a, b) = (5, 5) to (10, 11): every run ends at K_{a,b} minus an edge or
  at its starting point, never above the bound.

No counterexample. Among graphs of diameter at least 3 the bound seems to be approached only in the limit.
