# Eigenvalues in (-1,0) and negative eigenvalues of G and its complement (arXiv 1709.04009)

## Statement

n_(-1,0)(G) = number of adjacency eigenvalues strictly between -1 and 0; n-(G) = number of negative ones; co-G = complement; n = order.

### Conjectures (Wocjan, Elphick, 2017-18)

(2) n-(G) + n-(co-G) <= 1.5(n-1). (3) n_(-1,0)(G) <= 0.5(n-1).

## What is known

### Already refuted by the authors

Version 4 (March 2019) is withdrawn with the comment "We found a circulant graph on 31 vertices that is a counterexample".
So "the conjectures are false" is NOT our result.

## What we checked

- `verify/check_inertia_small.py`: exact inertia by rational congruence, and exact root counting on the factored characteristic polynomial; both agree for orders 12, 18, 20, 21, 22.
- `verify/check_planes.py 13`: graph rebuilt from its adjacency rule, integers only: at least 264 > 253 and at least 770 > 759.
- `src/inertia/pisot.py`: root counts for f = 3, 4, 5 by exact Sturm chains.

### Which orders have a violation?

Violations of (3), and so of (2): orders 12, 14, 16, 18, 20, 21, 22, 23, 31 (examples found) and all large orders. None below 12, and **none of order 13**: a violation needs 7 eigenvalues in (-1,0), or a
negative sum of at least 19; both give n>=0(G) + n>=0(co-G) <= 7, so a product of at most 12, against the enumeration in [inertia-product](inertia-product.md). (By Step 1 the first case implies the second.)
Order 14: `M~Chx|xlhKbK@uAx?`. Order 16: ``OCQa`ROY@gBSB[`mGZdA[``. Orders 15, 17 and 19 are undecided; a 15-minute search did not find one.
How fast must n minus the largest count in (-1,0) grow? The product argument in inertia-product.md shows it is at least of order n / log n.

### Rechecked 25 December 2026

By exact root counting on the irreducible factors of the characteristic polynomial, with
multiplicity (`verify/recheck_inertia_charpoly.py`): 6 eigenvalues in (-1,0); negative counts 9 + 8 = 17. A first version
of this recheck counted repeated roots once and reported 4; the bug was in the recheck, and the factor-by-factor count agrees
with the inertia computation and with floating point. Fresh GitHub code search: nothing.

### Minimality step rechecked with exact nullities, 25 December 2026

For all 274,668 graphs of order 9 the nullities of
A and A+I were computed exactly and every other eigenvalue was confirmed to lie at least 1e-6 from 0 and -1. Result as
before: 6 graphs reach 4 eigenvalues in (-1,0) and 7 reach a negative sum of 12; their 512 one-vertex extensions each reach
at most 4 and 13 (5 and 14 needed). So 12 is the smallest order, without relying on a floating-point threshold.

## Result

### What we add (found 24 December 2026; the proofs have not been reviewed by anyone else)

1. Smallest counterexample: order 12. `KCOapYS^Txzr` (33 edges) has 6 eigenvalues in (-1,0) against 5.5, and n-(G) + n-(co-G) = 17 against 16.5.
   Characteristic polynomial (x^4-2x^3-20x^2-20x-4)(x^4+x^3-5x^2-5x-1)^2. No graph of order 11 or less violates either bound.
2. The trivial bounds are asymptotically best possible. For every eps > 0 there is a graph with n_(-1,0)(G) >= (1-eps)n and n-(G) + n-(co-G) >= (2-eps)n.
   So no bound c(n-1) with c < 1 in (3), or c < 2 in (2), can hold.

Prior-work search (GitHub code and issues, Zenodo, three web searches): nothing found for 1 or 2. This is not a guarantee of priority.

### Proof that 12 is the smallest order

Deleting a vertex lowers n_(-1,0) by at most 1 and each n- by at most 1 (interlacing). A violation at order 11 needs 6 (or a negative sum of 16), so every
10-vertex subgraph has at least 5 (or 14), which already violates at order 10. A violation at order 10 needs every 9-vertex subgraph to have at least 4 (or 12).
All 274,668 graphs of order 9: exactly 6 reach 4 and 7 reach 12, none more. Adding a vertex to these in all 512 ways gives at most 4 and 13 at order 10
(5 and 14 needed). Orders 2-8 exhaustively: no violation. (`src/inertia/small.py`, `src/inertia/extend.py`; floating point with threshold 1e-10, while a nonzero distance
from 0 or -1 is at least about 1e-9 at these orders.)

### Proof of the asymptotic statement

Step 1. n-(G) + n-(co-G) >= n - 1 + n_(-1,0)(G). Indeed A(co-G) = J - I - A with J positive semidefinite of rank 1, so n-(co-G) >= n-(-I-A) - 1, and
n-(-I-A) counts the eigenvalues of A above -1. So it is enough to treat n_(-1,0).

Step 2. For every f >= 2 there is an integer symmetric f x f matrix M with f-1 eigenvalues in (-1,0).
Let v = (1, H, H^2, ..., H^(f-1)). The vectors (v_i w_j + v_j w_i), i <= j, for real w, form a connected subgroup of the torus after reduction mod 1. An integer vector c
kills it only if C v = 0, where C is the symmetric matrix with C_ij = c_ij (i < j) and C_ii = 2 c_ii; if all entries of C are small compared with H this forces C = 0.
So for H large the subgroup comes within delta of every point; choose w with v_i w_j + v_j w_i within delta of (1/2)[i=j] mod 1.
Then B = v w^T + w v^T - I/2 + E is an integer symmetric matrix with entries of E at most delta, so ||E|| <= f delta < 1/2. On the hyperplane orthogonal to v the form of B is
-1/2 + x^T E x, which lies strictly in (-1,0) for unit x. Put M = K v v^T + B. By interlacing, f-1 eigenvalues of M are at most the largest eigenvalue of that restriction, which is < 0;
as the integer K grows the smallest eigenvalue of M tends to the smallest one of the restriction, which is > -1.

Step 3. Every integer symmetric M is almost the whole spectrum of a graph. Take a prime q, points F_q^2, parallel classes of lines s = 0, ..., q, and
C_s = matrix of "on the same line of class s". Two different points share exactly one line, hence are on a common line for at most one of the chosen classes. So
S(d) = J + d I - (C_0 + ... + C_d) for d >= 0 and S(-e) = C_1 + ... + C_e - e I for e >= 1 are symmetric 0/1 matrices with zero diagonal. Let W be the functions with sum zero on every line of
the k classes used: dim W = (q-1)(q+1-k), and S(d) acts on W as the scalar d. The block matrix with S(M_ij) in block (i,j) is the adjacency matrix of a graph on n = f q^2 vertices,
and acts on W tensor R^f as M. So at least (f-1)(q-1)(q+1-k) eigenvalues lie in (-1,0); divided by n this tends to (f-1)/f as q grows, and f is arbitrary. QED

### Explicit cases

| f | M | characteristic polynomial | limiting fraction in (-1,0) |
|---|---|---|---|
| 3 | [[2,2,1],[2,1,1],[1,1,0]] | x^3-3x^2-4x-1 | 2/3 |
| 4 | [[6,2,4,3],[2,0,1,1],[4,1,2,2],[3,1,2,1]] | x^4-9x^3-15x^2-7x-1 | 3/4 |
| 5 | [[2,1,5,5,2],[1,0,2,2,1],[5,2,10,10,4],[5,2,10,9,4],[2,1,4,4,1]] | x^5-22x^4-47x^3-34x^2-10x-1 | 4/5 |

f = 3 as graphs (`src/inertia/planes.py`; identity matrices used for the off-diagonal 1s):

| q | n | in (-1,0) | bound (3) | n-(G)+n-(co-G) | bound (2) |
|---|---|---|---|---|---|
| 11 | 363 | 201 | 181 | 563 | 543 |
| 13 | 507 | 289 | 253 | 795 | 759 |
| 23 | 1587 | 969 | 793 | 2555 | 2379 |

Other small counterexamples found by search: orders 18, 20, 21, 22. All circulants to order 41: order 31 is the only one that violates (3), which reproduces the authors' example.
