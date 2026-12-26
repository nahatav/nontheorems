# Spectral radius against an induced subgraph with pendant edges (arXiv 2610.29048)

## Statement

### Source

*Proofs of Li, Wang and Guo's conjectures on (signless) Laplacian spectral radius*, arXiv 2610.29048v1
(October 2026), Theorem 1.3 and Theorem 1.5. Not yet refereed. The conjectures are Li, Wang and Guo (2026), Conjectures 1
and 2.

## What we checked

### Claims tested

For α in [−1, 1] let ρ_α(G) be the largest eigenvalue of D(G) + αA(G), so ρ₋₁ = μ (Laplacian) and
ρ₁ = q (signless Laplacian). Let H = G[S] be an induced subgraph with S nonempty, t = e(G) − e(H), and H_v^t the graph
H with t pendant edges added at v.

1. *Theorem 1.3.* ρ_α(G) ≤ max over v in S of ρ_α(H_v^t).
2. *Theorem 1.5.* If e(H) ≥ 1 and t ≥ 1, equality holds only when (i) G is H_v^t, for a maximising v, plus isolated
   vertices, or (ii) α = 1, t = 2, Δ(H) = 1 and G is H plus one vertex joined to both ends of a K₂ component (plus
   isolated vertices).

### Method

`src/remoteness/indsub.c`. Every graph G, including disconnected ones, every nonempty vertex set S, and
α ∈ {−1, −1/2, 0, 1/2, 1}. The t leaves of H_v^t are one cell of an equitable partition, so ρ_α(H_v^t) is the larger of 1
(for t ≥ 2) and the top eigenvalue of a symmetric quotient matrix of order |S| + 1. Every equality case with e(H) ≥ 1 and
t ≥ 1 is classified against (i) and (ii), and any other is printed.

All graphs with up to 8 vertices (12,346 at n = 8): no violation, and every equality case is of type (i) or (ii)
(n = 8: 14,916 and 126). At 9 vertices, 7 of 8 parts (216,166 graphs) show no violation and only type (i) and (ii)
equality cases; the last part is running.
