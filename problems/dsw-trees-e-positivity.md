# Trees with a vertex of degree 4 are not e-positive (Dahlberg, She and van Willigenburg, 2020)

## Statement

Conjecture of S. Dahlberg, A. She and S. van Willigenburg, *Schur and e-positivity of trees and cut
vertices*, Electron. J. Combin. 27 (2020) P1.2 ([arXiv 1901.02468](https://arxiv.org/abs/1901.02468)): the chromatic
symmetric function of a tree with maximum degree at least 4 is not e-positive. They checked every tree with at most 12
vertices. E. Y. H. Li later checked every tree with at most 21 vertices ([arXiv 2503.09484](https://arxiv.org/abs/2503.09484),
Section 1, with SageMath; found on our recheck of 30 December 2026).

## What is known

### Known cases

Not e-positive if the tree has a vertex of degree at least 5 (Zheng for degree at least 6; Tom,
[arXiv 2409.12934](https://arxiv.org/abs/2409.12934)), if it is a spider of maximum degree 4, or if some vertex of degree
4 has no leaf neighbour (Tom). Further classes: Li and coauthors,
[arXiv 2503.09484](https://arxiv.org/abs/2503.09484). Checked 28 December 2026: the conjecture is also proved for
caterpillars (Tang, Wang and Wang, [arXiv 2610.39481](https://arxiv.org/abs/2610.39481), October 2026). The open
class: maximum degree 4, every degree-4 vertex adjacent to a leaf, not a spider and not a caterpillar.

## What we checked

`src/chromsym/treepos.c`. X_T = Σ_S (−1)^|S| p_type(S) over edge subsets (Stanley). For a tree the sign
depends only on the type, so a_λ is ± the number of ways to cut T into components of sizes λ, which a dynamic program over
the rooted tree counts. Each p_λ is expanded in the e-basis through Newton's identity, in exact integers. Trees come from
nauty's `gentreeg -D4` (maximum degree at most 4).
- Controls: the claw gives e(2,2) = −2. On every tree with at most 12 vertices the expansions equal those of
  `epos.c` (stable set partitions, an independent method); on every tree with at most 14 vertices the dynamic program
  equals the sum over all edge subsets. The proved classes (degree-4 vertex with no leaf neighbour, spiders) all come out
  not e-positive.

| n | trees with maximum degree 4 | open class | e-positive |
|---|---|---|---|
| ≤ 12 | (all trees; as in 2020) | | none with maximum degree ≥ 4 |
| ≤ 21 | (all trees; Li, 2025) | | none with maximum degree ≥ 4 |
| 14 | 1,306 | 1,129 | none |
| 16 | 7,949 | 6,653 | none |
| 17 | 19,796 | 16,246 | none |
| 18 | 49,503 | 39,841 | none |
| 19 | 124,438 | 98,095 | none |
| 20 | 314,086 | 242,510 | none |
| 21 | 795,930 | 601,561 | none |
| 22 | 2,024,287 | 1,497,453 | none |
| 23 | 5,165,846 | 3,738,806 | none |
| 24 | 13,224,666 | 9,362,774 | none |

The runs read every tree with maximum degree at most 4: 5,731,580 at 23 vertices and 14,490,245 at 24, the counts
given by Otter's formula (OEIS A000602). The 24-vertex run was split into 8 parts with `gentreeg -D4 24 i/8`. Unreviewed.
