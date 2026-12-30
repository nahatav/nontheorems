<h1 align="center">A 13-vertex graph with cop number 2 and attacking cop number 4</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by an exact computation, and every value again by separately written code. Authors' review: pending. Others published this first, and the note credits them. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* In Cops and Attacking Robbers the robber may capture a cop by moving onto it. Question 7.2 of Brendle,
Lacaze-Masmonteil and Ueckerdt [1] asks for the least order of a connected graph whose attacking cop number exceeds its
cop number by at least 2; their example has 14 vertices. This note gives a graph on 13 vertices with cop number 2 and
attacking cop number 4, and a cubic graph on 12 vertices with attacking cop number 4. Both games were solved exactly by
two separately written programs, and an exhaustive search shows that no graph on 11 or fewer vertices has attacking cop
number 4. So the least order of a connected graph with attacking cop number 4 is 12, and the least order asked for in
Question 7.2 is 12 or 13. R. Shankar [2] posted both graphs two days before this note and showed that the least order
in Question 7.2 is 13.

<p align="center">
  <img src="figures/cops-attacking-robbers.png" width="380" alt="The 13-vertex graph G13">
  <br>
  <sub>Figure 1. The graph <i>G</i><sub>13</sub>. Deleting the vertex 12 (red) and the edge between 10 and 11 (black) leaves the cubic graph <i>H</i><sub>12</sub>.</sub>
</p>

## 1. Introduction

In the game of Cops and Robbers on a connected graph $`G`$, the cops first choose their vertices, then the robber
chooses his. They then move in turns: on the cops' turn each cop moves to a neighbouring vertex or stays, and on the
robber's turn he does the same. The cops win if a cop reaches the robber's vertex. The cop number $`c(G)`$ is the least
number of cops that can always win. In Cops and Attacking Robbers the robber may also move onto a vertex holding a cop,
which removes that cop from the game; the least number of cops that can always win is the attacking cop number
$`cc(G)`$. It is known that

```math
c(G) \;\le\; cc(G) \;\le\; \min\{\gamma(G),\, 2c(G)\}, \qquad\qquad (1)
```

where $`\gamma(G)`$ is the domination number. Question 7.2 of [1] asks for the least order of a connected graph with
$`cc(G) - c(G) \ge k`$, and the text after it asks for the least order of a connected graph with $`cc(G) = 4`$. Their
graph $`G_2`$ (Construction 3.2) has 14 vertices, $`c = 2`$ and $`cc = 4`$.

Let $`G_{13}`$ be the graph on the vertices $`0, \dots, 12`$ with the 23 edges 0–5, 0–7, 0–8, 0–12, 1–6, 1–7, 1–11,
2–6, 2–8, 2–10, 3–7, 3–9, 3–10, 4–8, 4–9, 4–11, 5–10, 5–11, 5–12, 6–9, 6–12, 9–12, 10–11 (Figure 1). Let $`H_{12}`$ be
the graph obtained by deleting the vertex 12 and the edge 10–11; it is cubic, with girth 5.

**Proposition 1.** *The graph* $`G_{13}`$ *has* $`c(G_{13}) = 2`$ *and* $`cc(G_{13}) = 4`$. *The graph* $`H_{12}`$ *has*
$`c(H_{12}) = 3`$ *and* $`cc(H_{12}) = 4`$.

**Proposition 2.** *No connected graph with at most 11 vertices has* $`cc(G) \ge 4`$. *Hence the least order of a
connected graph with* $`cc(G) = 4`$ *is 12, and the least order of a connected graph with* $`cc(G) - c(G) \ge 2`$ *is 12
or 13.*

## 2. Proof of Propositions 1 and 2

Both games are finite, so each is decided by retrograde analysis: starting from the positions in which the cops have
won, a position is marked won for the cops if, with the cops to move, some move leads to a won position, or, with the
robber to move, every move does. With $`k`$ cops, the cops win the game if some placement of the cops is won for
every placement of the robber. Two separately written programs carry this out, one over all cop positions with a
bitmask encoding and one by an attractor computation on an explicit game graph. Both find that one cop loses and two
cops win the ordinary game on $`G_{13}`$, and that three attacking cops lose and four win. For $`H_{12}`$ they find
$`c = 3`$ and $`cc = 4`$. As a check, both give $`c = 2`$ and $`cc = 4`$ for the graph $`G_2`$ of [1].

For Proposition 2, (1) gives $`cc(G) \le \gamma(G)`$, so a graph with $`cc(G) \ge 4`$ has $`\gamma(G) \ge 4`$. A vertex of
degree $`\Delta`$ together with the $`n - \Delta - 1`$ vertices outside its closed neighbourhood dominates $`G`$, so
$`\gamma(G) \le n - \Delta`$ and $`\Delta \le n - 4`$. Every connected graph with at most 10 vertices, and every connected
graph on 11 vertices with maximum degree at most 7, was searched: 9,862 and 738,353 of them have $`\gamma \ge 4`$, and
none has $`cc \ge 4`$. With Proposition 1 this gives the least orders stated, since (1) also gives
$`cc(G) - c(G) \le c(G)`$, so $`cc(G) - c(G) \ge 2`$ forces $`cc(G) \ge 4`$. $`\blacksquare`$

## 3. Searches

On 12 vertices, no connected graph with every degree between 2 and 5 has $`c = 2`$ and $`cc = 4`$ (333,204,830 graphs,
of which 3,917,799 have $`\gamma \ge 4`$ and only $`H_{12}`$ has $`cc = 4`$). Graphs on 12 vertices with a vertex of
degree 1 or of degree 6 to 8 have not been searched, so 12 is not yet excluded for Question 7.2. Among the
$`C_4`$-free graphs with minimum degree at least 3, the search found 1, 7 and 47 graphs with $`cc = 4`$ on 12, 13 and 14
vertices. One of those on 13 vertices is $`G_{13}`$, and the one on 14 vertices with $`c = 2`$ is isomorphic to $`G_2`$.

## 4. Discussion

$`G_{13}`$ is $`H_{12}`$ with one vertex joined to 0, 5, 6 and 9 and the edge 10–11 added. It has 8 automorphisms, three
triangles and no 4-cycle, and $`\gamma(G_{13}) = 4`$, so (1) is tight on the right for $`G_{13}`$. Whether some graph on
12 vertices has $`c = 2`$ and $`cc = 4`$ remains open.

## Appendix A. Verification

The script below needs Python and networkx. It builds $`G_{13}`$ and $`H_{12}`$ and prints their sizes, degrees, the
domination number of $`G_{13}`$ (4), whether it contains a 4-cycle (no), its number of triangles (3), and the girth of
$`H_{12}`$ (5).

```python
import itertools, networkx as nx
E = [(0, 5), (0, 7), (0, 8), (0, 12), (1, 6), (1, 7), (1, 11), (2, 6), (2, 8), (2, 10), (3, 7), (3, 9), (3, 10),
     (4, 8), (4, 9), (4, 11), (5, 10), (5, 11), (5, 12), (6, 9), (6, 12), (9, 12), (10, 11)]
G = nx.Graph(E)
gamma = next(k for k in range(1, 14) if any(nx.is_dominating_set(G, S) for S in itertools.combinations(G, k)))
c4 = any(len(set(G[a]) & set(G[b])) >= 2 for a, b in itertools.combinations(G, 2))
print(G.number_of_nodes(), G.number_of_edges(), sorted({d for _, d in G.degree()}), "domination number", gamma,
      "contains C4:", c4, "triangles:", sum(nx.triangles(G).values()) // 3)
H = G.copy(); H.remove_node(12); H.remove_edge(10, 11)
print("H12:", H.number_of_nodes(), sorted({d for _, d in H.degree()}), "girth", nx.girth(H))
```

The repository's game solvers decide whether $`k`$ cops win, in the ordinary game (last argument 0) or against an
attacking robber (1). This program is in Python and takes under a minute for four cops; the first prints
`False` and the second `True`.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
echo 'L?ABEagE`gH``c' | python src/cops/cops_check.py 3 1
echo 'L?ABEagE`gH``c' | python src/cops/cops_check.py 4 1
```

<details><summary>graph6</summary>

```
G13  L?ABEagE`gH``c
H12  K?ABEagE`gH_
```
</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent code.

## References

1. F. Brendle, A. Lacaze-Masmonteil and T. Ueckerdt, *The game of Cops and Attacking Robbers: when the cops need
   backup*, preprint (2026), [arXiv:2612.35905](https://arxiv.org/abs/2612.35905).
2. R. Shankar, *Least order of a graph needing four cops against an attacking robber*, conjecture-lab (24 December
   2026), [github.com/RyGuy108/conjecture-lab](https://github.com/RyGuy108/conjecture-lab/tree/main/problems/attacking_robber_small).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
