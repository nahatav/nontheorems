# Spectral conjectures that resisted an AI campaign (Cazenave, arXiv 2611.03879, Section 10)

**Source.** T. Cazenave, *Lemmas and Conjectures in Spectral Graph Theory*, arXiv 2611.03879 (Nov–Dec 2026). From a corpus
of 305,755 generated conjectures, the report lists statements that survived annealing, an SMT prover and a ladder of
language models. Among them:

- **N2** E ≥ 2(n − α) (E the energy; Conjecture 20 of Liu and Ning's survey; a proof was announced in July 2026);
- **N2b** LE ≥ 2(n − α) (LE the Laplacian energy);
- **C21s** E ≥ n − 1 + δ when the adjacency matrix is non-singular;
- **CH** R ≥ rad + √2 − 3/2 (R the Randić index; the Caporossi–Hansen conjecture, long studied).

**Authors' checks.** N2, N2b: all connected graphs with n ≤ 9, structured families up to 60 vertices, annealing up to 16.
C21s: connected graphs with n ≤ 11. CH: n ≤ 9 in this report (earlier literature goes further).

**Our checks.** `src/spectral/caz_survivors.cpp` (Jacobi eigenvalues, exact independence number and radius) reproduces
the tight cases for n ≤ 9.
- n = 10 (25 Dec 2026): all 11,716,571 connected graphs, no violation of any of the four. N2 and N2b are tight (slack 0).
- n = 11 (25 Dec 2026): all 1,006,700,565 connected graphs, no violation of any of the four (no slack below -1e-7).
  Minimum slack over the five shards: N2 0, N2b 0, C21s 0, CH 0.356. So N2, N2b and C21s are tight at n = 11 (equality to
  float precision), as N2 and N2b were at n = 10. The equality graphs were not stored, so their exact values are not rechecked here.

**Prior work.** For CH, see the literature on the Caporossi–Hansen conjecture before claiming anything. N2b at n ≥ 10
appears not to have been checked before.

**Families sweep calibrated (25 Dec 2026).** `graphcheck --families 260` on the report's false example R <= diam * mu1 finds
the complete binary tree with 255 vertices (R = 116.05, as reported) and also the complete 5-ary tree of depth 3
(156 vertices), among 14,109 family members, in about 7 minutes.

**CH on structured families (25 Dec 2026).** The first families sweep (up to 260 vertices) flagged only even paths, where
R = rad + sqrt(2) - 3/2 holds with equality: R(P_n) = (n-3)/2 + sqrt(2) and rad = n/2. The flags came from floating-point
rounding; comparisons involving approximate invariants now allow a relative tolerance of 1e-9 (with a test). Rerun: none of the
14,109 family members up to 260 vertices violates CH.
