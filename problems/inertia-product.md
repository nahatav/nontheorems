# n>=0(G) * n>=0(co-G) >= n (arXiv 2505.07305, Conjecture 4.3): no counterexample; true for n <= 18 and, it seems, for all large n

## Statement

n>=0(G) = number of non-negative adjacency eigenvalues, with multiplicity; co-G = complement; n = order.

(Tang, Zhang, Elphick, 2025). For every connected G of order n: n>=0(G) * n>=0(co-G) >= n. The product is symmetric in G and co-G and one of them is connected, so
connectivity is no restriction. The authors checked all graphs to 9 vertices and named graphs to 100 vertices.
Status, checked 24 December 2026. Open: no proof, counterexample or search found (GitHub code and issues, arXiv, web).

## What we checked

### Complete enumeration

C(a,b) = graphs with n>=0(G) <= a and n>=0(co-G) <= b. Deleting a vertex cannot raise either count, so C(a,b) is generated completely by adding one vertex at a time
(`src/inertia/klass.cpp`). The conjecture says that C(a,b) has no graph of order above ab.

| (a,b) | (2,2) | (2,3) | (3,3) | (2,4) | (2,5) | (2,6) | (2,7) | (2,8) | (3,4) |
|---|---|---|---|---|---|---|---|---|---|
| largest order | 4 | 6 | 9 | 8 | 10 | 12 | 12 | 12 | 12 |
| ab | 4 | 6 | 9 | 8 | 10 | 12 | 14 | 16 | 12 |
| graphs of that order | 1 | 1 | 7 | 1 | 1 | 1 | 25 | 168 | 92 |

If n>=0(G) = 1 then G has no two non-adjacent vertices, so G = K_n and the product is n. A violation of order n <= 18 with a <= b therefore has 2 <= a and ab <= 17, so it lies in one of the
classes above or in (3,5), whose largest order is 14, or (4,4), whose largest order is 16 (8,154 graphs; none of order 17). Hence **the conjecture holds for all n <= 18**.

Checks: independent count over all graphs of order 7 and 8 agrees (50, 23, 35, 36, 297 and 27, 17, 55, 72, 907); largest members rechecked with exact rational arithmetic
(`verify/check_inertia_product.py`); in the generator, non-zero values stay above 0.02 and rounding noise below 1e-11.
A first version misjudged zero eigenvalues (it let some graphs in wrongly); the exact recheck caught it, and the table is from the corrected program.

### Why it should hold for all large n (not reviewed by anyone else)

Let a = n>=0(G) <= b = n>=0(co-G) (swap G and co-G if needed) and suppose ab <= n-1; a >= 2. Since A(co-G) = J - I - A(G) with J positive semidefinite, at most b eigenvalues of G are <= -1; say s.
The other N = n - a - s lie in (-1,0). Remove the factors x and x+1 from the characteristic polynomial; the rest is an integer polynomial q with |q(0)q(-1)| >= 1, so the product of |x(x+1)|
over the eigenvalues other than 0 and -1 is at least 1. Each eigenvalue in (-1,0) gives a factor at most 1/4, so

  N log 4 <= (sum over x > 0 of log x(x+1)) + (sum over x < -1 of log |x|(|x|-1)).

Let T be the sum of the positive eigenvalues; the squares sum to at most n(n-1), so T <= n sqrt(a), and the absolute values of the negative ones also sum to T. By concavity the first sum is at most
2a log(n+1), and the second at most 2s log(T/s) <= 3(n/a) log a, using s <= b < n/a. With N >= n - a - n/a:

  (1 - 1/a) log 4 <= (3 log a)/a + (a/n)(log 4 + 2 log(n+1)).

As a <= sqrt(n), the last term tends to 0. For a >= 5 the inequality without it is false (a = 5: 1.109 against 0.966, and it gets worse as a grows). **So the conjecture holds whenever the smaller count
is at least 5 and n is large enough.** For a = 2, 3, 4 a sharper estimate is needed (count the exact share of the trace used by eigenvalues in (-1,0) and by eigenvalues equal to -1, and bound T by the squares
of the negative ones). `src/inertia/product_bound.py` maximises the bound numerically: contradiction for every tested n above about 280 (a = 2), 680 (a = 3), 290 (a = 4), 165 (a = 5), 155 (a = 6), 130 (a = 8, 10),
and for every tested n when a >= 14. This is a numerical optimisation on a grid of n, not yet a proof for a = 2, 3, 4.

### What is missing for a full proof

1. Interval-verified version of the optimisation for a = 2, 3, 4 and explicit constants for a >= 5.
2. The middle range, roughly 16 <= n <= 680. Better auxiliary polynomials than x(x+1), such as x^2+3x+1, should shrink it a lot.
