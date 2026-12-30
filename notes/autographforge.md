<h1 align="center">Counterexamples to 158 AutoGraphForge statements about graph invariants</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand and an exact computation, and every value again by separately written code. Authors' review: pending. Others published part of this first, and the note credits them. Earlier work last searched on 28 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* AutoGraphForge [1] publishes machine-generated inequalities and implications between graph invariants,
each of which held on all 348,207 graphs in its test set. We show that 158 of them are false, each by an explicit
graph whose invariants are computed by two independent programs. As an example, statement `94a61388` asserts that a
$`K_4`$-free claw-free graph has connected zero forcing number at most twice its independence number; a graph on 12
vertices has connected zero forcing number 9 and independence number 4. We give a short proof of this case.
Twenty of the 158 had already been refuted: nineteen by M. Llorens Giménez [2], by paths, cycles and complete
bipartite graphs, and one by sparklesviii23 [3], with the rook's graph; they are marked † in Table 1. We know of no
earlier refutation of the other 138.

<p align="center">
  <img src="figures/autographforge.png" width="380" alt="A triangle with a triangle hanging from each corner">
  <br>
  <sub>Figure 1. The graph <i>G</i> on 12 vertices: a triangle with a triangle hanging from each corner.</sub>
</p>

## 1. Introduction

The statements of [1] appear below under their own identifiers, with the invariant names used in its code. A zero
forcing set of a graph is a set of initially blue vertices from which every vertex turns blue under the rule that a
blue vertex with exactly one white neighbor turns that neighbor blue. The connected zero forcing number $`Z_c(G)`$ is
the least size of a zero forcing set that induces a connected subgraph, and $`\alpha(G)`$ is the independence number.
Statement `94a61388` says that every $`K_4`$-free and claw-free graph $`G`$ satisfies

```math
Z_c(G) \;\le\; 2\,\alpha(G). \qquad\qquad (1)
```

**Proposition 1.** *The graph* $`G`$ *of Figure 1 is* $`K_4`$*-free and claw-free, and*
$`Z_c(G) = 9 > 8 = 2\,\alpha(G)`$*. Hence* $`G`$ *violates (1).*

## 2. Proof of Proposition 1

The graph consists of a central triangle $`x_1 x_2 x_3`$ and three outer triangles $`a_i b_i c_i`$, with $`a_i`$ joined
to $`x_i`$. In the labels of Appendix A the central triangle is 7, 8, 9, and the outer triangles are 1, 2, 3 and
6, 4, 5 and 10, 0, 11, listed with $`a_i`$ first. Every vertex has degree at most 3, and the neighbors of each vertex
of degree 3 contain an edge but no triangle, so $`G`$ is claw-free and $`K_4`$-free. The four triangles partition the
vertices, so $`\alpha(G) \le 4`$, and $`\{b_1, b_2, b_3, x_1\}`$ is independent, so $`\alpha(G) = 4`$.

For the lower bound on $`Z_c`$, note that $`b_i`$ and $`c_i`$ have the same closed neighborhood. A zero forcing set
$`S`$ must contain one of them: otherwise, consider the first of the two to turn blue, say $`b_i`$, forced by a vertex
$`w`$. Then $`w`$ is adjacent to $`b_i`$, hence also to $`c_i`$, which is still white, so $`w`$ has two white
neighbors and cannot force. So $`S`$ meets each pair $`\{b_i, c_i\}`$. If $`S`$ also induces a connected subgraph, it
contains a path from the triangle $`a_1 b_1 c_1`$ to the other outer triangles, and any such path passes through
$`a_1`$ and then $`x_1`$; likewise for $`i = 2, 3`$. So $`S`$ contains one of $`b_i, c_i`$ together with $`a_i`$ and
$`x_i`$ for each $`i`$, and $`\lvert S\rvert \ge 9`$.

Conversely, $`S = \{a_i, b_i, x_i : i = 1, 2, 3\}`$ induces a connected subgraph, and each $`b_i`$ has $`c_i`$ as its only
white neighbor, so $`S`$ forces every vertex. Hence $`Z_c(G) = 9`$. $`\blacksquare`$

## 3. The other statements

Appendix B lists all 158 statements that fail, with the two values on the graph found for each. A single number is
exact. An interval $`[a, b]`$ is a certified range, used for large graphs, and the statement fails because the range
of one side lies entirely beyond the other. Each graph's invariants were computed by two separate programs, with exact
solvers for the small graphs.

## 4. Discussion

Many of the statements overlap or fail for the same few reasons; for instance, the graph of Figure 1 refutes six
statements at once. Every statement held on the 348,207 graphs tested in [1], while the counterexamples here have
between 12 and 900 vertices.

After this note first appeared we found that 19 of the statements in Table 1, all from the second round of searching,
had been refuted earlier by Llorens Giménez [2], who posted 265 refuted AutoGraphForge statements in early December
2026. The statement identifiers there are computed differently, so the overlap was found by comparing the statements
themselves. Those 19 are credited to [2] and marked †. A later recheck found that `45b157e7` had been refuted on
6 December 2026 by sparklesviii23 [3], with the 5 × 5 rook's graph and an unbounded family; it is credited to [3] and
also marked †.

## Appendix A. Verification

The script below needs Python and networkx. It checks that the graph is $`K_4`$-free and claw-free, and finds the
independence number and the connected zero forcing number by trying every vertex set.

```python
import itertools, networkx as nx
G = nx.Graph([(0, 10), (0, 11), (1, 2), (1, 3), (1, 7), (2, 3), (4, 5), (4, 6), (5, 6), (6, 8), (7, 8), (7, 9),
              (8, 9), (9, 10), (10, 11)])
V = list(G)
k4_free = not any(all(G.has_edge(a, b) for a, b in itertools.combinations(S, 2)) for S in itertools.combinations(V, 4))
claw_free = not any(not any(G.has_edge(a, b) for a, b in itertools.combinations(L, 2))
                    for v in V for L in itertools.combinations(G[v], 3))
alpha = max(r for r in range(len(V) + 1) for S in itertools.combinations(V, r)
            if not any(G.has_edge(a, b) for a, b in itertools.combinations(S, 2)))
def forces_all(S):                                  # zero forcing: a blue vertex with one white neighbour turns it blue
    blue = set(S); changed = True
    while changed:
        changed = False
        for v in list(blue):
            white = [u for u in G[v] if u not in blue]
            if len(white) == 1: blue.add(white[0]); changed = True
    return len(blue) == len(V)
czf = min(r for r in range(1, len(V) + 1) for S in itertools.combinations(V, r)
          if nx.is_connected(G.subgraph(S)) and forces_all(S))
print(k4_free, claw_free, alpha, czf)               # True True 4 9
```

In the repository every value in Appendix B is computed by two separate programs, with exact solvers for the small
graphs. The graphs are in [agf_witnesses.jsonl](../verify/results/agf_witnesses.jsonl) (the first 45) and
[agf_witnesses2.jsonl](../verify/results/agf_witnesses2.jsonl) (the other 113), in sparse6, one line per identifier.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
g++ -O2 -o verify/droman verify/droman.cpp
python verify/check_agf.py verify/droman
cd verify && python check_agf2.py ../results/agf_witnesses2.jsonl out.jsonl
```

The `g++` line builds the exact solver for the double Roman domination number, which five statements need; without it
the script checks the other 40 and lists those five as needing the solver.

<details><summary>Edge list and graph6 of the graph in Figure 1</summary>

0–10, 0–11, 1–2, 1–3, 1–7, 2–3, 4–5, 4–6, 5–6, 6–8, 7–8, 7–9, 8–9, 9–10, 10–11

graph6 `KJ?GY?B?[?o@`
</details>

## Appendix B. The 158 statements that fail

<details open><summary>Table 1. Every statement that fails, with the order of the counterexample and the two values on it († refuted earlier, in [2] or [3])</summary>

| ID | Statement | Vertices | Values on the graph found |
|---|---|---|---|
| `8702d99c` | If G is claw-free and regular, then radius ≤ sub total domination. | 20 | sub total domination = 4; radius = 5 |
| `fed20862` | If G is K₄-free and regular, then radius ≤ sub total domination. | 24 | radius = 9; sub total domination = 8 |
| `7bf9e6f0` | If G is planar and regular, then radius ≤ sub total domination. | 24 | radius = 9; sub total domination = 8 |
| `188cf6d6` | If G is cubic, then radius ≤ min maximal matching. | 24 | min maximal matching = 8; radius = 9 |
| `718789c4` | If G is bipartite and cubic, then vertex clique cover ≤ 4 · radius − 5. | 32 | vertex clique cover = 16; radius = 5 |
| `0585b2c9` | If G is Eulerian and regular, then burning ≤ 2/9 · sub total domination + 28/9. | 32 | sub total domination = 8; burning = [5, 9] |
| `8391bd64` | If G is regular, then double Roman domination ≤ 3 · slater + 3. | 35 | double Roman domination = 17; slater = 4 |
| `4351bdef` | If G is nontrivial, then double Roman domination ≤ 13/4 · residue + 5/2. | 35 | double Roman domination = 17; residue = 4 |
| `7ab7d491` | If G is triangle-free, then double Roman domination ≤ 4 · residue. | 36 | double Roman domination = 17; residue = 4 |
| `b87b8f57` | If G is bipartite and regular, then double Roman domination ≤ 4 · slater. | 36 | double Roman domination = 17; slater = 4 |
| `45b157e7`† | If G is claw-free and Eulerian, then vertex clique cover + 2 ≤ triameter. | 40 | triameter = 9; vertex clique cover = [8, 20] |
| `f28b8f82` | If G is cubic and triangle-free, then double Roman domination ≤ 16/11 · Roman domination + 15/11. | 42 | double Roman domination = 35; Roman domination = 23 |
| `2a57492e` | If G is claw-free and subcubic, then vertex clique cover ≤ 3/2 · diameter. | 48 | vertex clique cover = [16, 24]; diameter = 10 |
| `f293a8b6` | If G is Eulerian, then slater + 2 ≤ triameter. | 57 | triameter = 12; slater = 11 |
| `649dd4f5` | If G is bipartite and cubic, then slater + 4 ≤ triameter. | 60 | triameter = 18; slater = 15 |
| `f44a9ac6` | If G is bipartite and cubic, then 1/4 · total domination + 3/2 ≤ radius. | 60 | total domination = [20, 24]; radius = 6 |
| `87672ba7` | If G is bipartite and cubic, then vertex clique cover ≤ 3/2 · triameter − 5. | 60 | vertex clique cover = 30; triameter = 18 |
| `45ea11cf` | If G is cubic, then double Roman domination ≤ 45. | 64 | double Roman domination = [48, 57] |
| `76d36607` | If G is claw-free and Eulerian, then double Roman domination ≤ 8/3 · triameter − 5. | 75 | double Roman domination = [25, 36]; triameter = 11 |
| `961eaa0f` | If G is claw-free and connected, then well splitting ≤ 2 · chromatic − 1. | 75 | chromatic = 5; well splitting = [12, 75] |
| `fd221b69` | If G is K₄-free and claw-free, then outer connected domination ≤ 2 · diameter − 1. | 90 | diameter = 9; outer connected domination = [18, 90] |
| `f0f4e772` | If G is claw-free and subcubic, then vertex clique cover ≤ 2 · radius. | 90 | vertex clique cover = [30, 45]; radius = 10 |
| `aab7de45` | If G is nontrivial, then double Roman domination ≤ 21/8 · triameter + 3. | 100 | triameter = 23; double Roman domination = [75, 93] |
| `d97b101f` | If G is cubic, then double Roman domination ≤ 42/13 · triameter − 87/13. | 100 | triameter = 23; double Roman domination = [75, 93] |
| `3117e8cc` | If G is regular, then 1/6 · sub total domination + 5/3 ≤ burning. | 100 | sub total domination = 15; burning = 4 |
| `fc4a8c17` | If G is regular, then outer connected domination ≤ 4 · radius − 3. | 100 | radius = 5; outer connected domination = [20, 100] |
| `af0e16c1` | If G is Eulerian and regular, then burning ≤ 1/7 · radius + 31/7. | 100 | radius = 10; burning = [6, 11] |
| `e40103c6` | If G is K₄-free and Eulerian, then burning ≤ 1/7 · diameter + 31/7. | 100 | diameter = 10; burning = [6, 11] |
| `7f9a04b3` | If G is cubic and triangle-free, then 3/16 · min maximal matching + 23/16 ≤ radius. | 120 | radius = 7; min maximal matching = [36, 50] |
| `a7d1e383` | If G is K₄-free and cubic, then 2/15 · outer connected domination + 17/15 ≤ average shortest path length. | 120 | average shortest path length = 5.124; outer connected domination = [30, 120] |
| `c9bb8b3a` | If G is claw-free and Eulerian, then outer connected domination ≤ 4/3 · triameter − 3. | 150 | outer connected domination = [17, 150]; triameter = 13 |
| `aeab687b` | If G is claw-free and connected, then well splitting ≤ 3 · clique − 3. | 150 | clique = 5; well splitting = [17, 150] |
| `88ea56ad` | If G is claw-free and connected, then zero forcing ≤ 5/2 · clique − 1/2. | 150 | clique = 5; zero forcing = [16, 92] |
| `f23dccd4` | If G is claw-free and subcubic, then outer connected domination ≤ 2 · diameter − 1. | 180 | diameter = 17; outer connected domination = [45, 180] |
| `23622372` | If G is Eulerian and regular, then positive semidefinite zero forcing ≤ 3 · average degree − 4. | 200 | average degree = 8; positive semidefinite zero forcing = [40, 87] |
| `dd821cf8` | If G is K₄-free and cubic, then positive semidefinite zero forcing ≤ clique + 4. | 240 | clique = 2; positive semidefinite zero forcing = [7, 43] |
| `8ae42c1e` | If G is cubic, then positive semidefinite zero forcing ≤ 3/2 · clique + 3. | 240 | clique = 2; positive semidefinite zero forcing = [7, 43] |
| `4f01ee39` | If G is connected and subcubic, then positive semidefinite zero forcing ≤ clique + 4. | 240 | clique = 2; positive semidefinite zero forcing = [7, 43] |
| `b988bdb3` | If G is bipartite and cubic, then 1/2 · positive semidefinite zero forcing ≤ minimum degree. | 240 | minimum degree = 3; positive semidefinite zero forcing = [7, 43] |
| `5882e8a4` | If G is bipartite and Eulerian, then burning ≤ 1/2 · radius + 5/2. | 240 | radius = 6; burning = [6, 7] |
| `701f86ea` | If G is connected and cubic, then well splitting ≤ burning + 2. | 500 | well splitting = [14, 500]; burning = [8, 11] |
| `457a3db4` | If G is K₄-free and cubic, then well splitting ≤ burning + 2. | 500 | well splitting = [14, 500]; burning = [8, 11] |
| `64db1ba9` | If G is cubic, then positive semidefinite zero forcing ≤ diameter + 2. | 900 | positive semidefinite zero forcing = [24, 900]; diameter = 13 |
| `8082f1b1` | If G is cubic, then zero forcing ≤ diameter + 3. | 900 | diameter = 13; zero forcing = [24, 900] |
| `76cfb8e7` | If G is subcubic, then zero forcing ≤ 3 · average shortest path length. | 900 | average shortest path length = 7.912; zero forcing = [24, 900] |
| `bbbbd9fc` | If 15/4 · sub total domination − 3/2 < triameter, then G is not regular. | 12 | sub total domination = 3; triameter = 10 |
| `fc298cc2` | If G is K₄-free and chordal, then connected zero forcing ≤ 2 · vertex clique cover. | 12 | connected zero forcing = 9; vertex clique cover = 4 |
| `94a61388` | If G is K₄-free and claw-free, then connected zero forcing ≤ 2 · independence. | 12 | connected zero forcing = 9; independence = 4 |
| `bc7b388a` | If G is K₄-free and planar, then connected zero forcing ≤ 2 · independence. | 12 | connected zero forcing = 9; independence = 4 |
| `1ca97c15` | If G is K₄-free and subcubic, then connected zero forcing ≤ 2 · independence. | 12 | connected zero forcing = 9; independence = 4 |
| `75520410` | If G is K₄-free and subcubic, then connected zero forcing ≤ 2 · vertex clique cover. | 12 | connected zero forcing = 9; vertex clique cover = 4 |
| `41fedb83` | If G is claw-free and subcubic, then connected zero forcing ≤ 2 · sub total domination. | 12 | connected zero forcing = 9; sub total domination = 4 |
| `94cfa6f1` | If G is claw-free and Eulerian, then two forcing ≤ largest Laplacian eigenvalue − 2. | 15 | largest Laplacian eigenvalue = [10.85, 10.85; two forcing = 9] |
| `e7bfe25e` | If smallest adjacency eigenvalue ≤ -3/2 · residue, then G is not chordal. | 15 | residue = 2; smallest adjacency eigenvalue = [-3.374, -3.37] |
| `1f738762` | If positive semidefinite zero forcing ≤ 1/17 · residue + 16/17, then G is connected and triangle-free. | 20 | positive semidefinite zero forcing = 2; residue = 18 |
| `18daf2cb`† | If positive semidefinite zero forcing ≤ 1/17 · residue + 16/17, then G is planar and triangle-free. | 20 | positive semidefinite zero forcing = 2; residue = 18 |
| `fb0a2f18` | If positive semidefinite zero forcing ≤ 1/17 · residue + 16/17, then G is triangle-free. | 20 | positive semidefinite zero forcing = 2; residue = 18 |
| `7d33b243` | If radius < 1/6 · three rainbow domination + 1/2, then G is not regular. | 20 | radius = 2; three rainbow domination = 10 |
| `fe47c4e2` | If radius ≤ 1/5 · three rainbow domination, then G is not regular. | 20 | radius = 2; three rainbow domination = 10 |
| `0bda6975` | If G is K₄-free and Eulerian, then two forcing ≤ largest Laplacian eigenvalue − 2. | 22 | largest Laplacian eigenvalue = [6.907, 6.907; two forcing = 5] |
| `d852c954` | If G is Eulerian and regular, then double Roman domination ≤ 3/2 · Roman domination + 1/2. | 22 | double Roman domination = 16; Roman domination = 10 |
| `e10a8cda` | If 7/8 · Roman domination + 3/2 ≤ two rainbow domination, then G is not cubic. | 24 | Roman domination = 12; two rainbow domination = 12 |
| `b112d4be` | If 3/2 · slater = chromatic, then G is K₄-free. | 24 | chromatic = 6; slater = 4 |
| `28eee0c2` | If G is claw-free and cubic, then positive semidefinite zero forcing ≤ 2/3 · diameter + 7/3. | 24 | diameter = 5; positive semidefinite zero forcing = 6 |
| `4b1f3a5c` | If G is claw-free and cubic, then two rainbow domination ≤ 4 · burning − 6. | 24 | burning = 4; two rainbow domination = 12 |
| `da5c399e` | If clique = 3/2 · slater, then G is K₄-free. | 24 | clique = 6; slater = 4 |
| `81e12502` | If slater = 3/4 · residue − 5/4, then G is not claw-free. | 24 | residue = 7; slater = 4 |
| `b3f205da` | If well splitting = 1/4 · domination + 1/2, then G is not cubic. | 24 | domination = 6; well splitting = 2 |
| `7327277f` | If well splitting = 1/4 · slater + 1/2, then G is not cubic. | 24 | slater = 6; well splitting = 2 |
| `cf067e13` | If G is Eulerian and regular, then three rainbow domination ≤ 4/3 · triameter. | 25 | three rainbow domination = 13; triameter = 9 |
| `0ff1d429` | If 4 · radius = annihilation, then G is not subcubic. | 26 | annihilation = 16; radius = 4 |
| `a31b7d0b` | If G is Eulerian and planar, then two rainbow domination ≤ 2 · residue. | 27 | residue = 8; two rainbow domination = 18 |
| `5f02a52f` | If 4 · radius − 2 ≤ vertex clique cover, then G is not cubic. | 28 | radius = 4; vertex clique cover = 14 |
| `6a4b2cdd` | If G is cubic and triangle-free, then two rainbow domination ≤ 7/2 · radius − 2. | 28 | radius = 4; two rainbow domination = 13 |
| `f63e0022`† | If 4 · well splitting < burning, then G is not Eulerian. | 28 | burning = 5; well splitting = 1 |
| `cedc82fd` | If average shortest path length < 1/6 · vertex clique cover + 5/6, then G is not cubic. | 28 | average shortest path length = 383/126; vertex clique cover = 14 |
| `d420d373`† | If burning < 1/7 · two rainbow domination + 12/7, then G is not regular. | 28 | burning = 3; two rainbow domination = 10 |
| `09227000` | If minimum degree ≤ 2/9 · vertex clique cover, then G is not cubic. | 28 | minimum degree = 3; vertex clique cover = 14 |
| `adf1e30c` | If second largest adjacency eigenvalue < 6/19 · vertex clique cover − 25/19, then G is not cubic. | 28 | second largest adjacency eigenvalue = [2.611, 2.611; vertex clique cover = 14] |
| `713e4e72` | If 1/2 · total zero forcing + 5/2 ≤ average degree, then G is not triangle-free. | 29 | average degree = 150/29; total zero forcing = 5 |
| `2873d93f` | If 11/18 · zero forcing + 37/18 ≤ average degree, then G is not triangle-free. | 29 | average degree = 150/29; zero forcing = 5 |
| `b40de688`† | If 3/2 · average shortest path length ≤ radius, then G is not tree. | 29 | average shortest path length = 1040/203; radius = 8 |
| `222a6739` | If 2 · average degree ≤ clique, then G is not Eulerian. | 29 | average degree = 90/29; clique = 7 |
| `bf21af7d`† | If burning = 1/7 · edge cover + 10/7, then G is not subcubic. | 29 | burning = 4; edge cover = 18 |
| `d2e9e1a8` | If positive semidefinite zero forcing ≤ 1/16 · restrained domination + 7/8, then G is connected and triangle-free. | 29 | positive semidefinite zero forcing = 2; restrained domination = 18 |
| `5fb39670` | If positive semidefinite zero forcing ≤ 1/16 · restrained domination + 7/8, then G is planar and triangle-free. | 29 | positive semidefinite zero forcing = 2; restrained domination = 18 |
| `2fda64c9` | If positive semidefinite zero forcing ≤ 1/16 · restrained domination + 7/8, then G is triangle-free. | 29 | positive semidefinite zero forcing = 2; restrained domination = 18 |
| `e23e0b6b`† | If vertex clique cover = 5/4 · min maximal matching + 5/2, then G is not regular. | 29 | min maximal matching = 10; vertex clique cover = 15 |
| `5f0f29c5` | If 25/16 · clique − 9/8 ≤ second largest adjacency eigenvalue, then G is K₄-free. | 30 | clique = 4; second largest adjacency eigenvalue = [5.541, 5.541] |
| `81873c16` | If G is K₄-free and cubic, then two rainbow domination ≤ 4 · radius − 3. | 30 | radius = 4; two rainbow domination = 14 |
| `2828dd22` | If radius < 3/11 · two rainbow domination + 5/11, then G is not cubic. | 30 | radius = 4; two rainbow domination = 14 |
| `b8b2870f` | If slater ≤ 3/7 · vertex cover − 1/7, then G is not tree. | 30 | slater = 5; vertex cover = 12 |
| `b01e6bf5` | If chromatic + 2 < slater, then G is K₄-free. | 31 | chromatic = 4; slater = 7 |
| `491ae489` | If radius = 1/4 · edge cover, then G is not subcubic. | 31 | edge cover = 16; radius = 4 |
| `1d8d4fb7` | If 2/3 · size + 1 ≤ annihilation, then G is planar. | 32 | annihilation = 26; size = 37 |
| `c8a21b53` | If radius = 1/4 · edge cover, then G is not cubic. | 32 | edge cover = 16; radius = 4 |
| `63506bb1` | If 2 · positive semidefinite zero forcing ≤ diameter, then G is not cubic. | 36 | diameter = 10; positive semidefinite zero forcing = [3, 4] |
| `a4fb9596` | If 2 · positive semidefinite zero forcing ≤ restrained domination, then G is not cubic. | 36 | positive semidefinite zero forcing = [3, 4]; restrained domination = [9, 36] |
| `7eb2537e` | If radius = 2/7 · edge cover − 1/7, then G is not cubic. | 36 | edge cover = 18; radius = 5 |
| `38681967` | If total domination = 5/7 · matching − 6/7, then G is not subcubic. | 36 | matching = 18; total domination = 12 |
| `6739d9c4` | If largest Laplacian eigenvalue < 1/9 · diameter + 35/9, then G is connected and planar. | 42 | diameter = 11; largest Laplacian eigenvalue = [5, 5] |
| `125f92ec` | If 7/6 · slater + 11/3 < residue, then G is not subcubic. | 44 | residue = 17; slater = 11 |
| `b1810681` | If positive semidefinite zero forcing ≤ 2/3 · average shortest path length, then G is connected and planar. | 44 | average shortest path length = 263/43; positive semidefinite zero forcing = [3, 4] |
| `24a8d82c`† | If average degree < 1/17 · slater + 16/17, then G is not connected. | 52 | average degree = 51/26; slater = 18 |
| `b5f20c3f`† | If average degree < 1/17 · domination + 16/17, then G is not Eulerian. | 55 | average degree = 2; domination = [19, 20] |
| `21853858` | If radius < 2/7 · residue + 5/7, then G is not regular. | 60 | radius = 4; residue = 12 |
| `2f809ff4`† | If spectral radius < 1/17 · zero adjacency eigenvalues count + 32/17, then G is not Eulerian. | 80 | spectral radius = [4, 4; zero adjacency eigenvalues count = 42] |
| `45545c9a` | If largest Laplacian eigenvalue < 1/14 · residue + 55/14, then G is planar. | 90 | largest Laplacian eigenvalue = [5, 5; residue = 23] |
| `3c5a74cb` | If largest Laplacian eigenvalue < 1/14 · residue + 55/14, then G is planar and subcubic. | 90 | largest Laplacian eigenvalue = [5, 5; residue = 23] |
| `20097c97` | If largest Laplacian eigenvalue < 1/17 · independence + 65/17, then G is not cubic. | 90 | independence = [30, 36]; largest Laplacian eigenvalue = [5, 5] |
| `1f845bd7` | If 10/3 · radius − 1/3 < residue, then G is not subcubic. | 100 | radius = 7; residue = 25 |
| `d4a9c073` | If 15/4 · radius − 11/4 < independent domination, then G is not cubic. | 100 | independent domination = [25, 34]; radius = 7 |
| `876d6cb8` | If 15/4 · radius − 11/4 < independent domination, then G is not subcubic. | 100 | independent domination = [25, 34]; radius = 7 |
| `36ceea9d` | If 2 · minimum degree + 1 ≤ well splitting, then G is not regular. | 100 | minimum degree = 6; well splitting = [15, 100] |
| `da209e95` | If 4 · radius − 3 < outer connected domination, then G is not regular. | 100 | outer connected domination = [15, 100]; radius = 4 |
| `6485afbe` | If 2 · minimum degree < well splitting, then G is not regular. | 100 | minimum degree = 6; well splitting = [15, 100] |
| `73476071`† | If 87 ≤ size, then G is not tree. | 100 | size = 99 |
| `ef1ec915` | If average shortest path length < 2/19 · independence + 17/19, then G is not cubic. | 100 | average shortest path length = 23909/4950; independence = [45, 48] |
| `54391c4e` | If average shortest path length < 2/19 · independence + 17/19, then G is not subcubic. | 100 | average shortest path length = 23909/4950; independence = [45, 48] |
| `a0bd3ab4` | If average shortest path length ≤ 1/5 · harmonic index + 3/5, then G is not tree. | 100 | average shortest path length = 147/25; harmonic index = 4887/140 |
| `7083f7be`† | If burning < 2/9 · residue + 14/9, then G is not regular. | 100 | burning = 4; residue = 13 |
| `ad0b028c` | If diameter < 1/3 · residue + 2/3, then G is not regular. | 100 | diameter = 8; residue = 25 |
| `6f33b56d` | If diameter < 1/3 · vertex cover + 2/3, then G is not tree. | 100 | diameter = 8; vertex cover = 26 |
| `aab66a4c` | If diameter < 1/5 · independence + 4/5, then G is not cubic. | 100 | diameter = 8; independence = [45, 48] |
| `595c06b2` | If diameter < 1/6 · vertex cover + 1/2, then G is not cubic. | 100 | diameter = 8; vertex cover = [52, 55] |
| `6438a5bb` | If diameter < 1/6 · vertex cover + 1/2, then G is not subcubic. | 100 | diameter = 8; vertex cover = [52, 55] |
| `2e13a625` | If diameter < 5/14 · residue + 9/14, then G is not subcubic. | 100 | diameter = 8; residue = 25 |
| `b672acef` | If diameter ≤ 1/3 · harmonic index, then G is not tree. | 100 | diameter = 8; harmonic index = 4887/140 |
| `1a5c65f1` | If radius < 2/13 · annihilation + 7/13, then G is not subcubic. | 100 | annihilation = 50; radius = 7 |
| `201b0a5a` | If radius < 2/15 · vertex cover + 3/5, then G is not cubic. | 100 | radius = 7; vertex cover = [52, 55] |
| `cef1d00d` | If radius < 2/15 · vertex cover + 3/5, then G is not subcubic. | 100 | radius = 7; vertex cover = [52, 55] |
| `fd66323d` | If radius < 1/3 · residue, then G is not regular. | 100 | radius = 7; residue = 25 |
| `1a65c66b` | If radius ≤ 1/5 · vertex cover, then G is not tree. | 100 | radius = 4; vertex cover = 26 |
| `91357758` | If 18/5 · average degree − 17/5 ≤ burning, then G is not cubic. | 120 | average degree = 3; burning = [9, 32] |
| `5dda9813` | If 5/13 · vertex cover + 48/13 < independent domination, then G is not cubic. | 120 | independent domination = [30, 40]; vertex cover = 60 |
| `23709162` | If burning < 1/4 · outer connected domination + 3/2, then G is not cubic. | 120 | burning = [6, 8]; outer connected domination = [30, 120] |
| `f83066b2`† | If burning < 1/9 · matching + 16/9, then G is not subcubic. | 120 | burning = [6, 8]; matching = 60 |
| `8868ad92`† | If burning ≤ 2/17 · edge cover + 26/17, then G is not subcubic. | 120 | burning = [6, 8]; edge cover = 60 |
| `c9821133` | If 25/13 · sub total domination + 15/13 ≤ edge cover, then G is not subcubic. | 127 | edge cover = 85; sub total domination = 43 |
| `01fe8b6b` | If 9/11 · total domination + 26/11 < residue, then G is not subcubic. | 127 | residue = 48; total domination = [43, 52] |
| `f97e1945`† | If burning ≤ 1/6 · vertex cover, then G is not tree. | 127 | burning = [6, 7]; vertex cover = 42 |
| `21b55cc8`† | If 3 · burning ≤ residue, then G is not claw-free. | 150 | burning = [4, 5]; residue = 17 |
| `404a95ee`† | If burning ≤ 4/11 · residue, then G is not claw-free. | 150 | burning = [4, 5]; residue = 17 |
| `86cd3e5f` | If diameter ≤ 2/5 · residue, then G is not claw-free. | 150 | diameter = 5; residue = 17 |
| `42af6599` | If 2/3 · sub total domination + 11/3 ≤ independent domination, then G is not cubic. | 180 | independent domination = [45, 56]; sub total domination = 60 |
| `6a81e05a` | If average degree ≤ 1/17 · domination + 16/17, then G is planar and K₄-free. | 180 | average degree = 3; domination = [45, 52] |
| `4bfd0326` | If 2 · minimum degree + 1 ≤ well splitting, then G is not cubic. | 200 | minimum degree = 3; well splitting = [7, 200] |
| `04568d6c` | If burning < 1/10 · vertex cover + 17/10, then G is not cubic. | 200 | burning = [7, 9]; vertex cover = [104, 113] |
| `12e15c22`† | If burning < 1/10 · vertex cover + 17/10, then G is not subcubic. | 200 | burning = [7, 9]; vertex cover = [104, 113] |
| `ef746bd3`† | If burning < 1/6 · restrained domination + 5/3, then G is not regular. | 200 | burning = [5, 6]; restrained domination = [34, 200] |
| `2262d4df`† | If burning < 3/17 · min maximal matching + 28/17, then G is not subcubic. | 200 | burning = [7, 9]; min maximal matching = [60, 100] |
| `153271d6` | If burning ≤ 1/5 · outer connected domination + 8/5, then G is not cubic. | 200 | burning = [7, 9]; outer connected domination = [50, 200] |
| `d642f64c` | If 1/8 · triameter + 9/4 < burning, then G is not tree. | 256 | burning = 6; triameter = 28 |
| `2f0aaee7` | If 3 · residue < matching, then G is not planar. | 289 | matching = 144; residue = 46 |
| `8018107e` | If clique ≤ 1/9 · connected zero forcing + 17/9, then G is connected and K₄-free. | 300 | clique = 5; connected zero forcing = [29, 300] |
| `14877931` | If burning < 1/4 · zero adjacency eigenvalues count + 3/2, then G is not cubic. | 360 | burning = [10, 16]; zero adjacency eigenvalues count = 60 |
| `2c0ed6e6` | If 3 · minimum degree ≤ well splitting, then G is not cubic. | 400 | minimum degree = 3; well splitting = [11, 400] |
| `18089203` | If radius < 2/3 · average shortest path length, then G is not subcubic. | 511 | average shortest path length = 526336/43435; radius = 8 |

</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. J. Pastorek, *AutoGraphForge: towards automated graph theory discovery*, preprint (2026),
   [arXiv:2609.03478](https://arxiv.org/abs/2609.03478).
2. M. Llorens Giménez, *graffiti-counterexamples: CPU search and Lean 4 certificates for graph theory conjectures*,
   v1.0.0 (December 2026), [doi:10.5281/zenodo.24862411](https://doi.org/10.5281/zenodo.24862411).
3. sparklesviii23, *Rook's triameter: a counterexample*, solved-conjectures (6 December 2026),
   [github.com/sparklesviii23/solved-conjectures](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/graph-theory/rook-triameter).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
