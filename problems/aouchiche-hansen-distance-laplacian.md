# Aouchiche and Hansen's conjectures on distance Laplacian eigenvalues

## Statement

### Source

M. Aouchiche and P. Hansen, *Two Laplacians for the distance matrix of a graph*, Linear Algebra Appl. 439
(2013) 21–33; preprint GERAD G-2011-77 (*A Laplacian for the distance matrix of a graph*), Conjectures 5.1–5.3. Here
∂ᴸ₁ ≥ ∂ᴸ₂ ≥ … are the eigenvalues of diag(Tr) − D.

## What is known

### Status of the parts

from the survey in [arXiv 1705.07419](https://arxiv.org/abs/1705.07419) and a web search,
25 December 2026:

| Part | Statement | Status |
|---|---|---|
| 5.1 (a) | ∂ᴸ₁(G) ≤ ∂ᴸ₁(Pₙ), equality iff Pₙ | proved (da Silva Jr. and Nikiforov 2015) |
| 5.1 (b) | unicyclic: ∂ᴸ₁ ≤ ∂ᴸ₁ of the kite (triangle with a pendant path), equality iff kite | no proof found |
| 5.1 (c) | unicyclic, n ≥ 6: ∂ᴸ₁ ≥ ∂ᴸ₁(Sₙ⁺), equality iff Sₙ⁺ | proved (Tian, Wong, Rou 2015) |
| 5.2 | multiplicity of ∂ᴸ₁ ≤ n − 2 for G ≠ Kₙ, equality iff star or K_{p,p} | proved (Lin et al.; da Silva Jr. et al. 2016) |
| 5.3 (a) | ∂ᴸ₂ ≥ n, equality iff Kₙ or Kₙ − e | proved (Tian, Wong, Rou 2015) |
| 5.3 (b) | n ≥ 4, n ≠ 7: ∂ᴸ₂(G) ≤ ∂ᴸ₂(Pₙ), equality iff Pₙ | no proof found; fails at n = 4 (the star), equality case fails at n = 5 |
| 5.3 (c) | trees, n ≥ 5: ∂ᴸ₂ ≥ 2n − 1, equality iff star | proved (Tian, Wong, Rou 2015) |
| 5.3 (d) | unicyclic, n ≥ 10: ∂ᴸ₂ ≤ ∂ᴸ₂ of the kite, equality iff kite | no proof found |
| 5.3 (e) | unicyclic, n ≥ 6: ∂ᴸ₂ ≥ ∂ᴸ₂(Sₙ⁺), equality iff Sₙ⁺ | proved for n ≥ 7; the tie at n = 6 (C₅ with a pendant vertex) is already published |

## What we checked

`src/remoteness/dlc.c`, which reports the extremes of ∂ᴸ₁ and ∂ᴸ₂ over all graphs, trees and
unicyclic graphs, with the graphs attaining them:
- all connected graphs with 4 to 9 vertices: every proved part agrees, which serves as a control. The open parts hold
  apart from 5.3 (b) at n = 4 and 5, and the path is the unique maximiser of ∂ᴸ₂ at n = 6, 8 and 9. At n = 4 the
  output gives the star as the unique maximiser of ∂ᴸ₂; an earlier version of this page missed that line;
- all trees with 10 to 20 vertices (nauty `gentreeg`): the path is the unique tree maximising ∂ᴸ₂, which equals
  C(n, 2);
- all unicyclic graphs with 10 to 14 vertices: the kite is the unique maximiser of both ∂ᴸ₁ and ∂ᴸ₂.

- all 11,716,571 connected graphs on 10 vertices: the path is the unique maximiser of ∂ᴸ₂ (value 45) and of ∂ᴸ₁, and
  the kite is the unique unicyclic maximiser of both.
- all 1,006,700,565 connected graphs on 11 vertices: the path is again the unique maximiser of ∂ᴸ₁ and ∂ᴸ₂
  (∂ᴸ₂ = 55 = C(11, 2)), and the kite is the unique unicyclic maximiser of both.

Unreviewed.

## Result

### Finding (5.3 (b))

At n = 4, the smallest order the conjecture covers, the star K₁,₃ has distance Laplacian characteristic polynomial
x(x − 4)(x − 7)², so ∂ᴸ₂ = 7, while P₄ has x(x − 6)(x² − 14x + 44) and ∂ᴸ₂ = 6. So the inequality fails at n = 4;
C₄ also reaches 6. We take the range n ≥ 4 from the GERAD preprint and could not read the journal version, so it may be
a misprint for n ≥ 5. From n = 5 to 11 the inequality holds.

At n = 5 the spider S(1, 1, 2), a vertex with two leaves and a path of length 2, has
distance Laplacian characteristic polynomial x(x − 10)(x − 6)(x² − 20x + 95). For P₅ it is
x(x − 10)(x − 7)(x² − 23x + 122). Both have ∂ᴸ₂ = 10 exactly, so the path is not the unique maximiser at n = 5. The
inequality still holds there. This is a slip in the equality clause, of low significance. At n = 7 the stated
exception is the spider S(2, 2, 2). `verify/check_ah_dl2.py` checks both exactly.
