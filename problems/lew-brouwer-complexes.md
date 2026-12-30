# Lew's extensions of Brouwer's conjecture

## Statement

From A. Lew, [arXiv 2508.04209](https://arxiv.org/abs/2508.04209). Write $`\lambda_1 \ge \lambda_2 \ge \dots`$ for
eigenvalues, $`f_r(X)`$ for the number of $`r`$-dimensional faces of a simplicial complex $`X`$, and
$`d_1 \ge d_2 \ge \dots`$ for the degrees of a graph.

### Conjecture 1.5 (simplicial complexes)

For a simplicial complex $`X`$, $`1 \le r \le \dim X`$ and $`1 \le k \le f_{r-1}(X)`$,

```math
\sum_{i=1}^{k} \lambda_i\bigl(L_{r-1}^{+}(X)\bigr) \;\le\; f_r(X) + \binom{k}{2} + rk .
```

For $`r = 1`$ this is Brouwer's conjecture.

### Conjecture 7.1 (graphs)

For a graph $`G = (V, E)`$ with Laplacian $`L(G)`$ and $`1 \le k \le |V|`$,

```math
\sum_{i=1}^{k} \lambda_i\bigl(L(G)\bigr) \;\le\; |E| + \frac{k}{2} + \frac12 \sum_{i=1}^{k} \min\{d_i, k\}.
```

It implies Brouwer's conjecture. The paper adds that a signless version may hold as well; we test the same bound for
the signless Laplacian $`Q(G) = D + A`$.

## What is known

The case $`k = 1`$ of Conjecture 1.5 follows from a theorem of Fan, Wu and Wang (Proposition 7.4). The bound cannot be
improved: joining a simplex of $`r - 1`$ vertices to a graph that attains Brouwer's bound, such as a clique $`A`$ of
$`k`$ vertices joined to an independent set, gives equality (Proposition 7.3). Conjecture 7.1 was proposed after
computer experiments on small graphs; the paper does not say how far they went.

D. Garman (Zenodo [10.5281/zenodo.24672171](https://doi.org/10.5281/zenodo.24672171), from 30 November 2026;
github.com/BeaconLight-Research/alan-lew-conjecture-1-5) claims Conjecture 1.5 for $`r \in \{2, 3, 4, 5\}`$ and every
$`k`$, and for $`k \le 4`$ in every dimension, with the reductions formalised in Lean 4 and exact certificates for the
rest; it is not peer reviewed. This covers our checks of Conjecture 1.5 below, which are for $`r = 2, 3`$. Garman also
disproves the signless analogue of Conjecture 1.5 for complexes (in every dimension $`r \ge 2`$, from a complex with 10
triangles on 10 vertices at $`k = 2`$; github.com/BeaconLight-Research/spectral-graph-and-simplicial-theorems). For
graphs, Yuan and Zhang ([arXiv 2609.31355](https://arxiv.org/abs/2609.31355), September 2026) prove the signless
Brouwer-type bound $`\sum_{i \le k} \lambda_i(Q(G)) \le |E| + \binom{k+1}{2}`$ of Ashraf, Omidi and Tayfeh-Rezaie,
which is not the signless form of Conjecture 7.1 tested below. Conjecture 7.1 and its signless form are open as far as
we know (searched 30 December 2026).

## What we checked

The nonzero spectrum of $`L_{r-1}^+ = \partial_r \partial_r^{T}`$ equals that of $`\partial_r^{T}\partial_r`$, which
depends only on the $`r`$-faces, so for Conjecture 1.5 it is enough to try every set of $`r`$-faces
(`src/simplicial/lew_exhaust.py`). Controls: equality holds, to rounding, on joins of the split graphs above for
$`r = 2, 3`$, clique size up to 5 and independent set up to 6 (`src/simplicial/lew.py`).

| target | objects | count | violations |
|---|---|---|---|
| Conjecture 1.5, $`r = 2`$ | every set of triangles on 5 vertices | 1,023 | none |
| Conjecture 1.5, $`r = 3`$ | every set of tetrahedra on 5 vertices | 31 | none |
| Conjecture 1.5, $`r = 2`$ | every set of triangles on 6 vertices | 1,048,575 | none |
| Conjecture 1.5, $`r = 3`$ | every set of tetrahedra on 6 vertices | 32,767 | none |
| Conjecture 7.1 | every graph on 4 to 9 vertices | 288,259 | none |
| signless version | every graph on 4 to 9 vertices | 288,259 | none |
| Conjecture 7.1 | every graph on 10 vertices | 12,005,168 | none (619 with equality at some k; closest strict case 0.0039) |
| signless version | every graph on 10 vertices | 12,005,168 | none (14 with equality) |
| Conjecture 7.1 | every graph on 11 vertices | 1,018,997,864 | none (1,239 with equality at some k; closest strict case 0.0027) |
| signless version | every graph on 11 vertices | 1,018,997,864 | none (15 with equality; closest strict case 0.128) |
| Conjecture 7.1 | every threshold graph on 2 to 18 vertices | 262,142 | none |
| Conjecture 7.1 | every cograph on 2 to 16 vertices, by spectrum and degrees | 5,547,384 | none |

Equality in Conjecture 7.1 is common: 153 graphs on 8 vertices attain it at some k (the stars with isolated vertices
attain it at k = 1, where the bound reads μ₁ ≤ m + 1). The 10- and 11-vertex runs use `src/spectral/lew71.c`, which
agrees with `lew71.py` at 8 and 9 vertices; "closest strict case" is the smallest positive slack over all graphs and k.

The closest strict cases at 10 and 11 vertices share one shape: two adjacent hubs of degree n − 2 joined to every
vertex of a threshold core, each hub with a pendant vertex of its own. Apart from a pair of eigenvalues near
n − 1 and a pair near 1, their Laplacian eigenvalues are integers. Following this family with random
and structured cores (`src/spectral/lew71_family.py`), the smallest slack stays positive and decreases roughly like
n⁻³: 0.0039 at 10 vertices, 0.00034 at 20 and 0.000067 at 33. Varying the gadget (one to four hubs, up to three
pendant-like vertices attached to one or two hubs, empty or complete cores, 20,920 graphs up to 22 vertices,
`src/spectral/lew71_gadgets.py`) gives no negative slack. The bound is asymptotically tight along this family, but it
holds there. For a threshold graph the Laplacian spectrum
is the conjugate of its degree sequence (Merris), so there the check is exact integer arithmetic; the code confirms
this spectrum against numerical eigenvalues for every threshold graph to 8 vertices.

Of the 146 graphs on 8 vertices with equality at some $`1 < k < 8`$, 120 are threshold graphs and the rest are
cographs too (for example $`K_2`$ joined to $`3K_2`$). Every cograph has an integer Laplacian spectrum: a disjoint
union takes the union of the spectra, and the complement of a graph on $`n`$ vertices turns each nonzero eigenvalue
$`\mu`$ into $`n - \mu`$. Both sides of the inequality depend only on the spectrum and the degrees, so
`src/spectral/lew71_cographs.py` builds every cograph as that pair and checks it exactly. Its counts of distinct pairs
(24, 66 and 178 on 5, 6 and 7 vertices) agree with a direct enumeration of $`P_4`$-free graphs from `geng`. Equality
at a middle $`k`$ is common: 4,955 of the 123,384 pairs on 13 vertices.

At an equality complex of Conjecture 1.5, adding an $`r`$-face $`\tau`$ with $`\lVert P_k \partial\tau \rVert^2 > 1`$,
or removing one with $`\lVert P_k \partial\tau \rVert^2 < 1`$, would break the bound to first order ($`P_k`$ is the
projection onto the top $`k`$ eigenvectors of $`L_{r-1}^+`$). Over the joins of split graphs with $`r = 2, 3`$,
$`k \le 6`$, an independent set of up to 8 vertices and one spare vertex, the largest value for a face that could be
added is 0.867 and the smallest for a face that could be removed is 1.205, so no single-face change breaks it.

## Result

No counterexample. On 9 vertices, 308 graphs attain equality in Conjecture 7.1 and 12 in the signless version; on 6
vertices, equality is attained to rounding by some sets of triangles and of tetrahedra, as on 5. Unreviewed.
