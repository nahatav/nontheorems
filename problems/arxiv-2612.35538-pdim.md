# Probabilistic mixed metric dimension: is the cycle the unique minimiser? (arXiv 2612.35538, Conjecture 8.1)

## Statement

J. Geneson, *Probabilistic metric dimension of graphs*, arXiv 2612.35538v1, 20 Dec 2026, Conjecture 8.1.
For every connected graph G of order n ≥ 4, pdim_m(G) ≥ pdim_m(C_n), with equality only for G ≅ C_n.
Here landmarks are placed at independent uniformly random vertices, with repetition, and pdim_m(G) is the expected number of
placements until the landmark set resolves every vertex and every edge (mixed notion; d(s, uv) = min(d(s,u), d(s,v))).

## What is known

### Authors' evidence

Exhaustive computation over all connected graphs with 4 ≤ n ≤ 9. They note that the natural
coefficientwise argument fails, already at order 7 and at high levels for orders 2^d with d ≥ 5.

### Prior work

25 Dec 2026: GitHub code and issues for the paper number and the term; nothing beyond a paper-digest listing.

## What we checked

### Method

pdim_m(G) = Σ_k (N_k / C(n,k)) · n/(n−k), with N_k the number of non-resolving k-sets: the distinct landmarks
form a uniformly random k-set while the count is k, and the wait at size k is geometric with mean n/(n−k). `src/pdim/pdim.cpp`
computes, for each pair of elements, the set of vertices that tell them apart, keeps the inclusion-minimal ones, and counts
the vertex sets that miss one of them.

For n = 4 to 9 the cycle is the unique minimiser over all connected graphs, as the paper reports
(n = 9: 261,080 graphs, only C_9 reaches 5.05).

### n = 10 (25 December 2026)

All 11,716,571 connected graphs on 10 vertices, in six parts: the only graph with
pdim_m at or below pdim_m(C_10) = 4.4722222 (to within 1e-9) is C_10 itself. The conjecture holds for n ≤ 10.

### Question 8.6 (variance)

The paper asks which graphs minimise and maximise Var(M*), and suggests K_n and K_{1,n-1} are
the maximisers for the standard notion (both have variance Σ_{i=1}^{n-2} ni/(n-i)²). For all connected graphs with 9 and
10 vertices (`pdimv9`, `pdimv10_*`): in the standard notion the maximum is that value, attained by exactly two graphs
(35.6870906 at n = 10), and the minimiser is unique. The edge and mixed notions have other maximisers: for the edge notion at
n = 10 the maximum is 36.1215042, attained by exactly two graphs, neither of them K_n nor the star, and the mixed maximum
125.6870906 is shared by many graphs. This supports the suggestion for the standard notion at n ≤ 10.

### Larger graphs, Monte Carlo (27 December 2026)

`src/pdim/pdim_mc.py` estimates pdim_m by sampling landmark placements (1,500 runs per graph) and compares each graph
with a cycle of the same order, sampled the same way. Its exact value for C_10 agrees with the n = 10 search above. The
candidates were the generalized Petersen graphs with up to 80 vertices, paths, ladders, Möbius ladders, the circulants
C_n(1, 2), tadpoles, grids and tori, and the hypercubes Q_3 to Q_6, with 11 to 100 vertices. A second, independent
sample of each cycle, run alongside them, differs from the first by −0.12 to +0.04, which is the noise level. Every
candidate lies well above the cycle: the closest, the prisms GP(n, 1), lie 0.7 to 1.05 above it. The cycle's value
grows slowly, from about 4.6 at 12 vertices to about 4.95 at 64. This gives no sign of a counterexample among these
families.
