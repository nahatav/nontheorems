# Scan of arXiv abstracts that state a conjecture

25,875 abstracts harvested; 2,861 have authors stating their own conjecture (`src/scan/filter.py`).
Two public projects (lefttosolve2/open-math-agents, oneski/left-to-solve-dossiers) already list about 3,400 arXiv papers. Removing those leaves 1,884 candidates; start there. About 800 of these have been listed so far.

| Paper | Conjecture | Outcome |
|---|---|---|
| 1304.6563 | intersecting partitions | false, refuted by others; smallest cases settled here: [notes](intersecting-partitions.md) |
| 2404.17428, Conj. 17 | intersection number of spanning trees | TRUE. Each cycle's tree path has two end edges and no two cycles share both, so pairs >= sum C(a_e,2) >= bound by convexity. Same proof posted earlier (trureturing issue 37506, 1 December). `verify/check_mstci.py` |
| 1304.7587 | Ehrhart roots of hypersimplices, -n/d < Re < 0 for n >= 2d | no counterexample, all n <= 66, exact Routh test (`src/ehrhart/hypersimplex.py`). Open as far as found |
| 2612.29742, Conj. 6.6 | averaged matching polynomial is real-rooted | no counterexample, all connected graphs with 4 to 9 vertices; deleting any vertex even interlaces (`src/tanhpoly/`). A proof candidate is mentioned in trureturing issue 46279 |
| 0906.1126 | colouring squares of products of two cycles | settled by others: true except (7,11) |
| 2303.17804 | triangular realisations of degree sequences | being worked on by others; not tested |
| 2108.02729, Conj. 5.6 | most scattered palindromic subwords of a word | TRUE, short proof below; already proved by others (trureturing pull request 15641) |
| 1911.05794, Conj. 1.2 | some missing edge always raises the mean subtree order | FALSE, refuted by others: J. Nistal (n1stal/conjecture-lab, 29 December 2026) shows that in the square of the 22-cycle every added edge lowers the mean. A separately written matrix-tree count here (`src/subtree/cycle_square.cpp`, checked against brute force over edge sets on 8 and 9 vertices) reproduces every count in that note exactly, and the square of the 21-cycle is not a counterexample (the chord of length 3 raises the mean). Every circulant to 21 vertices has an improving edge (`src/subtree/circulants.cpp`), so the square of the 22-cycle is the smallest circulant counterexample; so does every connected graph on 10 vertices (11,716,570 non-complete graphs, `src/subtree/scan.cpp`) and every 4-regular graph to 14 vertices and cubic graph to 16 vertices (`src/subtree/any_graph.cpp`). On 22 vertices the square of the 22-cycle is the only circulant counterexample (406 classes). Earlier here: no counterexample, all connected graphs with 4 to 9 vertices (`src/subtree/scan.cpp`, floating point; smallest gain 0.018 at 8 vertices). From 6 to 8 vertices the closest graph is K_n minus a perfect matching. `src/subtree/near_complete.py` follows it and ten other families K_n minus a sparse graph to 16 vertices, 27 December 2026: the best gain stays positive and shrinks smoothly, 0.0589 at 6, 0.0101 at 10, 0.0034 at 16 vertices, for the matching, which is always the closest. arXiv 2609.14355 proves the weaker statement about complete graphs and leaves this open |
| 1605.04267, Conj. 1 | greedy colouring without induced C4 | false for large degree, refuted by others two days before this check; no small example found: [notes](grundy-c4-free.md) |
| 1309.0949 | (1+q^n) [m, n-1]_q unimodal for odd n | no counterexample, n <= 41, m <= 89 |
| 1112.6125, Conj. 1.1 | the group order divides the number of semicharacters | no counterexample; proved for class at most 2, here and first by Eriksson (19 December 2026), and implied by Okay (2015): [notes](semicharacters.md) |
| 1701.02716, Conj. 9 and 11 | graphs with least sum-Balaban index | no counterexample. Conj. 9: every n from 14 to 300, and some to 1000. Conj. 11 (also for the Balaban index): annealing at 15 sizes from 8 to 60, plus two-sided variants to n = 290. Table 1 of the paper is reproduced at n = 200 (`src/balaban/`, floating point) |
| 1701.07915, Conj. 4.4, 7.1, 7.2 | unimodal overpartition binomials | no counterexample. 4.4: n <= 40, first 6n+400 coefficients. 7.1 and 7.2: all pairs with smaller index at most 39 and m + n < 86 (`src/overbinom/scan.py`, exact) |
| 1401.6667, Conj. 17 | rank of the second p-adic digit of a matrix product | formula confirmed in 17 cases, p <= 13; a Zenodo record (23621444) states a correction for irregular primes and a proof of the bound |
| 2103.02307, Conj. 4.1 | contracting an edge does not raise Wiener index minus total eccentricity | true, already proved in arXiv 2104.02930; checked to 9 vertices |
| 2103.02307, Conj. 4.3 | paths maximise that difference when the radius is at least 4 | no counterexample: all connected graphs to 10 vertices, all trees with 12, 14, 16 or 18 vertices (`src/wiener-ecc/scan.cpp`) |
| 1504.07322, Conj. 2 | every even perfect number except 6 is a sum of three cubes of natural numbers | no counterexample. Holds for exponents p = 3, 5, 7, 13, 17, 19, 31 (28 = 27 + 1 + 0 needs a zero). Every p = 6k+1 works by an identity, below; p = 6k+5 stays open, next case p = 89, far beyond a complete search. Dropped |
| 1002.1744, Conj. 3.5 (Oneto, Tamone) | every numerical semigroup has s_m >= c + d - e (s_m: last element where the Feng-Rao count nu drops) | no counterexample: all 21,272,700 semigroups of genus <= 31 (`src/semigroup/sm.cpp`; genus counts match OEIS A007323, and the paper's theorem s_m = s~ + d agrees on every case it covers). No later proof or refutation found |
| 1310.5634, Conj. 11 | largest permanent of a bipartite tournament for odd n > 7 is (n+1)/2 D_((n+1)/2) ((n-1)/2)!^3 | annealing over n x n 0/1 matrices reaches exactly the conjectured value for n = 9 (3,041,280) and n = 11 (2,747,520,000), never more; n = 13 not reached by annealing (best 1.57e12 against 4.84e12). Evidence for the conjecture (`src/perm/bipt.cpp`) |
| 1009.5970, Conj. 3.3-4.2 | heights of divisors of x^n - 1 | crowded: some pq^b cases proved in arXiv 1312.3108, Conj. 4.1 discussed in lefttosolve2/open-math-agents issue 186454. Only the checking program was written (`src/heights/bn.cpp`, reproduces the paper's values B(225), B(3025), B(7^2 83^2) = 64, B(3*31*1009) = 599). Dropped | Let g(n) = 2^(n/2+1) - 1 for even n and 3*2^((n-1)/2) - 1 for odd n: the claimed maximum plus one for the empty word. Set g to 0 below 0; it is increasing and convex.
A palindrome of length at least 2 is c x c, with x inside the part of the word strictly between the first and last c. If s letters occur at least twice and q letters occur in all, the count is at most
1 + q + (sum over those s letters of g(n - l - r)), with l and r the positions of the first c from the left and the last c from the right. The l are distinct and so are the r, so any j of the sums l + r
add up to at least j(j+1) = 2 + 4 + ... + 2j. By weak majorization the sum is at most g(n-2) + ... + g(n-2s). Also q + s <= n, and 1 + n - s + g(n-2) + ... + g(n-2s) is largest at s = floor(n/2), where it equals g(n).
Equality forces q = (n+1)/2 for odd n, and q = n/2 or n/2 + 1 for even n. Exhaustive check to length 11: `verify/check_palindromes.py`.

Untested, uncovered and finite: 2202.05897 (Rudin-Shapiro autocorrelations), 1012.2928 (uncoverings by spanning trees),
2612.18870 (bonsai trees), 1609.09684 (planar triangulations), 1602.00935 (tournaments), 1308.6139 (self-complementary graphs), 1712.08666 (Euler numbers mod q).

## Note on 1504.07322

With x = 2^k, the perfect number for p = 6k+1 is x^6 (2x^6 - 1), and 2x^6 - 1 = (x^2+x-1)^3 + (x^2-x-1)^3 + 1. Multiplying the three terms by x^2 gives three positive cubes.
arXiv 1705.01074 already reports the case p = 1 mod 6, so this is not new. Complete search (`src/perfect/cubes.cpp`): p = 31 has exactly 8 representations, against 3 for p = 19 and 1 each for p = 5, 7, 13, 17.
A solution for N/8 also gives one for N, and N contains the factor 2^(p-1), so larger exponents have more chances, not fewer. The remaining cases are therefore poor targets.

Code: `src/padic/rank.py` (arXiv 1401.6667, Conjecture 17).
