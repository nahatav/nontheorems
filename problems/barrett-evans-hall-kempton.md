# Algebraic connectivity and far vertices (Barrett, Evans, Hall, Kempton)

## Statement

### Source

W. Barrett, E. Evans, H. T. Hall and M. Kempton, *New conjectures on algebraic connectivity and the Laplacian
spread of graphs*, [arXiv 2201.04225](https://arxiv.org/abs/2201.04225). Conjecture 1 is open in
google-deepmind/formal-conjectures (`Arxiv/2201.04225`).

- *Conjecture 1.* Let D(G) be the vertices of eccentricity at least 3 and k = |D(G)|/2. Then
  λ₂(G) ≥ f_n(k) = (n − k + 1 − √((n − k + 1)² − 4(n − 2k)))/2. The paper proves it for diameter at most 2 and at least 5,
  for trees, and for the families G(r, i, j), where i = j gives equality. It would give a new proof of the Laplacian
  spread conjecture and the optimal bound max{λ₂(G), λ₂(Gᶜ)} ≥ 2 − √2.
- *Conjecture 2.* Among graphs G with diameter 3 whose complement also has diameter 3, λ₂(G) + λ₂(Gᶜ) is smallest for
  the dandelion G(0, 1, n − 3) and its complement.

## What we checked

`src/laplacian/bekh.c`: every connected graph of diameter 3 or 4 for Conjecture 1, and every graph with
diameter 3 and complement diameter 3 for Conjecture 2, using λ₂(Gᶜ) = n − λ_max(G). Ties count when they are within 1e-9.

| n | Conjecture 1: diameter 3 or 4 | equality | Conjecture 2: both diameters 3 | ties with the dandelion |
|---|---|---|---|---|
| ≤ 9 | 174,900 | 97 | 102,311 | 414 |
| 10 | 7,558,634 | 275 | 4,135,644 | 2,088 |
| 11 | 636,104,972 | 1,252 | 324,710,970 | 24,692 |

No violation of either conjecture. Many graphs tie, since adding edges between pendant twins leaves λ₂ unchanged.
Unreviewed.
