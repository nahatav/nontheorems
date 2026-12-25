# A distance Laplacian analog of Brouwer's conjecture

**Source.** Y.-W. Zhou, L.-G. Wang and Y.-R. Chai, *Brouwer type conjecture for the eigenvalues of distance Laplacian
matrix of a graph*, Comput. Appl. Math. 44 (2025), paper 138,
[doi:10.1007/s40314-025-03095-0](https://doi.org/10.1007/s40314-025-03095-0). **We have not read this paper** (the
publisher's site was down on 25 December 2026). The statement below is how three later papers quote it:
- U. Mushtaq, S. Pirzada and S. Khan, Rev. Un. Mat. Argentina 69 (2026) 193–202,
  [doi:10.33044/revuma.5147](https://doi.org/10.33044/revuma.5147). The abstract says "Zhou et al. conjectured that,
  for all r = 2, …, n" the inequality holds; the introduction calls it "Problem 2: determine which connected graphs …
  satisfy" it.
- S. Huang, AIMS Math. 2026, [arXiv 2606.06945](https://arxiv.org/abs/2606.06945): "for any connected graph G".
- A. S. Alali, K. Rani, S. A. Mir and J. Nisar, AIMS Math. 11(5) (2026) 15199–15214,
  [doi:10.3934/math.2026625](https://doi.org/10.3934/math.2026625): "for any connected graphs G".

**Statement (as quoted).** For a connected graph G with Wiener index W(G) and distance Laplacian eigenvalues
∂₁ᴸ ≥ … ≥ ∂ₙᴸ = 0 (eigenvalues of diag(Tr) − D),

U_r(G) = ∂₁ᴸ + … + ∂_rᴸ ≤ W(G) + C(r + 2, 3).

Huang notes the exceptions K₁,₃ (r = 2) and K₁,₄ (r = 3), and proves the inequality for diameter-2 graphs apart from
these, for diameter ≤ D once n ≥ ⌈4(D + 1)³/9⌉, and for Δ = n − k once n ≥ N(k).

## Finding

**1. As quoted, the inequality fails for many small graphs of larger diameter.** The smallest example is the path P₄:
its distance Laplacian spectrum is 0, 6, 7 ± √5, so U₂ = 13 + √5 > W + 4 = 14. Every path Pₙ with n ≥ 4 fails at
r = n − 2. An exhaustive scan of all connected graphs (`src/remoteness/dlb.c`) finds:

| n | graphs | failing | trees among them | failing, by diameter |
|---|---|---|---|---|
| 4 | 6 | 2 | 2 | d2: 1 (K₁,₃), d3: 1 |
| 5 | 21 | 6 | 3 | d2: 1 (K₁,₄), d3: 4, d4: 1 |
| 6 | 112 | 19 | 5 | d3: 10, d4: 8 of 8, d5: 1 |
| 7 | 853 | 61 | 10 | d3: 10, d4: 41, d5: 9 of 9, d6: 1 |
| 8 | 11,117 | 213 | 19 | d3: 2, d4: 93, d5: 105, d6: 12 of 12, d7: 1 |
| 9 | 261,080 | 947 | 38 | d4: 124, d5: 629, d6: 180 of 180, d7: 13, d8: 1 |
| 10 (Δ ≤ 8) | 11,441,903 | 3,223 | 83 | d4: 26, d5: 1,065, d6: 1,876, d7: 239, d8: 16, d9: 1 |

None of this contradicts Huang's or Mushtaq et al.'s theorems, which need n large compared with the diameter. Huang's
Δ = n − 2 theorem (n ≥ 10) holds for every connected graph with 10 vertices and Δ = 8. Failures have diameter ≥ 3
from n = 6 on, as Huang's diameter-2 theorem requires. Because the failures are so plentiful, the original paper may
restrict the class of graphs (the distance signless Laplacian analog of Alhevaz et al., LAMA 2021, excludes paths)
or pose a "determine which graphs" problem. Until we read it, this part counts only as refuting the statement as
others quote it.

**2. A published theorem is false as stated.** Alali et al., Theorem 3.2: "Let C(n, k, ℓ) be a uniform caterpillar
graph of order n and diameter at least six. Then for every integer r with 1 ≤ r ≤ n − 1", U_r ≤ W + C(r + 2, 3). Here
uniform means every internal spine vertex has exactly ℓ pendant vertices. The comb on 10 vertices (a path v₀…v₄ with
one pendant at each vᵢ) is such a caterpillar with ℓ = 1 and diameter 6. It has W = 125, and U₆ exceeds
W + C(8, 3) = 181 by more than 8.73. Combs with 6, 7, 8 and 9 spine vertices (diameters 7 to 10) also fail, by
10.11, 9.32, 5.45 and 1.89. Their proof ends with "for sufficiently large n", which the statement omits. No comb with
ℓ = 1 and 10 to 15 spine vertices, and no uniform caterpillar with ℓ = 2, 3 or 4 and at most 15 spine vertices, fails.

**Prior work.** Searched 25 December 2026 (web, arXiv, the three papers above): no mention of paths, combs or trees of
larger diameter failing.

**Checks.** `src/remoteness/dlb.c` (C, BFS distances, Householder–QL eigenvalues) for the scan.
`verify/check_dl_brouwer.py` (networkx, exact integer characteristic polynomials and rational isolating intervals in
sympy) proves each failure listed: P₄, the combs with 5 to 9 spine vertices, and P₄ to P₁₂. Unreviewed.

## The distance signless Laplacian version (Alhevaz, Baghipur, Ganie and Pirzada 2021)

**Source.** A. Alhevaz, M. Baghipur, H. A. Ganie and S. Pirzada, *Brouwer type conjecture for the eigenvalues of
distance signless Laplacian matrix of a graph*, Linear Multilinear Algebra 69 (2021) 2423–2440,
[doi:10.1080/03081087.2019.1679074](https://doi.org/10.1080/03081087.2019.1679074). The abstract (read on the
publisher's page) says they "propose a Brouwer-type conjecture for M_k(G)", the sum of the k largest distance
signless Laplacian eigenvalues, and prove it for diameter 1 and 2 and for k = n − 1, n. The inequality is as quoted by
Mushtaq, Pirzada and Khan (2026; Pirzada is an author of both papers): "If G is a connected graph of order n that is
not a path, then U_k(G) ≤ W(G) + C(k + 2, 3) for any k = 2, …, n", with U_k the sum of the k largest eigenvalues of
diag(Tr) + D.

**Finding.** False from 6 vertices. All connected graphs except paths (`dlb -s`):

| n | graphs (paths excluded) | failing | trees among them |
|---|---|---|---|
| 4, 5 | 5, 20 | 0 | 0 |
| 6 | 111 | 6 | 2 |
| 7 | 852 | 16 | 6 |
| 8 | 11,116 | 61 | 11 |
| 9 | 261,079 | 231 | 21 |

All failures have diameter at least 4 and fail at a middle k, never at k = n − 1 or n, as the paper's theorems
require. The largest excess at 6 vertices is the tree `E?qo`: a path on 5 vertices with a leaf added at the
second-to-last vertex, W = 32, and M₃ − W − C(5, 3) > 1.52. The six 6-vertex failures are proved exactly in
`verify/check_dl_brouwer.py`. Prior work: nothing found (web, 25 December 2026). Unreviewed.

**To do.** Read Zhou, Wang and Chai's exact statement and hypotheses; only then decide how to present part 1.
