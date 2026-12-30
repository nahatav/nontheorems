# WOWII: remaining open entries, worked through 24 Dec 2026

| # | Outcome |
|---|---|
| 343 | TRUE for all trees (computer-assisted proof below) |
| 318 | TRUE (hand proof below) |
| 392d | No counterexample; a sufficient local condition holds for every core with 2-9 vertices (`src/local/w392d.cpp`) |
| 389a | Floor-quartile version already refuted by others (11 vertices); ceiling version has no counterexample on 11 vertices (`src/wowii/p389.cpp`) and looks true from a counting estimate, not proved |
| 401a, 448b | Already refuted in the AI Village log |
| 413b | Fails on P3 and on K_{3,3} minus an edge as posted: probably a transcription error, not counted |
| 154 | FALSE, already refuted by others: a 15-vertex graph (takumayellow/math-autoresearch p0010; Palomar entry of 28 November 2026; linked from formal-conjectures). Found again here by hand with 24 vertices, see below |
| 418c | Unsettled: the posted text does not define I_c |

These proofs have not been reviewed by anyone else.

## 343: gamma_t(T) <= A(complement T) + ceil(c/2), T a tree with a degree-2 vertex, c = components of <D_2>

Step 1, A(complement T) >= floor(n/2). Complement degrees are n-1-d(v), total (n-1)(n-2). With D_k = sum of the k largest
degrees of T, A >= k as soon as k(n-1) - D_k <= (n-1)(n-2)/2. For n even, k = n/2 needs D_k >= n-1, true since the larger half of
the degrees carries at least half of 2(n-1). For n odd, k = (n-1)/2 needs D_k >= (n-1)/2, true since degrees are at least 1.

### Step 2, gamma_t <= floor(n/2) + ceil(c/2)

`src/local/tree343.py` runs a dynamic program over rooted trees whose states are the
normalised cost vectors 2*cost - n - c. The set of Pareto-maximal states closes after 8 rounds with 55 states, so it covers trees of
every size, and none violates the bound. Equality occurs. The recursion agreed with brute force on 1,302 rooted trees
(3-11 vertices), and the full statement was checked directly on all trees with 3-13 vertices.

Proved first by others: levzzz5154 gave a Lean proof for trees with n > 2
([open-problems-lean](https://github.com/levzzz5154/open-problems-lean), `Graffiti343.lean`, 27 November 2026), found on
29 December 2026. Ours is independent but not first.

## 318: if max dist_even(v) >= |E(complement)| then G is well total dominated

Proved first by others: @JesterInABarrel posted a proof on X on 18 November 2026, collected with a Lean check in
[1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures/tree/main/results/graffiti-pc-318)
(checked 28 December 2026). The proof below is independent.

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

## 154: L_s(G) >= (1 + M)/m, M and m the largest and smallest radial circle (rediscovered)

A breadth-first tree from a center has its whole last layer as leaves, so L_s >= M, and only m = 1 with L_s = M can fail. Then
every vertex above the last layer needs a private child, and removing c must disconnect those inner vertices. Following that structure gives this graph:
path b-c-a-z-p; rows r1, r2 joined to b and r3 joined to a; columns s1..s4 joined to z; a cell for each row-column pair, joined
to its row and its column; plus r1-s1 and r2-s2. Radius 3, the circle of c has 17 vertices, the circle of z is {b}, L_s = 17 < 18.
`verify/check_154.py` (standard library) and networkx agree. The published example is smaller, so this adds nothing new.
