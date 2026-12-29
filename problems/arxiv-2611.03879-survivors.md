# Spectral conjectures that resisted an AI campaign (Cazenave, arXiv 2611.03879, Section 10)

## Statement

### Source

T. Cazenave, *Lemmas and Conjectures in Spectral Graph Theory*, arXiv 2611.03879 (Nov–Dec 2026). From a corpus
of 305,755 generated conjectures, the report lists statements that survived annealing, an SMT prover and a ladder of
language models. Among them:

- N2 E ≥ 2(n − α) (E the energy; Conjecture 20 of Liu and Ning's survey; proved by Kumar and Pragada, arXiv 2607.19817, July 2026);
- N2b LE ≥ 2(n − α) (LE the Laplacian energy);
- C21s E ≥ n − 1 + δ when the adjacency matrix is non-singular;
- CH R ≥ rad + √2 − 3/2 (R the Randić index; the Caporossi–Hansen conjecture, long studied).

## What is known

### Authors' checks

N2, N2b: all connected graphs with n ≤ 9, structured families up to 60 vertices, annealing up to 16.
C21s: connected graphs with n ≤ 11. CH: n ≤ 9 in this report (earlier literature goes further).

### Prior work

For CH, see the literature on the Caporossi–Hansen conjecture before claiming anything. N2b at n ≥ 10
appears not to have been checked before.

## What we checked

### Our checks

`src/spectral/caz_survivors.cpp` (Jacobi eigenvalues, exact independence number and radius) reproduces
the tight cases for n ≤ 9.
- n = 10 (25 Dec 2026): all 11,716,571 connected graphs, no violation of any of the four. N2 and N2b are tight (slack 0).
- n = 11 (25 Dec 2026): all 1,006,700,565 connected graphs, no violation of any of the four (no slack below -1e-7).
  Minimum slack over the five shards: N2 0, N2b 0, C21s 0, CH 0.356. So N2, N2b and C21s are tight at n = 11 (equality to
  float precision), as N2 and N2b were at n = 10. The equality graphs were not stored, so their exact values are not rechecked here.

### Families sweep calibrated (25 Dec 2026)

`graphcheck --families 260` on the report's false example R <= diam * mu1 finds
the complete binary tree with 255 vertices (R = 116.05, as reported) and also the complete 5-ary tree of depth 3
(156 vertices), among 14,109 family members, in about 7 minutes.

### CH on structured families (25 Dec 2026)

The first families sweep (up to 260 vertices) flagged only even paths, where
R = rad + sqrt(2) - 3/2 holds with equality: R(P_n) = (n-3)/2 + sqrt(2) and rad = n/2. The flags came from floating-point
rounding; comparisons involving approximate invariants now allow a relative tolerance of 1e-9 (with a test). Rerun: none of the
14,109 family members up to 260 vertices violates CH.

### Study of N2b (LE ≥ 2(n − α)), 26 December 2026

### Where a counterexample could live

- On d-regular graphs LE equals the ordinary energy E, so N2b is N2 there (N2 was proved by Kumar and Pragada, arXiv 2607.19817, July 2026).
  Regular graphs are out.
- If LE ≥ E held, N2b would follow from N2. But Gutman's LE ≥ E fails for some graphs (Stevanović, Stanković and
  Milošević, 2009), so a counterexample has to be irregular, with LE well below E.
- Writing LE = 2 max_k (k·d̄ − s_k), where s_k is the sum of the k smallest Laplacian eigenvalues, shows what has to
  happen: every choice of k must leave s_k large.

### Families ruled out

- *Chains of t cliques K_k joined by single edges* (n = tk, α = t). Exactly LE − 2(n − α) = 4(t − 1)/k − 2S, with S
  the sum of the t smallest Laplacian eigenvalues; this was confirmed numerically for t ≤ 10, k ≤ 10. By Ky Fan's
  inequality, applied to the normalised clique indicators, S ≤ 2(t − 1)/k. So the slack is positive for every t and
  k, even though it tends to 0 like 1/k: near-tight but safe. This is a proof, not a search.
- *Threshold graphs*, whose Laplacian spectrum is the conjugate of the degree sequence (Merris), with α = 1 + the
  number of isolated steps: all threshold graphs to 20 vertices hold. The minimum slack, 0, is at K_n.
- *Complete multipartite graphs*, with Laplacian eigenvalues 0, n^(p−1) and (n − nᵢ)^(nᵢ−1): all of them to 60
  vertices hold. The slack is exactly 0 at every balanced K_{a,…,a}, so these and K_n are the equality graphs.

### Near the equality graphs

A counterexample close to an equality graph would be a small irregular perturbation
that lowers LE faster than 2(n − α). `src/spectral/n2b_perturb.py` tried every one- and two-edge edit of K_{a,…,a}
(2 ≤ p ≤ 8 parts, up to 40 vertices; two-edge edits sampled when there are more than 120 single edits). Every edit
raises the slack to between 1.2 and 3.4. The one exception is deleting a perfect matching from K₄, which gives
C₄ = K₂,₂, itself an equality graph. So the equality graphs are isolated: no other graph comes within about 2 of them.

### Study of C21s (E ≥ n − 1 + δ for non-singular A), 27 December 2026

`src/spectral/c21s_structured.py`, floating point. Equality holds at K_n, where E = 2(n − 1) and δ = n − 1, so a
counterexample has to be dense, with energy close to twice its order. Two vertices with the same neighbours make the
matrix singular, which rules out most graphs near K_n.

- *K_n minus a small graph.* G = K_n minus H, for every graph H with 1 to 8 edges and no isolated vertex (787 graphs), and
  every n up to 40: 9,788 non-singular graphs (15,883 others are singular). The smallest slack is 0.47, at n = 4 and 5,
  and it grows with n: about 2.0 at n = 10, 2.3 at 15, 2.4 at 20 and 2.6 at 40 (K_n minus a path on three vertices).
- *Complements of unions of small graphs.* G is the complement of a disjoint union of copies of 1 to 4 connected graphs on
  at most 5 vertices, up to 40 vertices: 3,586 non-singular connected graphs from 30,000 samples. Only K_n has slack 0;
  the next is 0.47.
- *Annealing* over all graphs of order 12, 14, 16 and 20 (9 runs of 20,000 steps each): the runs settle on sparse trees
  with slack 2.0 to 3.8 and never come near K_n.

So K_n looks like the only equality graph, and the slack of everything else stays above about 0.47. No counterexample.

## Result

No counterexample anywhere we can reach: every graph to 11 vertices, and three infinite families (one by
proof). The equality set is rigid. We expect N2b to be true and are not putting more compute into it; a proof would
probably go through Ky Fan's inequality on a well-chosen subspace, as for the clique chains. Code:
`src/spectral/n2b_families.py`, `src/spectral/n2b_perturb.py`.
