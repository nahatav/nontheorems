# WOWII: remaining open entries, worked through 24 Dec 2026

| # | Outcome |
|---|---|
| 343 | TRUE for all trees (computer-assisted proof below) |
| 318 | TRUE (hand proof below) |
| 392d | No counterexample; a sufficient local condition holds for every core with 2-9 vertices (`src/local/w392d.cpp`) |
| 389a | Floor-quartile version already refuted by others (11 vertices); ceiling version looks true from a counting estimate, not proved |
| 401a, 448b | Already refuted in the AI Village log |
| 413b | Fails on P3 and on K_{3,3} minus an edge as posted: probably a transcription error, not counted |
| 154 | Unsettled. Only graphs with a radial circle of size 1 and L_s = largest radial circle can fail |
| 418c | Unsettled: the posted text does not define I_c |

These proofs have not been reviewed by anyone else.

## 343: gamma_t(T) <= A(complement T) + ceil(c/2), T a tree with a degree-2 vertex, c = components of <D_2>
**Step 1, A(complement T) >= floor(n/2).** Complement degrees are n-1-d(v), total (n-1)(n-2). With D_k = sum of the k largest
degrees of T, A >= k as soon as k(n-1) - D_k <= (n-1)(n-2)/2. For n even, k = n/2 needs D_k >= n-1, true since the larger half of
the degrees carries at least half of 2(n-1). For n odd, k = (n-1)/2 needs D_k >= (n-1)/2, true since degrees are at least 1.

**Step 2, gamma_t <= floor(n/2) + ceil(c/2).** `src/local/tree343.py` runs a dynamic program over rooted trees whose states are the
normalised cost vectors 2*cost - n - c. The set of Pareto-maximal states closes after 8 rounds with 55 states, so it covers trees of
every size, and none violates the bound. Equality occurs. The recursion agreed with brute force on 1,302 rooted trees
(3-11 vertices), and the full statement was checked directly on all trees with 3-13 vertices.

## 318: if max dist_even(v) >= |E(complement)| then G is well total dominated
Let v attain the maximum, n_i = number of vertices at distance i, so dist_even(v) = 1 + n_2 + n_4 + ...
- If v has eccentricity >= 3: the complement has at least n_2 + n_3 + ... edges at v and n_1*n_3 between layers 1 and 3, and the
  hypothesis gives 1 >= n_3(1 + n_1) >= 2, impossible.
- Otherwise dist_even(v) = 1 + (complement degree of v), so the complement is a star at v plus at most one edge. Its only possible
  cycle is a triangle.
- Suppose a minimal total dominating set S has 3 members s1, s2, s3. Each s_i has a private p_i adjacent to s_i and, for j != i,
  non-adjacent or equal to s_j. If all p_i lie outside {s1,s2,s3}, then s1-p2-s3-p1-s2-p3 is a 6-cycle in the complement. If exactly
  one lies inside, say p1 = s2, then s2-s3 is a complement edge and s1-p2-s3-s2-p3 is a 5-cycle. If two lie inside, up to relabelling
  p1 = s2 and p2 = s1, and s1-s3-s2-p3 is a 4-cycle; the other choices for two, or three inside, need an edge both present and absent.
  Every case contradicts the previous point, so all minimal total dominating sets have 2 vertices.
