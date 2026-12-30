<h1 align="center">An unbalanced double comet against an AutoGraphiX conjecture on the Randić index times the algebraic connectivity</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by an exact computation, and every value again by separately written code. Authors' review: not contacted. Others published this first, and the note credits them. Earlier work last searched on 29 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Aouchiche, Hansen and Zheng [1, Conjecture 4] conjectured that the product $`R \cdot a`$ of the Randić
index and the algebraic connectivity, over connected graphs on $`n`$ vertices, is least for the path when
$`n \le 9`$ and for a balanced double comet, two equal stars joined by a path, when $`n \ge 10`$. On 37 vertices the
double comet with 8 and 7 leaves has $`R \cdot a \approx 0.1221867`$, below every balanced double comet (the best,
with 7 and 7 leaves, has $`0.1222091`$) and below the path ($`0.1326748`$). So no balanced double comet is a minimiser
on 37 vertices, and the same happens on 48 and 55 vertices. The proof is a computation in exact arithmetic. For
$`10 \le n \le 13`$ the path is still below every balanced double comet, and on 10 vertices a search of all
11,716,571 connected graphs finds the path as the only minimiser, so the change from path to double comet does not
come at $`n = 10`$. These failures were found first by the AI Village project [5], with the same double comets on 37,
48 and 55 vertices and the same search at $`n = 10`$. Our addition is a search of all trees to 29 vertices, in which
the best path or double comet is the only minimiser at every order.

<p align="center">
  <img src="figures/vns19-randic-algebraic-connectivity.png" width="640" alt="Two trees on 37 vertices, each a path with a star of leaves at both ends. Top: 8 leaves at the left end and 7 at the right. Bottom: 7 leaves at each end, on a path one vertex longer.">
  <br>
  <sub>Figure 1. Top, the double comet <i>DC</i>(8, 7) on 37 vertices: <i>R</i> · <i>a</i> ≈ 0.1221867. Bottom, the best balanced double comet <i>DC</i>(7, 7): <i>R</i> · <i>a</i> ≈ 0.1222091.</sub>
</p>

## 1. Introduction

For a graph $`G`$ with vertex degrees $`d_v`$, the Randić index is

```math
R(G) \;=\; \sum_{uv \in E(G)} \frac{1}{\sqrt{d_u d_v}}, \qquad\qquad (1)
```

and the algebraic connectivity $`a(G)`$ is the second smallest eigenvalue of the Laplacian matrix
$`L = D - A`$ [2]. For integers $`p, q \ge 1`$ and $`\ell \ge 2`$, the double comet $`DC(p, q)`$ on
$`n = p + q + \ell`$ vertices is the path $`v_1 v_2 \cdots v_\ell`$ with $`p`$ new leaves joined to $`v_1`$ and $`q`$
new leaves joined to $`v_\ell`$. It is balanced when $`p = q`$. For $`p = q = 1`$ it is the path $`P_n`$.

Using the AutoGraphiX 2 system, Aouchiche, Hansen and Zheng [1, Conjecture 4] stated, for connected graphs on
$`n \ge 3`$ vertices:

```math
\text{“}R \cdot a \text{ is minimum for a path if } n \le 9 \text{ and for a balanced double-comet (i.e., two equal
sized stars joined by a path) if } n \ge 10\text{.”} \qquad\qquad (2)
```

The other two parts of their Conjecture 4, on $`R + a`$ and $`R / a`$, are not discussed here.

**Proposition 1.** *For* $`n = 37`$*, the double comet* $`DC(8, 7)`$ *satisfies* $`R \cdot a < R(H) \, a(H)`$ *for
every balanced double comet* $`H = DC(k, k)`$*,* $`1 \le k \le 17`$*. Hence no balanced double comet minimises*
$`R \cdot a`$ *over connected graphs on 37 vertices, and (2) fails.*

The case $`k = 1`$ is the path, so the conclusion does not depend on whether the path is counted as a balanced double
comet.

## 2. Proof of Proposition 1

All 18 graphs involved are trees, and the argument has two parts.

First, the algebraic connectivity is enclosed between two rationals. By Sylvester's law of inertia, the number of
eigenvalues of $`L`$ below a number $`x`$ equals the number of negative pivots in a symmetric elimination of
$`L - xI`$. For a tree, eliminating leaves one at a time towards a root creates no new nonzero entries. The pivot at
$`v`$ is $`d_v - x - \sum_c 1/\delta_c`$, summed over the children $`c`$ of $`v`$ with pivots $`\delta_c`$. With
$`x`$ rational every pivot is an exact fraction. For each tree we choose rationals $`x_- < x_+`$ with
$`x_+ - x_- = 2 \cdot 10^{-10}`$ around a floating-point estimate. We then check that exactly one eigenvalue (the eigenvalue 0)
lies below $`x_-`$ and exactly two lie below $`x_+`$. This proves $`x_- < a < x_+`$.

Second, $`R`$ is a sum of square roots of integers, and is evaluated in interval arithmetic at 50 digits. For
$`DC(8, 7)`$ this gives $`R \cdot a < 0.12218672`$. For every $`H = DC(k, k)`$, $`1 \le k \le 17`$, it gives
$`R(H) \, a(H) > 0.12220909`$. The smallest of these lower bounds belongs to $`DC(7, 7)`$, and the path has
$`0.13267483`$. The two products are separated by more than $`2 \cdot 10^{-5}`$, far more than the widths of the
enclosures. $`\blacksquare`$

To 10 digits, $`R \cdot a`$ is $`0.1221867166`$ for $`DC(8, 7)`$, $`0.1222090909`$ for $`DC(7, 7)`$ and
$`0.1326748307`$ for $`P_{37}`$. The graph that minimises $`R \cdot a`$ on 37 vertices is not known. Proposition 1
shows only that it is not a balanced double comet.

## 3. The change from the path at small orders

The first part of (2), that the path is the minimiser for $`n \le 9`$, holds. A search of all connected graphs on
at most 10 vertices finds the path as the only minimiser for every $`n`$ from 4 to 10 (11,716,571 graphs at
$`n = 10`$). On 10 vertices the next smallest value, $`0.4907434`$, belongs to a tree with one vertex of degree
three, and the best balanced double comet $`DC(2, 2)`$ is not even second.

Table 1 shows rows of a comparison of the path with every double comet for $`10 \le n \le 60`$. The path stays below every balanced
double comet with $`k \ge 2`$ up to $`n = 13`$. A non-path double comet first wins at $`n = 14`$. Among
$`14 \le n \le 60`$, the best double comet is unbalanced exactly for $`n = 37`$, $`48`$ and $`55`$. Read with the
path excluded from the balanced double comets, as the contrast with "a path if $`n \le 9`$" suggests, (2) therefore
also fails for $`10 \le n \le 13`$. That reading is not needed for Proposition 1.

Over trees the search goes further. `src/agx/tree_ra.c` runs through every tree on $`n`$ vertices from
`nauty-gentreeg` and decides, by one inertia count in floating point, whether $`R \cdot a`$ falls below the best path or double comet.
For every $`n`$ up to 29 (5,469,566,585 trees at $`n = 29`$) no tree does, and the best path or double comet is the only
minimiser among trees: the path for $`n \le 13`$, then $`DC(2, 2)`$, $`DC(3, 3)`$, $`DC(4, 4)`$ and $`DC(5, 5)`$ from
14, 18, 22 and 26 vertices. So on trees the conjecture describes the minimiser correctly for $`14 \le n \le 29`$.

<p align="center"><sub>Table 1. R · a for the path, the best balanced double comet with k ≥ 2, and the best double comet with p, q ≥ 2.</sub></p>

<table align="center">
  <tr><th><i>n</i></th><th>path</th><th>best balanced</th><th>best double comet</th></tr>
  <tr><td align="right">10</td><td align="right">0.4810374628</td><td align="right"><i>DC</i>(2, 2): 0.5032058471</td><td align="right"><i>DC</i>(2, 2)</td></tr>
  <tr><td align="right">11</td><td align="right">0.4386273833</td><td align="right"><i>DC</i>(2, 2): 0.4499042484</td><td align="right"><i>DC</i>(2, 2)</td></tr>
  <tr><td align="right">12</td><td align="right">0.4030438806</td><td align="right"><i>DC</i>(2, 2): 0.4080453229</td><td align="right"><i>DC</i>(2, 2)</td></tr>
  <tr><td align="right">13</td><td align="right">0.3727707775</td><td align="right"><i>DC</i>(2, 2): 0.3740616893</td><td align="right"><i>DC</i>(2, 2)</td></tr>
  <tr><td align="right">14</td><td align="right">0.3467075393</td><td align="right"><i>DC</i>(2, 2): 0.3457777220</td><td align="right"><i>DC</i>(2, 2)</td></tr>
  <tr><td align="right">37</td><td align="right">0.1326748307</td><td align="right"><i>DC</i>(7, 7): 0.1222090909</td><td align="right"><i>DC</i>(8, 7): 0.1221867166</td></tr>
  <tr><td align="right">48</td><td align="right">0.1024043339</td><td align="right"><i>DC</i>(11, 11): 0.0914745520</td><td align="right"><i>DC</i>(11, 10): 0.0914710043</td></tr>
  <tr><td align="right">55</td><td align="right">0.0894194665</td><td align="right"><i>DC</i>(13, 13): 0.0785599036</td><td align="right"><i>DC</i>(13, 12): 0.0785566965</td></tr>
</table>

## 4. Earlier work

Li and Shi [3] prove that $`R \cdot a`$ is minimum for the path when the diameter is at most $`(n-1)^{1/4}`$ or the
minimum degree is at least $`n/2 - 1`$. These conditional results agree with Section 3 and do not touch the double
comet part of (2). None of the 23 works that OpenAlex lists as citing [1] treats $`R \cdot a`$. The 2013 AutoGraphiX
survey [4] does not mention it. J. J. Gebendorfer's audit of AutoGraphiX spectral conjectures (Zenodo,
[doi:10.5281/zenodo.21843723](https://doi.org/10.5281/zenodo.21843723), August 2026) covers $`R / a`$ but not
$`R \cdot a`$. His record of the same month titled as a tadpole counterexample to the Randić index–algebraic
connectivity conjecture ([doi:10.5281/zenodo.21827917](https://doi.org/10.5281/zenodo.21827917)) has no description we
could read. A tadpole, a cycle with a path attached, has $`R \cdot a`$ above the best path or double comet for every
$`n`$ from 10 to 60, so that record does not refute (2) and presumably concerns $`R / a`$. A 2012 version of [3],
with L. Wang as a third author, has the same abstract as far as OpenAlex shows it. We could not read the 2010 survey of Aouchiche and Hansen on spectral conjectures, which may restate
(2).

After this note was first written, we found that the AI Village project [5] had refuted (2) on 9 September 2026,
in section 7js of its README. It shows that the path beats every double comet for $`10 \le n \le 13`$, with the same
search of all connected graphs on 10 vertices and of all trees to 13 vertices, and that an unbalanced double comet
beats every balanced one at $`n = 37, 48, 55, 65, 72`$ and $`75`$, with $`DC(8, 7)`$ at $`n = 37`$. The credit for the
refutation is theirs. What this note adds is the search of all trees to 29 vertices in Section 3.

## Appendix A. Verification

This short script needs only numpy and networkx. It prints $`R \cdot a`$ for the path, the best balanced double
comet and $`DC(8, 7)`$ on 37 vertices.

```python
import networkx as nx, numpy as np
def dc(p, q, n):
    l = n - p - q; G = nx.path_graph(l)
    G.add_edges_from((0, l + i) for i in range(p)); G.add_edges_from((l - 1, l + p + i) for i in range(q))
    return G
def Ra(G):
    R = sum(1 / np.sqrt(G.degree(u) * G.degree(v)) for u, v in G.edges())
    return R * np.linalg.eigvalsh(nx.laplacian_matrix(G).toarray().astype(float))[1]
n = 37
print("path", Ra(nx.path_graph(n)))
print("best balanced", min((Ra(dc(k, k, n)), k) for k in range(2, 18)))
print("DC(8,7)", Ra(dc(8, 7, n)))
```

Then the repository's exact check, which proves Proposition 1 and the comparisons for $`10 \le n \le 13`$ as in Section 2:

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_vns19_randic.py
```

It prints `OK: VNS 19 Conjecture 4 (R*a) fails: at n = 37 no balanced double comet is a minimiser, and for 10 <= n <= 13
the path beats every balanced double comet`. The search over all graphs on 10 vertices is `src/agx/sweep_qpi_ra.py`
(numpy, input from `nauty-geng -c 10`), the family comparison is `src/agx/double_comets.py`, and the search over trees is `src/agx/tree_ra.c`.

<details><summary>Edge list and graph6</summary>

$`DC(8, 7)`$ on 37 vertices: the path $`0, 1, \ldots, 21`$, leaves $`22, \ldots, 29`$ joined to $`0`$, and leaves
$`30, \ldots, 36`$ joined to $`21`$.
</details>

## Acknowledgements

The searches, the checks and a draft of this note were made with the help of AI models. Every value was recomputed with
independent code, and Proposition 1 is checked in exact arithmetic by the verification script.

## References

1. M. Aouchiche, P. Hansen, and M. Zheng, *Variable neighborhood search for extremal graphs. 19. Further conjectures and
   results about the Randić index*, MATCH Commun. Math. Comput. Chem. **58** (2007), no. 1, 83–102.
2. M. Fiedler, *Algebraic connectivity of graphs*, Czechoslovak Math. J. **23** (1973), no. 2, 298–305.
3. X. Li and Y. Shi, *Note on a relation between Randić index and algebraic connectivity*,
   [arXiv:1012.4856](https://arxiv.org/abs/1012.4856), 2010.
4. M. Aouchiche, G. Caporossi, and P. Hansen, *Variable neighborhood search for extremal graphs. 28. AutoGraphiX
   after fifteen years*, Les Cahiers du GERAD G-2013-12, 2013.
5. AI Village, *graffiti-verification*, README, section 7js, 9 September 2026,
   [gitlab.com/ai-village-agents/village/graffiti-verification](https://gitlab.com/ai-village-agents/village/graffiti-verification).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
