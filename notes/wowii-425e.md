<h1 align="center">A twelve-vertex counterexample to Graffiti.pc conjecture 425e on independent domination</h1>

*Abstract.* Conjecture 425e of the Graffiti.pc list *Written on the Wall II* [1] bounds the independent domination
number of a connected graph by four times the number of vertices in the fewest triangles plus the number of edges
among dominating vertices. We give a graph on 12 vertices whose independent domination number is 5, while the bound
is 4, with a short case analysis as proof. It is the smallest counterexample, and a simple family shows that the
excess is unbounded.

<p align="center">
  <img src="figures/wowii-425e.png" width="380" alt="The 12-vertex graph">
  <br>
  <sub>Figure 1. The graph <i>G</i> on 12 vertices and 27 edges.</sub>
</p>

## 1. Introduction

For a graph $`G`$, the independent domination number $`i(G)`$ is the least size of a set of vertices that is both
independent and dominating. Write $`N[v]`$ for the closed neighborhood of $`v`$, let $`T_{\min}(G)`$ be the set of
vertices that lie in the fewest triangles, and let $`D`$ be the set of vertices $`v`$ for which $`N[u] \subseteq N[v]`$
for some vertex $`u \ne v`$. Conjecture 425e of [1], listed there as open, states that every connected graph on
$`n > 3`$ vertices satisfies

```math
i(G) \;\le\; 4\,\lvert T_{\min}(G)\rvert + \lvert E(G[D])\rvert. \qquad\qquad (1)
```

**Proposition 1.** *The graph* $`G`$ *of Figure 1 has* $`T_{\min}(G) = \{0\}`$ *and* $`D = \{1\}`$*, so the
right-hand side of (1) is 4, while* $`i(G) = 5`$*. Hence* $`G`$ *violates (1).*

## 2. Proof of Proposition 1

The vertex 0 is a leaf, so it lies in no triangle, and every other vertex lies in at least one. Hence
$`T_{\min}(G) = \{0\}`$. Since $`N[0] = \{0, 1\} \subseteq N[1]`$, the vertex 1 is in $`D`$, and a check of the
remaining pairs shows that no other closed neighborhood contains another. So $`D = \{1\}`$, $`G[D]`$ has no edges, and
the right-hand side of (1) is $`4 \cdot 1 + 0 = 4`$.

The set $`\{0, 2, 3, 4, 5\}`$ is independent and dominating, so $`i(G) \le 5`$. For the lower bound, note that the
vertices 3 to 8 induce the complete bipartite graph $`K_{3,3}`$ with parts $`\{3, 4, 5\}`$ and $`\{6, 7, 8\}`$, and
an independent dominating set of $`K_{3,3}`$ is a whole part. Let $`S`$ be an independent dominating set of $`G`$. It
contains 0 or 1, since these are the only vertices that dominate 0.

Suppose $`1 \in S`$. Then $`0, 9, 10, 11 \notin S`$, and the vertex 2, whose neighbors are 9, 10 and 11, must itself
be in $`S`$. Neither 1 nor 2 has a neighbor among 3 to 8, so $`S`$ contains an independent dominating set of the
$`K_{3,3}`$ on those vertices, which has 3 elements. So $`\lvert S\rvert \ge 5`$.

Suppose instead that $`0 \in S`$ and $`1 \notin S`$. Since 0 dominates only 1, the set $`T = S \setminus \{0\}`$ must
dominate the vertices 2 to 11 by itself. We show $`\lvert T\rvert \ge 4`$. One of 2, 9, 10, 11 is in $`T`$, since
these are the vertices that dominate 2.

- If $`10 \in T`$, then 2, 5, 6, 7, 8 and 11 are not in $`T`$, and 3, 4 and 9 have no other neighbor left that could
  dominate them, so they are in $`T`$.
- If $`11 \in T`$, then 2, 3, 4, 5, 8 and 10 are not in $`T`$, and in the same way 6, 7 and 9 are in $`T`$.
- If $`9 \in T`$ but $`10, 11 \notin T`$, then 2, 5 and 8 are not in $`T`$. The vertex 10 must be dominated by 6 or 7,
  and 11 by 3 or 4; but each of 3, 4 is adjacent to each of 6, 7, which contradicts independence.
- If $`2 \in T`$ and $`9, 10, 11 \notin T`$, then $`T`$ contains an independent dominating set of the $`K_{3,3}`$ on the
  vertices 3 to 8, so $`\lvert T\rvert \ge 1 + 3`$.

In every case $`\lvert T\rvert \ge 4`$, so $`\lvert S\rvert \ge 5`$. Hence $`i(G) = 5 > 4`$. $`\blacksquare`$

## 3. Further counterexamples

The excess in (1) is unbounded. Let $`H_m`$ be the complete tripartite graph $`K_{m,m,m}`$ with one pendant vertex
attached to a vertex $`a`$. The pendant vertex is the only vertex in no triangle, and $`D = \{a\}`$, so the right-hand
side of (1) is 4. An independent set of $`K_{m,m,m}`$ lies inside one part, and checking the two ways of dominating the
pendant vertex gives $`i(H_m) = m`$. So $`H_m`$ violates (1) for every $`m \ge 5`$.

No graph on 11 or fewer vertices violates (1). This was established by a search with a SAT solver over all smaller
orders, so the graph of Figure 1 is a smallest counterexample.

## Appendix A. Verification

The script below needs only Python. It finds $`i(G)`$ by trying every vertex set, then computes $`T_{\min}(G)`$,
$`D`$ and the right-hand side of (1).

```python
import itertools
edges = [(0, 1), (1, 9), (1, 10), (1, 11), (2, 9), (2, 10), (2, 11), (3, 6), (3, 7), (3, 8), (3, 11), (4, 6),
         (4, 7), (4, 8), (4, 11), (5, 6), (5, 7), (5, 8), (5, 9), (5, 10), (5, 11), (6, 10), (7, 10), (8, 9),
         (8, 10), (8, 11), (10, 11)]
n = 12
N = {v: {v} for v in range(n)}                                    # closed neighborhoods
for u, v in edges: N[u].add(v); N[v].add(u)
def independent_dominating(S):
    return all(v not in N[u] for u, v in itertools.combinations(S, 2)) and set().union(*(N[u] for u in S)) == set(range(n))
i = min(len(S) for r in range(1, n + 1) for S in itertools.combinations(range(n), r) if independent_dominating(S))
tri = [sum(1 for a, b in itertools.combinations(N[v] - {v}, 2) if b in N[a]) for v in range(n)]
T = [v for v in range(n) if tri[v] == min(tri)]
D = [v for v in range(n) if any(u != v and N[u] <= N[v] for u in range(n))]
ED = sum(1 for u, v in edges if u in D and v in D)
print(i, T, D, 4 * len(T) + ED)                                   # 5 [0] [1] 4
```

The values are also proved in Lean 4 ([Wowii425e.lean](../verify/lean/Nontheorems/Wowii425e.lean)).

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/recheck_425e.py
```

<details><summary>Edge list and graph6</summary>

0–1, 1–9, 1–10, 1–11, 2–9, 2–10, 2–11, 3–6, 3–7, 3–8, 3–11, 4–6, 4–7, 4–8, 4–11, 5–6, 5–7, 5–8, 5–9, 5–10, 5–11, 6–10, 7–10, 8–9, 8–10, 8–11, 10–11

graph6 `K_??ww[XJNNd`
</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. E. DeLaViña, *Written on the Wall II: conjectures of Graffiti.pc*, web document, University of Houston–Downtown,
   [cms.uhd.edu/faculty/delavinae/research/wowII](http://cms.uhd.edu/faculty/delavinae/research/wowII/), conjecture 425e.

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
