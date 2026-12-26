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

## Toric line conjecture (arXiv 2612.21013, Conj. 1.3): no counterexample

Claim: for r perfect matchings of a bipartite torus graph with a fixed overlay, the winding polynomial along a lattice line is e-positive. Proved for r = 2.
Prior work: a partial result for r = 3 (OpenRSI-Foundation/physics-commons issue 2007); no refutation found.
`src/dec2026/toric.cpp`: about 10.2 million random overlays (repeats possible) on twisted square and honeycomb tori, r = 3-6, at most 12 black vertices,
lines with up to 11 heights; plus 12 all-ones overlays. No negative coefficient. Control: the paper's cube, e1e2 + 9e3, reproduced.
(The first control used a different cube, drawn on the annulus, and gave e1e2 + 15e3; the drawing was wrong, not the counting.)

## Coloring channels: is the uniform sunflower always optimal? (arXiv 2612.27023, Conj. VII.14): no counterexample

Claim: among t distinct c-sets, 1/(smallest root of I(G,-z)) is largest exactly for the best uniform sunflower (G = pairs lying in a common set).
Open for t = 4, c >= 11; t = 5, c >= 5; t >= 6, c >= 3. No earlier claim found.
Why it looked breakable: the best core size is not an integer, so a profile between two core sizes might win.
`src/dec2026/sunflower.cpp`: annealing over all profiles for small t, and over profiles with at most 7 classes of interchangeable sets for larger t.
238 pairs (t,c), 230 of them open: t = 4 (c <= 45), 5 (c <= 34), 6-7 (c <= 14), 8-13 (c <= 9), 14-24 (c <= 7), 30 and 60 (c <= 14), 300 and 3000 (c <= 12).
The sunflower won every time. The closest rivals are sunflowers with one symbol moved (ratio up to 0.9989 at t = 60), so nothing is really near.
This is a heuristic search, not a proof for any pair. Check: `verify/check_sunflower.py`, direct count of independent sets, agrees to 13 digits on all 117 connected profiles.
A first run printed false "hits": sunflowers written with a symbol "shared" by one set. They are now excluded.

## Congruences for t̄(n) (Maity, Saikia, Talukdar, arXiv 2612.30124, Conj. 8.1-8.11): no counterexample

The function t̄(n) is defined by Σ t̄(n) qⁿ = f₃ / (f₁ f₂), with f_k = Π (1 − q^{km}). The paper states eleven families of
congruences, found with AI-assisted exploration, modulo powers of 2 and 3 and products such as 147, 245, 294, 1365, 2373 and 2877.
`src/dec2026/tbar.c` computes t̄(n) modulo M = 2²⁶·3²⁰·25 by integer additions only (1/f₂ by the pentagonal recurrence, then the
sparse f₃, then division by f₁); its first 21 terms agree with a separate Python series expansion.
`src/dec2026/tbar_check.py` tests every instance of every family with argument at most N.

| N | instances | failures |
|---|---|---|
| 3·10⁶ | about 655,000 | none |
| 2·10⁷ | 3,682,508 (8.1: 416,648; 8.4: 2,500,003; 8.11: 1,162; ...) | none |

No earlier check was found (GitHub code and issue search, 26 December). Unreviewed.

## Graded dimensions of cyclotomic KLR algebras (arXiv 2612.40405, Conj. 1 and 2): no counterexample

The graded dimension of R_e(d) is Σ_λ D_λ(q)², over partitions λ of d, where D_λ(q) is the graded count of standard tableaux
(Brundan-Kleshchev-Wang degree: addable minus removable nodes of the same residue below the removed node). Conjecture 1: these
are unimodal (log-concave for e = 2, with the paper's parity convention). Conjecture 2: for e = 2 every D_λ is log-concave, and
for e ≥ 3 so are hooks and two-row partitions (m, n) with m − n ≡ −1 (mod e). `src/dec2026/klr_grdim.py` reproduces the
paper's d = 5 value q⁻⁴ + 11q⁻² + 33 + 42q² + 25q⁴ + 7q⁶ + q⁸.

| e | d | failures |
|---|---|---|
| 2, 3, 6 | ≤ 40 | none |
| 4, 5 | ≤ 35 | none |

The e = 4 and 5 runs were stopped at d = 35 for memory. Unreviewed.

## Skipped

- arXiv 2612.29742, Conj. 6.6 (averaged matching polynomials are real-rooted): a proof candidate has been public since 21 December (the-omega-institute/trureturing issue 46279).
- arXiv 2611.38934, Conj. 10.1 (partition parity bias): a proof of a parity-bias conjecture of this type is on Zenodo, and a GitHub issue covers the even case.
- arXiv 2612.37690 (area/bounce procedure): verified by the author to n = 14, proof announced.

## Total acquisition on the triangular grid (arXiv 2612.32412)

False, but refuted by others a day earlier (rediscovered here at n = 23): see [triangular-acquisition](triangular-acquisition.md).

## Not yet examined

2612.15484 (strong edge colouring of bipartite graphs, Ore-degree), 2612.18870 (bonsai trees determine a tree, checked to 26 vertices; read, low priority: the invariants carry far more information than there are trees), 2611.39941 (p-adic valuation of A392714), 2612.11603 (gcd of central binomials; an odd-row counterexample is already public, formal-conjectures issues 11179 and 9803).
Added on 24 December: 2612.38194 (Lorentzian matrices, C(u_s) = 2^s), 2612.02839 (weighted burning, ceil(sqrt(n w_max)) rounds for trees), 2612.20358 (concurrence sum bound).
The line "no earlier claim found" that stood here rested on issue search only. GitHub code search (24 December) shows active work by others on
2612.15484 (lflowers01/bipartite-strong-edge-ore), 2612.18870 and 2612.02839 (rainwangphy/aftd), and 2612.20358 (DelicateNorman/pc-open-questions-20261216).
Only listings were found for 2612.38194 and 2611.39941. The same search also shows others working on 2612.27023, 2612.21013, 2612.26228 and 2606.21532; not read yet.
