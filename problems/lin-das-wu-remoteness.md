# Remoteness and distance eigenvalues: three theorems of Lin, Das and Wu

## Statement

### Source

H. Lin, K. C. Das and B. Wu, *Remoteness and distance eigenvalues of a graph*, arXiv 1507.07083v1 (2015);
Discrete Appl. Math. 215 (2016), [doi:10.1016/j.dam.2016.07.018](https://doi.org/10.1016/j.dam.2016.07.018). The paper
proves two conjectures of Aouchiche and Hansen (ρ + ∂₃ > 0 for diameter at least 3, and ρ + ∂_{⌊7d/8⌋} > 0) and states
new bounds with their extremal graphs. Here ρ is the remoteness, d the diameter and ∂₁ ≥ … ≥ ∂_n the distance eigenvalues.

## What we checked

### Claims tested (`src/remoteness/ldw.c`, all connected graphs, tolerance 1e-9)

| Statement | Claim | All connected graphs to 11 vertices |
|---|---|---|
| Theorem 1.1(i) | d = 2 ⇒ ρ + ∂₃ ≥ (⌈n/2⌉ − 2)/(n − 1) − 1, equality iff complete bipartite | holds; no other equality |
| Theorem 3.2 | ρ + ∂_n ≤ −(d² − d)/(2(n − 1)), equality iff G ≅ K_n | the inequality holds, but **the star K_{1,n−1} also attains equality**, at every n |
| Theorem 3.6 | G ≇ K_n ⇒ ∂₁ − ρ ≥ (n − 1 + √((n − 1)² + 8))/2 − n/(n − 1), equality iff K_n − e | holds; no other equality |

### The star in Theorem 3.2

In D(K_{1,n−1}) the leaves span 2(J − I), so every vector on the leaves summing to zero is
an eigenvector for −2 (multiplicity n − 2). The other two eigenvalues are the roots of λ² − 2(n − 2)λ − (n − 1), namely
(n − 2) ± √(n² − 3n + 3), and the smaller one exceeds −2 because n > √(n² − 3n + 3) for n > 1. So ∂_n = −2. A leaf has
remoteness (1 + 2(n − 2))/(n − 1) = (2n − 3)/(n − 1). Hence ρ + ∂_n = −1/(n − 1), which equals the bound for d = 2. The
exhaustive search finds no other exception to the equality clause up to 11 vertices (1,006,700,565 graphs at 11). `verify/check_ldw_star.py` checks the
star exactly for n = 3 to 14. A minor slip in the equality clause; the published version has not been read (paywalled), so
it may already be corrected there. Unreviewed.
