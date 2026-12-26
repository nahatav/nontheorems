# The pineapple and Laplacian energy (arXiv 2609.06442)

## Statement

### Source

S. A. Mojallal, *A proof of the maximum Laplacian energy conjecture for connected graphs via a sharp
eigenvalue-sum bound*, arXiv 2609.06442v1, 6 September 2026. Not yet refereed.

## What is known

### Prior work

25 Dec 2026: the paper is the only source found for the bound; the VDJT conjecture had been checked by its
authors on small graphs.

## What we checked

### Claims tested

Let S_k(G) be the sum of the k largest Laplacian eigenvalues of a connected graph G of order n and size m,
and PA_{n,ω} the pineapple (a clique K_ω with n − ω pendant vertices at one clique vertex).

1. *Theorem (the eigenvalue-sum bound).* For n/2 < k ≤ n − 2,
   S_k(G) ≤ (2k/n) m + (2(n − k)/n) M_{n,k} − (n − k − 1), where M_{n,k} = C(k+1, 2) + n − k − 1,
   with equality for PA_{n,k+1}.
2. *The conjecture of Vinagre, Del-Vecchio, Justo and Trevisan, as strengthened there.* PA_{n, 1+⌊2n/3⌋} maximises the
   Laplacian energy LE(G) = Σ |μ_i − 2m/n| over connected graphs of order n, uniquely for n > 4.

A false lemma in a claimed proof would show up as a small graph that breaks claim 1, or as a graph that ties or beats the
pineapple in claim 2.

(`src/remoteness/lek.c`: Laplacian spectrum, every k in range, tolerance 1e-9, and every equality case):
all connected graphs with 4 to 9 vertices. There are no violations of claim 1, and every equality is the pineapple. For claim 2,
the pineapple is the unique maximiser for n = 5 to 9, and at n = 4 it ties with two other graphs, as the n > 4 condition
allows. At 10 vertices (all 11,716,571 connected graphs) claim 1 holds, its only equality cases are the pineapple, and
the pineapple PA₁₀,₇ is the unique maximiser of Laplacian energy (32.4). At 11 vertices (all 1,006,700,565 connected graphs) claim 1 holds and the pineapple PA₁₁,₈ is the unique maximiser
(Laplacian energy 39.09; the next best is 38.55).
