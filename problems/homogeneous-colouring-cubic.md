# Homogeneous colourings of cubic graphs (Lužar and Soták)

**Statements.** A *k-homogeneous colouring* is a proper vertex colouring in which exactly k colours appear in the
open neighbourhood of every vertex. Some cubic graphs have no 2-homogeneous colouring, and every bipartite cubic graph
has one with at most 4 colours (Hao, Liu and Romaniello, [arXiv 2611.16649](https://arxiv.org/abs/2611.16649)).
B. Lužar and R. Soták ask, as Problems 5.1 and 5.2 of the 33rd Workshop on Cycles and Colourings
([arXiv 2511.02892](https://arxiv.org/abs/2511.02892), both open in google-deepmind/formal-conjectures):
- **5.1** If a cubic graph has a 2-homogeneous colouring, does it have one with at most 4 colours?
- **5.2** Are there only finitely many connected bridgeless cubic graphs without a 2-homogeneous colouring?

A cubic graph needing 5 or more colours would answer 5.1 in the negative. Problem 5.2 cannot be settled by a finite
search, but the list of exceptions by order shows whether they thin out.

**Check here.** `src/colouring/homcol.c` finds the least number of colours by backtracking (colours introduced in order,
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

No cubic graph to 16 vertices needs 5 colours. 18, 20 and 22 vertices are queued. Unreviewed.
