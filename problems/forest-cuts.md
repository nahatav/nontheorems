# Forest cuts in sparse graphs (arXiv 2409.17724)

## Statement

As formalised in google-deepmind/formal-conjectures, `Arxiv/2409.17724`, marked open: every graph on n
vertices with fewer than 3n − 6 edges has a *forest cut*, a set S of vertices that induces a forest and whose removal
leaves a disconnected graph. Source: V. Chernyshev, J. Rauch and D. Rautenbach, *Forest cuts in sparse graphs*,
[arXiv 2409.17724](https://arxiv.org/abs/2409.17724). The bound would be sharp: planar triangulations have 3n − 6 edges,
and in the octahedron every separator is a 4-cycle.

## What we checked

`src/forestcut/fcut.c` tries every vertex set, smallest first. A disconnected graph has the empty forest
cut, and a vertex of degree at most 2 has a forest cut around it (its neighbourhood), so beyond 10 vertices only
connected graphs with minimum degree at least 3 need testing. Controls (with the edge bound dropped): the octahedron and
K₅ have no forest cut, the wheel W₅ has one.

| n | connected graphs with m < 3n − 6 | without a forest cut |
|---|---|---|
| ≤ 9 | 211,899 | none |
| 10 | 7,085,140 | none (largest smallest forest cut: 5 vertices) |
| 11, minimum degree ≥ 3 | 110,499,502 | none (largest smallest forest cut: 5 vertices) |

| 12, minimum degree ≥ 4, at most 29 edges (partial) | 315,712,480 | none (largest smallest forest cut: 5 vertices) |

Unreviewed.
