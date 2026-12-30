<h1 align="center">Two triangles and a middle vertex against the path-complete conjecture for minimum algebraic connectivity</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand, and every value again by separately written code. Authors' review: not contacted. Others published part of this first, and the note credits them. Earlier work last searched on 29 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Belhaiza, de Abreu, Hansen and Oliveira [1] used the AutoGraphiX system to find, for $`3 \le n \le 11`$
and every number of edges $`m`$, the connected graphs other than $`K_n`$ with least algebraic connectivity. They
conjectured that these graphs are all path-complete graphs [1, Conjecture 1.1]. For $`n = 7`$ and $`m = 8`$ the graph made of
two triangles joined through a middle vertex has algebraic connectivity $`2 - \sqrt3 \approx 0.2679`$. The only
path-complete graph with these $`n`$ and $`m`$ has $`0.2765`$, so the conjecture fails inside the range the
authors searched. A search of all connected graphs on at most 10 vertices finds the minimum attained by no path-complete
graph for 10 pairs $`(n, m)`$, and a tie with a graph that is not path-complete for 5 more. For $`m = n + 1`$ and $`n \ge 9`$ the failure also follows from
the minimiser over bicyclic graphs found by Shao, Guo and Shan [3] in 2008, though no paper we found makes that
connection, and in 2012 the statement was still treated as open [4].

<p align="center">
  <img src="figures/belhaiza-algebraic-connectivity.png" width="620" alt="Left: two triangles whose apexes are joined by a two-edge path through a middle vertex. Right: four vertices forming a complete graph minus an edge, with a three-edge path hanging from one of its two vertices of degree two.">
  <br>
  <sub>Figure 1. Left, two triangles joined through a middle vertex: 7 vertices, 8 edges, algebraic connectivity 2 − √3 ≈ 0.2679. Right, the only path-complete graph with 7 vertices and 8 edges: algebraic connectivity ≈ 0.2765.</sub>
</p>

## 1. Introduction

All graphs are finite, simple and connected. The Laplacian of a graph $`G`$ is $`L = D - A`$, where $`D`$ is the
diagonal matrix of degrees and $`A`$ the adjacency matrix. Its eigenvalues are $`0 = \mu_1 \le \mu_2 \le \dots \le \mu_n`$,
and the algebraic connectivity is $`a(G) = \mu_2`$ (Fiedler).

Path-complete graphs go back to Harary, who showed that they have the largest diameter for their order and size, and to
Šoltés, who showed that they are the unique graphs with the largest average distance [1]. In the notation of [1,
Definition 1.1], for $`1 \le t \le n - 2`$ and $`1 \le p \le n - t - 1`$ the path-complete graph $`PC_{n,p,t}`$
consists of a clique $`K_{n-t}`$, a path $`v_0 v_1 \cdots v_t`$ with $`v_0`$ in the clique, and $`p`$ edges from
$`v_1`$ to the clique (the edge $`v_1 v_0`$ among them), and no other edges. It has

```math
m = \binom{n-t}{2} + p + t - 1 \qquad\qquad (1)
```

edges. For given $`n`$ and $`m`$ there is at most one pair $`(t, p)`$ satisfying (1), so at most one path-complete graph.

The authors computed the graphs with presumably least algebraic connectivity for $`3 \le n \le 11`$ and
$`n - 1 \le m \le n(n-1)/2 - 1`$, found all of them to be path-complete, and stated [1, Conjecture 1.1]:

```math
\text{the connected graphs } G \ne K_n \text{ with minimum algebraic connectivity are all path-complete graphs.} \qquad\qquad (2)
```

Here $`n`$ and $`m`$ are fixed, as in the whole section of [1]. Let $`H_7`$ be the graph with vertices
$`x_1, x_2, h, c, h', x_1', x_2'`$ and edges $`x_1 x_2, x_1 h, x_2 h, h c, c h', h' x_1', h' x_2', x_1' x_2'`$: two
triangles whose apexes $`h, h'`$ are joined through the middle vertex $`c`$.

**Proposition 1.** *For* $`n = 7`$ *and* $`m = 8`$*, the only path-complete graph is* $`PC_{7,2,4}`$*, and*
$`a(H_7) = 2 - \sqrt3 < a(PC_{7,2,4})`$*. So (2) fails. Moreover* $`H_7`$ *is the only connected graph with 7
vertices and 8 edges that attains the minimum.*

## 2. Proof of Proposition 1

For $`n = 7`$, $`m = 8`$, equation (1) with $`1 \le p \le 6 - t`$ has only the solution $`t = 4, p = 2`$. For $`t \le 2`$ the
clique alone has at least 10 edges. For $`t = 3`$ it forces $`p = 0`$, and for $`t = 5`$ it forces $`p = 3 > 1`$.

The eigenvalues of $`H_7`$ come from its symmetry. The reflection that swaps the two triangles splits the eigenvectors of
$`L(H_7)`$ into symmetric and antisymmetric ones. An antisymmetric vector vanishes at $`c`$. If it takes the value $`y`$
at $`x_1`$ and $`x_2`$, the value $`z`$ at $`h`$, and the negatives on the other side, then $`L y = \mu y`$ reads
$`y - z = \mu y`$ and $`3z - 2y = \mu z`$. Hence $`z = (1 - \mu) y`$ and $`\mu^2 - 4\mu + 1 = 0`$, so $`\mu = 2 \pm \sqrt3`$. The
vector $`(-1, -1, 1 - \sqrt3, 0, \sqrt3 - 1, 1, 1)`$, in the vertex order above, is an eigenvector for $`2 - \sqrt3`$.
The vectors that are opposite on $`x_1, x_2`$ and zero elsewhere, and their mirror images, give the eigenvalue 3 twice.
The symmetric vectors give $`0`$ and the roots of $`\mu^2 - 6\mu + 7`$, that is $`3 \pm \sqrt2`$. So the Laplacian
polynomial is

```math
x\,(x-3)^2\,(x^2-6x+7)\,(x^2-4x+1),
```

and the least positive eigenvalue is $`2 - \sqrt3 \approx 0.26795`$, since $`3 - \sqrt2 \approx 1.586`$.

For $`PC_{7,2,4}`$, a direct expansion gives the Laplacian polynomial $`x\,(x-4)\,f(x)`$ with

```math
f(x) = x^5 - 12x^4 + 52x^3 - 98x^2 + 74x - 14 .
```

All roots of $`f`$ are Laplacian eigenvalues, hence real and nonnegative, and $`a(PC_{7,2,4})`$ is the least of them.
On $`[0, 1/3]`$,

```math
f'(x) = 5x^4 - 48x^3 + 156x^2 - 196x + 74 \;\ge\; 74 - \tfrac{196}{3} - \tfrac{48}{27} > 6 ,
```

so $`f`$ is increasing there. Also $`f(0) = -14`$, and $`f(2 - \sqrt3) = \sqrt3 - 2 < 0`$ (expand with
$`(2-\sqrt3)^2 = 7 - 4\sqrt3`$). So $`f`$ has no root in $`[0, 2 - \sqrt3]`$, and
$`a(PC_{7,2,4}) > 2 - \sqrt3 = a(H_7)`$. Numerically $`a(PC_{7,2,4}) \approx 0.27652`$.

Uniqueness of the minimiser: there are 67 connected graphs with 7 vertices and 8 edges. We computed all their algebraic
connectivities, in two ways (Appendix A). Only $`H_7`$ reaches $`2 - \sqrt3`$, and every other graph exceeds it by more
than 0.008. $`\square`$

## 3. Where the conjecture fails up to 10 vertices

We computed the minimum of $`a(G)`$ for every $`n \le 10`$ and every $`m`$, over all connected graphs other than
$`K_n`$ (from `nauty-geng`, 11,716,570 graphs at $`n = 10`$), and compared it with the path-complete graph of the same
size. Nothing fails for $`n \le 5`$. The path-complete graph is not the only minimiser for 15 pairs $`(n, m)`$. In 10
of them it is not a minimiser at all:

<div align="center">

| $`n`$ | $`m`$ | least $`a(G)`$ | path-complete | the minimiser (unique) |
|---|---|---|---|---|
| 7 | 8 | 0.267949 | 0.276520 | two triangles, path of length 2 between them |
| 8 | 9 | 0.186393 | 0.193042 | two triangles, path of length 3 |
| 8 | 11 | 0.238443 | 0.249694 | $`K_4`$ and a triangle, path of length 2 |
| 9 | 10 | 0.139194 | 0.143720 | two triangles, path of length 4 |
| 9 | 12 | 0.164924 | 0.173863 | $`K_4`$ and a triangle, path of length 3 |
| 9 | 15 | 0.220129 | 0.232507 | $`K_5`$ and a triangle, path of length 2 |
| 10 | 11 | 0.108780 | 0.111828 | two triangles, path of length 5 |
| 10 | 13 | 0.123128 | 0.129381 | $`K_4`$ and a triangle, path of length 4 |
| 10 | 16 | 0.151222 | 0.161147 | $`K_5`$ and a triangle, path of length 3 |
| 10 | 20 | 0.207591 | 0.220518 | $`K_6`$ and a triangle, path of length 2 |

</div>

In the other 5, namely $`(n, m) = (6, 7), (7, 10), (8, 14), (9, 19), (10, 25)`$, the path-complete graph ties with
$`K_{n-3}`$ and a triangle joined by one edge, which is not path-complete. That already contradicts the word "all" in (2).
The two graphs have the same algebraic connectivity, 0.438447, 0.398321, 0.373802, 0.357160 and 0.345089. Graph6 codes for
every minimiser are in `src/algcon/README.md`.

In every failure the minimiser is a chain of two cliques joined by a path. That matches the theorem of Bıyıkoğlu and
Leydold [4] that every minimiser is a chain of cliques. The path-complete graphs are the chains with one clique, and
the computations show that a second clique at the far end can lower $`a`$ further. For $`m = n + 1`$, two triangles
joined by a path have smaller algebraic connectivity than the path-complete graph for every $`n`$ from 7 to 40 that we
computed. The difference is $`0.0086`$ at $`n = 7`$ and $`5.4 \times 10^{-6}`$ at $`n = 40`$.

The same section of [1] states Conjecture 1.2: for each $`n`$ the least algebraic connectivity is an increasing,
piecewise concave function of $`m`$, each concave piece corresponding to a family of path-complete graphs (fixed
$`t`$). The true minimum is increasing in $`m`$ for every $`n \le 10`$, but on the piece $`t = 5`$ for $`n = 9`$
($`m = 11, 12, 13`$) its values $`0.148744, 0.164924, 0.182965`$ have increasing differences, so it is not concave
there. The dip at $`m = 12`$ is the failure of Conjecture 1.1 in the table. The same happens at $`n = 10`$ on the pieces
$`t = 6`$ and $`t = 5`$, around $`m = 13`$ and $`m = 16`$. With the path-complete values in place of the true minima
the pieces are concave, as [1] observed.

## 4. Earlier work

Shao, Guo and Shan [3] ordered the connected graphs of order $`n \ge 9`$ by their algebraic connectivity. As Li,
Guo and Shiu report [5, Section 1], this shows that the bicyclic graph with the least algebraic connectivity is the graph
$`B_1`$ of two triangles joined by a path. Li, Guo and Shiu [5, Theorem 3.1] extended this to the four smallest bicyclic
graphs for $`n \ge 13`$, with $`a(B_1) < a(B_2)`$, where $`B_2`$ is the path-complete graph with $`n + 1`$ edges. A
connected graph with $`n + 1`$ edges is bicyclic, so these results already contradict (2) for $`m = n + 1`$ and
$`n \ge 9`$. The paper of Li, Guo and Shiu does not cite [1]; we could not read [3] in full. Bıyıkoğlu and Leydold [4]
describe their 2012 paper as work towards a proof of the conjecture, and we found no statement anywhere that (2) is
false. The smaller cases $`n = 7, 8`$, the failures with $`m \ne n + 1`$ and the ties above are,
as far as we know, new.

## Appendix A. Verification

`verify/check_belhaiza.py` checks the factorisations of Section 2 in exact arithmetic with sympy, isolates the roots of
$`f`$ (none in $`[0, 0.268]`$), and recomputes all 67 graphs from the networkx graph atlas, independently of nauty. It
prints `OK: Conjecture 1.1 of Belhaiza et al. fails at n = 7, m = 8`. The search over all graphs to 10 vertices is
`src/algcon/min_algcon.py` (numpy, batched, input from `nauty-geng -c n m:m`), and the family comparison to 40 vertices
is `src/algcon/family.py`. The graph $`H_7`$ has graph6 code `FCQrO`.

## Acknowledgements

The searches, the checks and a draft of this note were made with the help of AI models. The proof and every number
were checked by hand and by the verification script.

## References

1. S. Belhaiza, N. M. M. de Abreu, P. Hansen, and C. S. Oliveira, *Variable neighborhood search for extremal graphs.
   XI. Bounds on algebraic connectivity*, in: D. Avis, A. Hertz, O. Marcotte (eds.), *Graph Theory and Combinatorial
   Optimization*, GERAD 25th Anniversary Series, Springer, New York, 2005, 1–16.
2. M. Fiedler, *Algebraic connectivity of graphs*, Czechoslovak Math. J. **23** (1973), no. 2, 298–305.
3. J.-Y. Shao, J.-M. Guo, and H.-Y. Shan, *The ordering of trees and connected graphs by algebraic connectivity*,
   Linear Algebra Appl. **428** (2008), no. 7, 1421–1438.
4. T. Bıyıkoğlu and J. Leydold, *Graphs of given order and size and minimum algebraic connectivity*, Linear Algebra
   Appl. **436** (2012), no. 7, 2067–2077.
5. J. Li, J.-M. Guo, and W. C. Shiu, *The orderings of bicyclic graphs and connected graphs by algebraic connectivity*,
   Electron. J. Combin. **17** (2010), no. 1, #R162.

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
