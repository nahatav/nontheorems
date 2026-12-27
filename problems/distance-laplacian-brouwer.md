# Brouwer-type bounds for distance Laplacians

Three related statements bound U_r(G) or M_k(G), the sum of the r (or k) largest eigenvalues of the distance Laplacian
diag(Tr) − D or the distance signless Laplacian diag(Tr) + D, by W(G) + C(r + 2, 3), where W is the Wiener index.

## Statement

### Distance Laplacian (Zhou, Wang and Chai 2025)

Y.-W. Zhou, L.-G. Wang and Y.-R. Chai, *Brouwer type conjecture for the eigenvalues of distance Laplacian matrix of a
graph*, Comput. Appl. Math. 44 (2025), paper 138,
[doi:10.1007/s40314-025-03095-0](https://doi.org/10.1007/s40314-025-03095-0). We have not read this paper (the
publisher's site was down on 25 December 2026). Three later papers quote it:

- U. Mushtaq, S. Pirzada and S. Khan, Rev. Un. Mat. Argentina 69 (2026) 193–202,
  [doi:10.33044/revuma.5147](https://doi.org/10.33044/revuma.5147). The abstract says "Zhou et al. conjectured that,
  for all r = 2, …, n" the inequality holds; the introduction calls it "Problem 2: determine which connected graphs …
  satisfy" it.
- S. Huang, AIMS Math. 2026, [arXiv 2606.06945](https://arxiv.org/abs/2606.06945): "for any connected graph G".
- A. S. Alali, K. Rani, S. A. Mir and J. Nisar, AIMS Math. 11(5) (2026) 15199–15214,
  [doi:10.3934/math.2026625](https://doi.org/10.3934/math.2026625): "for any connected graphs G".

As quoted: for a connected graph G with distance Laplacian eigenvalues ∂₁ᴸ ≥ … ≥ ∂ₙᴸ = 0,
U_r(G) = ∂₁ᴸ + … + ∂_rᴸ ≤ W(G) + C(r + 2, 3).

### Uniform caterpillars (Alali, Rani, Mir and Nisar 2026, Theorem 3.2)

"Let C(n, k, ℓ) be a uniform caterpillar graph of order n and diameter at least six. Then for every integer r with
1 ≤ r ≤ n − 1", U_r ≤ W + C(r + 2, 3). Uniform means every internal spine vertex has exactly ℓ pendant vertices.

### Distance signless Laplacian (Alhevaz, Baghipur, Ganie and Pirzada 2021)

A. Alhevaz, M. Baghipur, H. A. Ganie and S. Pirzada, *Brouwer type conjecture for the eigenvalues of distance signless
Laplacian matrix of a graph*, Linear Multilinear Algebra 69 (2021) 2423–2440,
[doi:10.1080/03081087.2019.1679074](https://doi.org/10.1080/03081087.2019.1679074). The abstract (read on the
publisher's page) says they "propose a Brouwer-type conjecture for M_k(G)". As quoted by Mushtaq, Pirzada and Khan
(2026; Pirzada is an author of both papers): "If G is a connected graph of order n that is not a path, then
U_k(G) ≤ W(G) + C(k + 2, 3) for any k = 2, …, n", with U_k here the sum of the k largest eigenvalues of
diag(Tr) + D.

## What is known

- Huang notes the exceptions K₁,₃ (r = 2) and K₁,₄ (r = 3) to the distance Laplacian bound, and proves it for diameter-2
  graphs apart from these, for diameter ≤ D once n ≥ ⌈4(D + 1)³/9⌉, and for Δ = n − k once n ≥ N(k).
- Alhevaz et al. prove the signless version for diameter 1 and 2 and for k = n − 1, n.
- Prior work, searched 25 December 2026 (web, arXiv, the papers above): no mention of paths, combs or trees of larger
  diameter failing.

## What we checked

`src/remoteness/dlb.c` (C, BFS distances, Householder–QL eigenvalues) scans all connected graphs; `dlb -s` does the
signless version. `verify/check_dl_brouwer.py` (networkx, exact integer characteristic polynomials and rational
isolating intervals in sympy) proves each failure quoted below.

Distance Laplacian, all connected graphs:

| n | graphs | failing | trees among them | failing, by diameter |
|---|---|---|---|---|
| 4 | 6 | 2 | 2 | d2: 1 (K₁,₃), d3: 1 |
| 5 | 21 | 6 | 3 | d2: 1 (K₁,₄), d3: 4, d4: 1 |
| 6 | 112 | 19 | 5 | d3: 10, d4: 8 of 8, d5: 1 |
| 7 | 853 | 61 | 10 | d3: 10, d4: 41, d5: 9 of 9, d6: 1 |
| 8 | 11,117 | 213 | 19 | d3: 2, d4: 93, d5: 105, d6: 12 of 12, d7: 1 |
| 9 | 261,080 | 947 | 38 | d4: 124, d5: 629, d6: 180 of 180, d7: 13, d8: 1 |
| 10 (Δ ≤ 8) | 11,441,903 | 3,223 | 83 | d4: 26, d5: 1,065, d6: 1,876, d7: 239, d8: 16, d9: 1 |

Distance signless Laplacian, all connected graphs except paths:

| n | graphs | failing | trees among them |
|---|---|---|---|
| 4, 5 | 5, 20 | 0 | 0 |
| 6 | 111 | 6 | 2 |
| 7 | 852 | 16 | 6 |
| 8 | 11,116 | 61 | 11 |
| 9 | 261,079 | 231 | 21 |

Uniform caterpillars: every one of diameter at least six with ℓ = 1 to 4, a spine of up to 15 vertices and up to 4
leaves at each end of the spine (489 different trees).

## Result

### Distance Laplacian: fails as quoted

The smallest failure is the path P₄: its spectrum is 0, 6, 7 ± √5, so U₂ = 13 + √5 > W + 4 = 14. Every path Pₙ with
n ≥ 4 fails at r = n − 2. None of this contradicts Huang's or Mushtaq et al.'s theorems, which need n large compared
with the diameter: Huang's Δ = n − 2 theorem (n ≥ 10) holds for every connected graph on 10 vertices with Δ = 8, and
from n = 6 on all failures have diameter at least 3, as his diameter-2 theorem requires. Because failures are so
plentiful, the original paper may restrict the graphs or pose a "determine which graphs" problem. Until we read it,
this part refutes only the statement as others quote it.

### Uniform caterpillars: the theorem is false

The comb on 10 vertices (a spine of five vertices with one leaf at each) is a uniform caterpillar with ℓ = 1 and
diameter 6. It has W = 125, and U₆ exceeds W + C(8, 3) = 181 by more than 8.73. Of the 489 caterpillars checked, 16
fail, all with ℓ = 1 and a spine of 5 to 9 vertices; combs with 6 to 9 spine vertices fail by 10.11, 9.32, 5.45 and
1.89. The proof ends with "for sufficiently large n", which the statement omits. Reader page:
[notes/caterpillar-brouwer.md](../notes/caterpillar-brouwer.md).
The authors confirmed the error on 27 December 2026 and have submitted a corrigendum. They trace it to a result on
distance Laplacian eigenvalues taken from Zhou, Wang and Chai (2025).

### Distance signless Laplacian: false from 6 vertices

All failures have diameter at least 4 and fail at a middle k, never at k = n − 1 or n, as the paper's theorems require.
The largest excess on 6 vertices is the tree `E?qo`, a path on 5 vertices with a leaf added at the second-to-last
vertex: W = 32, and M₃ − W − C(5, 3) > 1.52. The six 6-vertex failures are proved exactly. Reader page:
[notes/distance-brouwer.md](../notes/distance-brouwer.md).

### Still to do

Read Zhou, Wang and Chai's exact statement and hypotheses before presenting the first part as a result. This matters
more now: the caterpillar authors trace their error to a result taken from that paper.

Unreviewed.
