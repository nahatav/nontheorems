# Conjectures posed on arXiv in December 2026

Prior-work check for each: GitHub issues and Zenodo by arXiv number, before running anything.

## Stern Hankel determinants (Han, arXiv 2612.26228): no counterexample
H = det(s(i+j+l)) for 0 <= i,j < n, s = Stern's diatomic sequence. No earlier claim found.

| Conjecture | Paper's range | Range here |
|---|---|---|
| 5.1: l = 1, H = 0 only at n = 4 | n <= 1000 | n <= 8000 |
| 5.2: l = 2^a, H = 0 only at n = 3*2^a + 1 | a <= 4, n <= 1000 | a <= 11, n <= 8000 |
| 5.3: series x*G1, H = 0 only at n = 1 | n <= 600 | n <= 8000 |

Method (`src/dec2026/stern.cpp`): linear complexity profile modulo two primes near 2^31. A nonzero value modulo one prime proves H is nonzero, so the
nonvanishing half is rigorous for these ranges. The predicted zeros are zero modulo both primes; that half is checked exactly only for small n.
Checked against exact determinants for shifts 0-5, n <= 12, and against the paper's table for x*G1.

## Weighted graph associahedra (arXiv 2612.20745, Conj. 4.3): no counterexample, dropped
Claim: P_G(y) is magic positive for every graph G and all positive integer weights y. The authors verified all graphs on at most 7 vertices.
About 14,000 weight vectors on random graphs with 5 and 6 vertices (`src/dec2026/magic.py`, lattice counts checked against brute force): the smallest coefficients
occur at trees with nearly all weights 1, and move away from zero as n grows. The 7-vertex run produced no tests.

## Skipped
- arXiv 2612.29742, Conj. 6.6 (averaged matching polynomials are real-rooted): a proof candidate has been public since 21 December (the-omega-institute/trureturing issue 46279).
- arXiv 2611.38934, Conj. 10.1 (partition parity bias): a proof of a parity-bias conjecture of this type is on Zenodo, and a GitHub issue covers the even case.
- arXiv 2612.37690 (area/bounce procedure): verified by the author to n = 14, proof announced.

## Not yet examined
2612.32412 (total acquisition on the triangular grid), 2612.15484 (strong edge colouring of bipartite graphs, Ore-degree), 2612.21013 (toric dimers, e-positivity),
2612.18870 (bonsai trees determine a tree, checked to 26 vertices), 2611.39941 (p-adic valuation of A392714), 2612.11603 (gcd of central binomials).
