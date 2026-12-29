# Homogeneous colourings of cubic graphs (Lužar and Soták)

## Statement

A *k-homogeneous colouring* is a proper vertex colouring in which exactly k colours appear in the
open neighbourhood of every vertex. Some cubic graphs have no 2-homogeneous colouring, and every bipartite cubic graph
has one with at most 4 colours (Hao, Liu and Romaniello, [arXiv 2611.16649](https://arxiv.org/abs/2611.16649)).
B. Lužar and R. Soták ask, as Problems 5.1 and 5.2 of the 33rd Workshop on Cycles and Colourings
([arXiv 2511.02892](https://arxiv.org/abs/2511.02892), both listed as open in google-deepmind/formal-conjectures when we took them up):
- 5.1 If a cubic graph has a 2-homogeneous colouring, does it have one with at most 4 colours?
- 5.2 Are there only finitely many connected bridgeless cubic graphs without a 2-homogeneous colouring?

A cubic graph needing 5 or more colours would answer 5.1 in the negative. Problem 5.2 cannot be settled by a finite
search, but the list of exceptions by order shows whether they thin out.

## What is known

Checked 28 December 2026: Both problems are claimed proved in Lean in [hexagon 2612.08707](https://hexagonmath.org/abs/2612.08707) (26 December 2026; code at github.com/purritolover/two-homogeneous-cubic). The work is marked as AI-generated, with human review pending, and the finiteness theorem gives no explicit bound.

## What we checked

`src/colouring/homcol.c` finds the least number of colours by backtracking (colours introduced in order,
each neighbourhood checked as it fills), or proves that no 2-homogeneous colouring exists. Connected cubic graphs come
from nauty's `geng -d3 -D3`; the counts match OEIS A002851. Controls: K₄ has none (its neighbourhoods are triangles);
K₃,₃ needs exactly 4 colours.

| n | connected cubic | least colours 3 | 4 | ≥ 5 | none (bridgeless) |
|---|---|---|---|---|---|
| 4 | 1 | 0 | 0 | 0 | 1 (1): K₄ |
| 6 | 2 | 1 | 1 | 0 | 0 |
| 8 | 5 | 2 | 3 | 0 | 0 |
| 10 | 19 | 8 | 8 | 0 | 3 (3) |
| 12 | 85 | 62 | 22 | 0 | 1 (0) |
| 14 | 509 | 400 | 104 | 0 | 5 (1) |
| 16 | 4,060 | 3,169 | 871 | 0 | 20 (1) |
| 18 | 41,301 | 36,626 | 4,561 | 0 | 114 (0) |
| 20 | 510,489 | 475,463 | 34,187 | 0 | 839 (0) |
| 22 | 7,319,447 | 6,935,025 | 376,808 | 0 | 7,614 (1) |

No cubic graph to 22 vertices needs 5 colours, so Problem 5.1 holds that far.

### Bridgeless exceptions (Problem 5.2)

The connected bridgeless cubic graphs without a 2-homogeneous colouring found
so far, each confirmed by `verify/check_homogeneous_cubic.py` (a separate Python search, most-constrained vertex first,
with brute force over all 4-colourings up to 10 vertices):

| graph6 | n | triangles | girth | edge-connectivity |
|---|---|---|---|---|
| `C~` (K₄) | 4 | 4 | 3 | 3 |
| ``I?`bM_we?`` | 10 | 3 | 3 | 2 |
| ``I?`amQoM?`` | 10 | 2 | 3 | 3 |
| ``I?`c]`oM?`` | 10 | 1 | 3 | 3 |
| `M?AAD?oqAa@cI_D_?` | 14 | 0 | 5 | 3 |
| `O??CAA_EDCKOPOCWB_?W_` | 16 | 3 | 3 | 2 |
| `U??????_A?C?cCe?AaACOQ_?BG?Y?@H??_c??X??` | 22 | 3 | 3 | 2 |

None at 18 or 20 vertices, then exactly one at 22 (all 7,319,447 connected cubic graphs on 22 vertices checked).

### Where the 2-edge-cut exceptions come from

Let H be the triangular prism with one triangle edge deleted, attached by
the two ends of the deleted edge. In every valid colouring of H, its two outside neighbours get *different* colours
(the boundary patterns are computed exactly by `verify/homogeneous_gadget.py`). The 10-, 16- and 22-vertex exceptions
with a 2-edge cut are exactly K₄ with one, two or all three edges of one triangle replaced by H (checked with nauty
canonical forms). The proof is two lines: the three neighbours u, v, w of the fourth vertex are pairwise forced apart
(by an edge or by H), so that vertex sees three colours instead of two.

So an infinite family for Problem 5.2 would need 2-terminal gadgets of unbounded size that force their ends apart. The
two obvious ways to grow H lose this property: a chain of two or more copies, and H with any internal edge replaced
by H, both allow equal end colours (same script). The search data agree: a bridgeless forcing gadget on s vertices
would give an exception on 4 + s vertices, and there are no bridgeless exceptions at 12, 18 or 20. This is evidence
for a positive answer to 5.2, not a proof. Unreviewed.
