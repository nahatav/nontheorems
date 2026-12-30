<h1 align="center">A clique with a short tail against an upper bound on distance energy</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by an exact computation, and every value again by separately written code. Authors' review: not contacted. Others published this first, and the note credits them. Earlier work last searched on 29 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Caporossi, Chasset and Furtula [1, Conjecture 5] proposed an upper bound on the distance energy of a
connected graph with $`n`$ vertices and $`m`$ edges, for $`(n-2)(n-3)/2 \le m \le n(n-3)/2`$. The graph
$`F_9`$, a clique on six vertices with a seventh vertex joined to four of them and a path of two more vertices, has
$`n = 9`$, $`m = 21`$ and distance energy $`28.6718`$. The bound is $`360/13 \approx 27.6923`$. The same construction
$`F_n`$ breaks the bound for every $`n`$ from 6 to 10, and the path $`P_5`$ breaks it at $`n = 5`$. The proof is a
computation in exact arithmetic. A search of all connected graphs with edge counts in the stated range shows that the
bound fails for some $`m`$ at every order from 5 to 10, always near the lower end of the range, and nowhere else,
and that it holds for every graph on 11 vertices. The refutation itself is not new: Omar [4] found the same graphs
failing at the same twelve pairs $`(n, m)`$ on 7 December 2026. What this note adds is the search of all graphs,
which shows that those twelve pairs are the only failures up to 11 vertices.

<p align="center">
  <img src="figures/ccf-distance-energy.png" width="520" alt="A six-vertex complete graph, a seventh vertex x joined to four of its vertices, and a path from x through y to z.">
  <br>
  <sub>Figure 1. The graph <i>F</i><sub>9</sub>: 9 vertices and 21 edges, distance energy ≈ 28.6718, above the bound 360/13 ≈ 27.6923.</sub>
</p>

## 1. Introduction

For a connected graph $`G`$ the distance matrix $`D(G)`$ holds the distances between vertices, and the distance
energy $`ED(G)`$ is the sum of the absolute values of its eigenvalues. Caporossi, Chasset and Furtula [1] used the
AutoGraphiX system to find graphs of extreme distance energy for given $`n`$ and $`m`$ and stated, as their
Conjecture 5: for a graph on $`n`$ vertices with $`(n-2)(n-3)/2 \le m \le n(n-3)/2`$ edges,

```math
ED(G) \;\le\; \frac{4n(n^2 - 2m - n)}{n^2 - 2m}, \qquad\qquad (1)
```

with equality for complete multipartite graphs. Distance energy is defined only for connected graphs, so we read (1)
for connected $`G`$. For $`n \ge 6`$ let $`F_n`$ be the graph made of a clique on the vertices $`v_1, \ldots, v_{n-3}`$,
a vertex $`x`$ joined to $`v_1, \ldots, v_{n-5}`$, and the path $`x y z`$. It has
$`\binom{n-3}{2} + (n - 5) + 2 = (n-2)(n-3)/2`$ edges, the lower end of the range in (1). It is a clique with a path
appended and some edges from the clique to the first vertex of the path, the shape that the same paper's Conjecture 4
predicts for the maximisers when $`m \le (n-2)(n-3)/2`$.

**Proposition 1.** *For* $`6 \le n \le 10`$ *the graph* $`F_n`$ *violates (1). For* $`n = 9`$*,*
$`ED(F_9) > 28.67 > 360/13`$*.*

## 2. Proof of Proposition 1

The distance matrix has trace 0, so $`ED(G)`$ is twice the sum of its positive eigenvalues. For each $`n`$ we compute
the characteristic polynomial of the integer matrix $`D(F_n)`$ exactly, isolate its real roots in rational intervals
of width $`10^{-12}`$, and add the lower ends of the intervals of the positive roots. Twice this sum is a lower bound
on $`ED(F_n)`$, and in every case it exceeds the right-hand side of (1), a rational number. Table 1 gives the values.
$`\blacksquare`$

<p align="center"><sub>Table 1. Distance energy of F<sub>n</sub> against the bound (1), with m = (n − 2)(n − 3)/2.</sub></p>

<table align="center">
  <tr><th><i>n</i></th><th><i>m</i></th><th>ED(<i>F<sub>n</sub></i>)</th><th>bound (1)</th></tr>
  <tr><td align="right">6</td><td align="right">6</td><td align="right">21.3359</td><td align="right">18</td></tr>
  <tr><td align="right">7</td><td align="right">10</td><td align="right">23.8247</td><td align="right">21.2414</td></tr>
  <tr><td align="right">8</td><td align="right">15</td><td align="right">26.2683</td><td align="right">24.4706</td></tr>
  <tr><td align="right">9</td><td align="right">21</td><td align="right">28.6718</td><td align="right">27.6923</td></tr>
  <tr><td align="right">10</td><td align="right">28</td><td align="right">31.0403</td><td align="right">30.9091</td></tr>
</table>

At $`n = 5`$ the range in (1) starts at $`m = 3`$, so it contains the trees. The path $`P_5`$ has $`m = 4`$ and
distance energy $`16.5764`$, above the bound $`240/17 \approx 14.1176`$.

## 3. A search of all graphs to 11 vertices

For every $`n`$ from 5 to 10 and every $`m`$ in the range of (1), we computed the distance energy of every connected
graph with $`n`$ vertices and $`m`$ edges from `nauty-geng`. Table 2 lists the pairs $`(n, m)`$ where some graph exceeds
the bound; at every other pair in the range the bound holds. The failures sit at the lowest one to three values of
$`m`$, and at $`m = (n-2)(n-3)/2`$ the largest distance energy is attained by $`F_n`$ for every $`n`$ from 6 to 10. At $`n = 9`$ and $`n = 10`$ the failures
occur only at $`m = (n-2)(n-3)/2`$, by $`F_9`$ and one other graph at $`n = 9`$, and by $`F_{10}`$ alone at
$`n = 10`$.

<p align="center"><sub>Table 2. The pairs (n, m) at which the bound (1) fails, and the number of connected graphs that exceed it.</sub></p>

<table align="center">
  <tr><th><i>n</i></th><th><i>m</i></th><th>graphs</th><th>above (1)</th></tr>
  <tr><td align="right">5</td><td align="right">4, 5</td><td align="right">3, 5</td><td align="right">2, 1</td></tr>
  <tr><td align="right">6</td><td align="right">6, 7, 8</td><td align="right">13, 19, 22</td><td align="right">8, 5, 1</td></tr>
  <tr><td align="right">7</td><td align="right">10, 11, 12</td><td align="right">132, 138, 126</td><td align="right">19, 6, 1</td></tr>
  <tr><td align="right">8</td><td align="right">15, 16</td><td align="right">1515, 1290</td><td align="right">10, 2</td></tr>
  <tr><td align="right">9</td><td align="right">21</td><td align="right">21817</td><td align="right">2</td></tr>
  <tr><td align="right">10</td><td align="right">28</td><td align="right">394820</td><td align="right">1</td></tr>
</table>

For $`n \ge 11`$ the graph $`F_n`$ satisfies (1), and the margin grows: $`ED(F_n)`$ is below the bound by $`0.74`$ at
$`n = 11`$ and by $`30.6`$ at $`n = 40`$. So the failures are confined to small orders as far as we can see, and
whether (1) holds for all $`n \ge 11`$ is open. At $`n = 11`$ we checked every connected graph in the range,
$`36 \le m \le 44`$ (17,388,811 graphs, 8,639,030 of them with $`m = 36`$): none exceeds the bound, and at
$`m = 36`$ the largest distance energy, $`33.3782`$ against the bound $`34.1224`$, is again that of $`F_{11}`$.

## 4. Discussion

At $`m = (n-2)(n-3)/2`$ the ranges of Conjectures 4 and 5 of [1] meet, and for $`n \le 10`$ the graph that
Conjecture 4 predicts there has larger distance energy than Conjecture 5 allows. The lower end of the range in (1) may
have been meant to start higher for small $`n`$. As printed, (1) is false. The paper [1] is a GERAD report; we found
no later version. Its conjecture that a complete multipartite graph with $`r`$ parts of size at least 2 has distance
energy $`4(n - r)`$ was proved by Stevanović, Milošević, Híc and Pokorný [2]. None of the 28 works that OpenAlex
lists as citing [1] treats (1), as far as their titles and abstracts show, and the 2013 AutoGraphiX survey [3] only
lists [1]. The survey of distance spectra by Aouchiche and Hansen [5] restates Conjecture 4 of [1], for the
path-complete graph, but not (1).

Omar [4] refuted (1) before us, in a GitHub repository dated 7 December 2026. The counterexamples there are the
path-complete graphs $`PK_{n,m}`$ at twelve pairs $`(n, m)`$ with $`5 \le n \le 10`$. $`F_n`$ is the path-complete
graph with $`m = (n-2)(n-3)/2`$, and the twelve pairs are those of Table 2. The same work refutes Conjecture 4 of [1]
for every $`n \ge 12`$ with complete multipartite graphs, and shows that the equality clause of (1) fails at
$`K_{5,4,3}`$. Our contribution is the exhaustive search of Section 3: no other pair fails up to 10 vertices, and
(1) holds for every graph on 11 vertices.

## Appendix A. Verification

This script needs only numpy and networkx. It prints the distance energy of $`F_9`$ and the bound.

```python
import networkx as nx, numpy as np
n = 9
G = nx.complete_graph(n - 3); x, y, z = n - 3, n - 2, n - 1
G.add_edges_from((x, i) for i in range(n - 5)); G.add_edges_from([(x, y), (y, z)])
m = G.number_of_edges()
ED = np.abs(np.linalg.eigvalsh(nx.floyd_warshall_numpy(G))).sum()
print(m, ED, 4 * n * (n * n - 2 * m - n) / (n * n - 2 * m))
```

Then the repository's exact check:

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_ccf_distance_energy.py
```

It prints `OK: CCF Conjecture 5 fails for F_n, 6 <= n <= 10, and at n = 5`. The search is
`src/agx/ccf_distance_energy.py` (numpy, input from `nauty-geng -c n m:m`).

<details><summary>Edge list and graph6</summary>

$`F_9`$ has graph6 code `HCZUmnV`: the clique on $`0, \ldots, 5`$, the vertex $`6`$ joined to $`0, 1, 2, 3`$, and the
edges $`67`$ and $`78`$. $`F_{10}`$ is `ICZUmnVtw`.
</details>

## Acknowledgements

The searches, the checks and a draft of this note were made with the help of AI models. Every value was recomputed with
independent code, and Proposition 1 is checked in exact arithmetic by the verification script.

## References

1. G. Caporossi, E. Chasset, and B. Furtula, *Some conjectures and properties on distance energy*, Les Cahiers du
   GERAD G-2009-64, 2009.
2. D. Stevanović, M. Milošević, P. Híc, and M. Pokorný, *Proof of a conjecture on distance energy of complete
   multipartite graphs*, MATCH Commun. Math. Comput. Chem. **70** (2013), no. 1, 157–162.
3. M. Aouchiche, G. Caporossi, and P. Hansen, *Variable neighborhood search for extremal graphs. 28. AutoGraphiX
   after fifteen years*, Les Cahiers du GERAD G-2013-12, 2013.
4. Omar (GitHub user omar7550), *Refutation and exact diameter-2 phase transition for Aouchiche–Hansen (LAA 2014)
   Conjecture 8.13 / Caporossi–Chasset–Furtula (2009) Conjectures 4 & 5 on maximal distance energy*, repository
   ml-optimization-frontiers, folder aouchiche-hansen-laa2014-conj813-distance-energy, 7 December 2026,
   https://github.com/omar7550/ml-optimization-frontiers.
5. M. Aouchiche and P. Hansen, *Distance spectra of graphs: a survey*, Linear Algebra Appl. **458** (2014), 301–386.

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
