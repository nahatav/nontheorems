# Median eigenvalues under an average-degree bound (arXiv 2603.27434, Conjecture 6.4)

## Statement

### Source

H. Acharya, Z. Jiang and S. Zhang, *Bounds on median eigenvalues of graphs of bounded degree*,
[arXiv 2603.27434](https://arxiv.org/abs/2603.27434) (v1, March 2026), Conjecture 6.4. Found through the
OpenConjecture dataset.

For every real d ≥ 2, the median eigenvalues of any graph of average degree at most d are at most √(d − 1) in absolute
value. With the eigenvalues in decreasing order λ₁ ≥ … ≥ λₙ, the median eigenvalues are λₕ and λₗ with
h = ⌊(n + 1)/2⌋ and ℓ = ⌈(n + 1)/2⌉. The paper's graphs are simple and need not be connected: its own example of failure
for d in [1, 2) is a disjoint union of triangles and edges.

## What is known

The authors prove the maximum-degree version for the upper median and every d ≥ 3, and the lower median when the graph
is triangle-free, when d − 1 is a perfect square (Theorem 1.3, which already allows average degree), or when d ≥ 75.
Other work on the problem (arXiv 2502.13139, 2608.09353, and a computer-assisted extension of the lower bound to more
values of d posted on GitHub) treats maximum degree. Searched 27 December 2026 (web, arXiv, GitHub code and issues):
we found no counterexample to the average-degree version.

Searched again 28 December 2026 (Zenodo): K. Hu ([doi:10.5281/zenodo.25106438](https://doi.org/10.5281/zenodo.25106438),
11 December 2026) had already disproved Conjecture 6.4 with the same union of the Petersen graph and the rook's graph,
and with a connected 16-vertex, 39-edge graph (average degree 39/8, lower median −2), which we checked exactly. The
first refutation is his; we found the union on 27 December 2026.

## What we checked

### First checks, 25 December 2026

`src/spectral/median_avgdeg.cpp`: all graphs, connected or not, up to 9 vertices, with d set to the larger of 2 and the
average degree. No violation, but many graphs meet the bound exactly. `src/spectral/median_mixtures.py` tests every
two-component union of connected graphs up to 8 vertices, with any multiplicities.

For the lower median of an N-vertex graph to be at most −t, at least N/2 eigenvalues must be at most −t, and likewise on
the upper side; for a union these counts add up over the components, and isolated vertices only add eigenvalues 0. Over
all connected graphs with at most 8 vertices and every threshold t > 1 that occurs as an eigenvalue magnitude, no union
works. So the conjecture holds for every graph whose components each have at most 8 vertices.

### Larger components, 27 December 2026

`src/structured/library.py` builds 124,240 graphs up to 120 vertices: the House of Graphs collection to 18 vertices,
circulants, generalized Petersen, Kneser, Johnson, Hamming and Paley graphs, projective-plane incidence graphs,
products and coronas of small graphs, and line graphs, complements, double covers and Mycielskians of these.
`src/structured/screen.py` tests each one alone, padded with isolated vertices: none fails. Unions are a different
matter. For a threshold t, a component with n vertices, m edges and c eigenvalues at most −t contributes c − n/2 to the
count above and m − c(1 + t²) to the edge budget. Two components with opposite signs in the first can together satisfy
both conditions, and at t = 2 the House of Graphs collection supplies such a pair.

## Result

False for every d with 63/13 ≤ d < 5 (63/13 ≈ 4.846).

Take the disjoint union G of the Petersen graph and the 4 × 4 rook's graph K₄ □ K₄. The Petersen graph has 10 vertices,
15 edges and spectrum 3, 1⁵, (−2)⁴; the rook's graph has 16 vertices, 48 edges and spectrum 6, 2⁶, (−2)⁹. So G has
n = 26 vertices, 63 edges, average degree 63/13 ≈ 4.846, and characteristic polynomial

(x − 6)(x − 3)(x − 2)⁶(x − 1)⁵(x + 2)¹³.

The median eigenvalues are λ₁₃ = 1 and λ₁₄ = −2, since exactly 13 eigenvalues equal −2. With d = 63/13 the conjecture
asks for |λ₁₄| ≤ √(50/13) ≈ 1.961, and 2² = 4 > 50/13. The same holds for any d with 63/13 ≤ d < 5. At d = 5 the bound
is 2 and G meets it exactly, as Theorem 1.3 of the paper requires.

More generally, a copies of the Petersen graph and b copies of K₄ □ K₄ give a counterexample exactly when
a ≤ b < 5a/4: the first inequality puts half the eigenvalues at −2, the second keeps the average degree below 5. Among
unions of connected graphs with at most 20 vertices in our library, 26 vertices is the fewest we found.

Neither component fails alone: the Petersen graph has 4 of 10 eigenvalues at −2 and average degree 3, the rook's graph
9 of 16 and average degree 6. Joining the two components by any one of the 160 possible edges moves the lower median to
about −1.597, the two-edge joins we tried do no better, and our own search found no connected counterexample; Hu's
16-vertex graph (above) is one.

Exact check: `verify/check_median_union.py` (sympy), which also checks the family. Unreviewed.
