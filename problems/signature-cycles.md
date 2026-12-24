# -c3(G) <= p(G) - n(G) <= c5(G) (Ma, Yang, Li 2013): no counterexample; reduced here to one structural lemma

**Status: partial result, not reviewed by anyone else.  The full conjecture is NOT proved here.**

p, n = numbers of positive and negative adjacency eigenvalues; c3, c5 = numbers of cycles of length 3 and 1 (mod 4).
Source: H. Ma, W. Yang, S. Li, *Positive and negative inertia index of a graph*, Linear Algebra Appl. 438 (2013) 331-341, quoted in arXiv 1310.1003.
Known cases found in a literature search: trees, unicyclic, bicyclic, line graphs and power trees, chordal graphs, cographs, claw-free graphs.  No proof or disproof of the general statement was found (web, arXiv, GitHub code).

## Reduced form
Signed simple graph, a + edge counting length 1 and a - edge length 3 (mod 4).  Call it *good* if no cycle has length 1 (mod 4).

**(P)** Every real symmetric matrix with the sign pattern of a good graph and diagonal <= 0 has p <= n.

(P) implies the conjecture, and more: **-t3 <= p - n <= t1**, with t_i the fewest vertices meeting all cycles of length i (mod 4).  Deleting a vertex changes p - n by at most 1, so delete t1 vertices and use (P) on what is left; for the lower bound use -A.

## A smallest counterexample to (P)
Take a matrix A with p > n of least order, weights generic.
1. Every vertex-deleted matrix has p <= n, so p - n = 1, A and all A - v are nonsingular, and the order is odd.
2. It is 2-connected.
3. No vertex has exactly two neighbours u, v: eliminating it identifies v = -c u, which removes one positive and one negative eigenvalue and keeps the graph good.
4. Cut {u,v} with sides I1, I2: p - n = s(I1) + s(I2) + s(R1 + R2) for the 2x2 Schur complements R_i, so R1 + R2 is positive definite and one side has s = 0, the other 0 or -1.
   A side with s = 0 has R diagonal <= 0.  If the sign of its uv entry is the sign of some odd u-v path in that side, the side can be replaced by one edge: smaller counterexample.
5. A side that is bipartite is impossible: u, v in opposite classes: the uv entry is a sum over paths P of (sign of P) * (det of the rest)^2, so step 4 applies;
   same class: either R = 0 (drop the side) or the side only identifies v = c u with the sign of some path.
6. A side equal to K4 minus uv is impossible: R has a negative uv entry, and u-x-y-v is a path of that sign.  A side equal to Petersen minus uv is impossible: it has odd paths of both signs (lengths 5 and 7).
7. So take a 2-cut whose one side plus the edge uv is 3-connected (or the whole graph if it is 3-connected).  That graph H is good, 3-connected and non-bipartite.

**Lemma needed:** a 3-connected good signed graph is bipartite, K4 or the Petersen graph.  Given the lemma, (P) and the conjecture follow (K4 and Petersen themselves have even order, against step 1).

## What is known about the lemma
- My first version, without the Petersen graph, was **false**; the order-10 enumeration caught it.
- True for all graphs with at most 10 vertices (every 2-connected graph, signs solved over GF(2)); for cubic graphs to 18 vertices.
- The **unsigned** version is Lemma 5.4 of Bai, Grzesik, Li, Prorok, arXiv 2511.03085: a 3-connected non-bipartite graph has cycles of lengths 1 and 3 (mod 4) unless it is K4 or Petersen.  The signed version is not covered by it as stated.
- First step of a signed proof (by hand, to be written out): an even and an odd cycle of a 3-connected good graph are never disjoint.  Still to do: even and odd cycle sharing one vertex; two disjoint odd cycles (should force Petersen); no disjoint cycles.

## What follows already
Steps 3-7 never increase the order or the cyclomatic number, and any further exception has at least 11 vertices of degree >= 3, hence at least 17 edges.
So, if the steps are right, **the conjecture holds for all graphs with at most 10 vertices and for all graphs of cyclomatic number at most 6** (published: 2).

## Checks
`src/signature/sigsearch.cpp`: all good 2-connected graphs of order <= 10 (1, 2, 4, 14, 40, 185, 661, 3126 for orders 3-10), random weights over several scales: p > n never occurs.
`verify/check_signature.py` (exact, separate code): both bounds, also with t1 and t3, on 1500 random graphs; the algebra of steps 5 and 6 (K4) on random cases.  Step 6 for Petersen, step 4 and the genericity argument are only checked by hand.
