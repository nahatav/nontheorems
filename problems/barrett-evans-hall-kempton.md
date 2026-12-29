# Algebraic connectivity and far vertices (Barrett, Evans, Hall, Kempton)

## Statement

### Source

W. Barrett, E. Evans, H. T. Hall and M. Kempton, *New conjectures on algebraic connectivity and the Laplacian
spread of graphs*, [arXiv 2201.04225](https://arxiv.org/abs/2201.04225). Conjecture 1 was listed as open in
google-deepmind/formal-conjectures (`Arxiv/2201.04225`).

- *Conjecture 1.* Let D(G) be the vertices of eccentricity at least 3 and k = |D(G)|/2. Then
  λ₂(G) ≥ f_n(k) = (n − k + 1 − √((n − k + 1)² − 4(n − 2k)))/2. The paper proves it for diameter at most 2 and at least 5,
  for trees, and for the families G(r, i, j), where i = j gives equality. It would give a new proof of the Laplacian
  spread conjecture and the optimal bound max{λ₂(G), λ₂(Gᶜ)} ≥ 2 − √2.
- *Conjecture 2.* Among graphs G with diameter 3 whose complement also has diameter 3, λ₂(G) + λ₂(Gᶜ) is smallest for
  the dandelion G(0, 1, n − 3) and its complement.

## What is known

Checked 28 December 2026: Both are settled by others: Conjecture 1 by S. Brown (Palomar registry PALOMAR-2026-12-24-000023, December 2026, in Lean), and the conjecture on λ₂(G) + λ₂(Ḡ) by Q. Chen, J.-M. Guo and Z. Wang ([arXiv 2611.40927](https://arxiv.org/abs/2611.40927), 30 November 2026), with all equality cases.

## What we checked

`src/laplacian/bekh.c`: every connected graph of diameter 3 or 4 for Conjecture 1, and every graph with
diameter 3 and complement diameter 3 for Conjecture 2, using λ₂(Gᶜ) = n − λ_max(G). Ties count when they are within 1e-9.

| n | Conjecture 1: diameter 3 or 4 | equality | Conjecture 2: both diameters 3 | ties with the dandelion |
|---|---|---|---|---|
| ≤ 9 | 174,900 | 97 | 102,311 | 414 |
| 10 | 7,558,634 | 275 | 4,135,644 | 2,088 |
| 11 | 636,104,972 | 1,252 | 324,710,970 | 24,692 |

No violation of either conjecture. Many graphs tie, since adding edges between pendant twins leaves λ₂ unchanged.

### Larger graphs: twin blow-ups
`src/laplacian/bekh_blowup.py` tests Conjecture 1 far beyond 11 vertices on one structured family. Take a connected
template of diameter 3 or 4 on 4 to 7 vertices and replace each vertex by a clique or an independent set of any size,
joining the classes of adjacent template vertices completely. The paper's tight families G(r, i, i) are of this kind.
The Laplacian spectrum of such a graph is that of a small quotient matrix plus one known eigenvalue per class, so each
graph costs one eigenvalue problem of order at most 7. The formula was checked against direct computation on 200
explicit graphs.

- Random sizes: 762,048 blow-ups of all 527 templates, with every choice of clique or independent class and up to 90
  vertices. No violation; many exact ties.
- Optimised sizes: from 16 starting points per template, a local search over class sizes up to 200 vertices tried to
  push λ₂ − f_n(k) below zero. No violation. The closest graphs have 200 vertices, 199 of them far (k = 99.5), and stay
  above the bound by 9.8 × 10⁻⁵, about 1% of f_n(k) ≈ 0.0099.
Unreviewed.
