<h1 align="center">A ten-vertex counterexample to a Brouwer-type bound for uniform caterpillars</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand, and every value again by separately written code. Authors' review: confirmed; pending; not contacted. Others published part of this first, and the note credits them. Earlier work last searched on 30 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Theorem 3.2 of Alali, Rani, Mir and Nisar [1] bounds the sum of the $`r`$ largest distance Laplacian
eigenvalues of a uniform caterpillar by its Wiener index plus $`\binom{r+2}{3}`$. The comb on ten vertices violates
this bound: its six largest eigenvalues sum to more than 187, while the bound is 181. The proof uses only the
characteristic polynomial and a few sign changes. Every comb whose spine has five to nine vertices is also a
counterexample. Theorem 5.6 of the same paper, a linear bound on the largest eigenvalue, also fails, already for
this comb, and Theorem 5.8, which claims $`\lambda_2/\lambda_1 \to 1`$, fails for the whole family: the ratio stays
below $`95/98`$ on every uniform caterpillar with $`\ell \ge 1`$ leaves at each spine vertex and diameter at least
six. The comb was posted as a counterexample to Theorem 3.2 by Zhang [4] and Barlas [5] before this note.

<p align="center">
  <img src="figures/caterpillar-comb.png" width="460" alt="The comb on 10 vertices: a spine of five vertices with one leaf at each">
  <br>
  <sub>Figure 1. The comb <i>C</i> on ten vertices. Spine vertices are black, leaves blue.</sub>
</p>

## 1. Introduction

Brouwer's conjecture states that the sum of the $`k`$ largest Laplacian eigenvalues of a graph with $`m`$ edges is at
most $`m + \binom{k+1}{2}`$. Analogues have been proposed for the distance Laplacian, with the Wiener index in place
of $`m`$. This note concerns one such analogue, stated as a theorem for uniform caterpillars.

Let $`G`$ be a connected graph with distance matrix $`D`$, and let $`\mathrm{Tr}`$ be the vector of row sums of $`D`$,
the transmissions. The distance Laplacian of $`G`$ is $`L = \mathrm{diag}(\mathrm{Tr}) - D`$, denoted $`D^L(G)`$ in
[2]. Write $`U_r(G)`$ for the sum of its $`r`$ largest eigenvalues and $`W(G)`$ for the Wiener index, the sum of all
distances between pairs of vertices. A caterpillar is a tree that becomes a path, its spine, when its leaves are
removed. It is uniform if every internal vertex of the spine carries exactly $`\ell`$ leaves.

Theorem 3.2 of [1] states that every uniform caterpillar $`G`$ of order $`n`$ and diameter at least six satisfies

```math
U_r(G) \;\le\; W(G) + \binom{r+2}{3} \quad \text{for } 1 \le r \le n-1. \qquad\qquad (1)
```

The comb $`C`$ of Figure 1 is a path on five vertices with one leaf at each. It is a uniform caterpillar with
$`\ell = 1`$, order 10 and diameter 6, so (1) applies to it.

**Proposition 1.** *The comb* $`C`$ *satisfies* $`U_6(C) > 187`$*, while* $`W(C) + \binom{8}{3} = 181`$*. Hence*
$`C`$ *violates (1) at* $`r = 6`$*.*

## 2. Proof of Proposition 1

The transmissions of $`C`$ are 25, 19, 17, 19, 25 on the spine and 33, 27, 25, 27, 33 on the leaves, so
$`W(C) = 125`$ and $`\mathrm{tr}\, L = 2W(C) = 250`$. A direct computation gives the characteristic polynomial of $`L`$
as $`x\, f(x)\, g(x)`$, where

```math
\begin{aligned}
f(x) &= x^4 - 120x^3 + 5282x^2 - 101112x + 709885,\\
g(x) &= x^5 - 130x^4 + 6682x^3 - 169692x^2 + 2128325x - 10542770.
\end{aligned}
```

The two factors come from the reflection of $`C`$, which splits $`L`$ into an antisymmetric part of dimension 4 and a
symmetric part of dimension 6. The matrix $`L`$ is positive semidefinite, and 0 is a simple eigenvalue because $`C`$
is connected, so the nine roots of $`fg`$ are positive and sum to 250. Hence $`U_6(C) = 250 - s`$, where $`s`$ is the
sum of the three smallest roots of $`fg`$.

Now $`f(0) = 709885 > 0`$ and $`f(21) = -944 < 0`$, so $`f`$ has a root in $`(0, 21)`$. Also $`g(0) = -10542770`$,
$`g(19) = 2800`$ and $`g(23) = -1456`$, so $`g`$ has a root in $`(0, 19)`$ and another in $`(19, 23)`$. These are three
of the nine roots, and their sum is less than $`21 + 19 + 23 = 63`$. So $`s < 63`$ and $`U_6(C) > 187`$. Finally,
$`W(C) + \binom{8}{3} = 125 + 56 = 181`$. $`\blacksquare`$

To four decimal places the six largest eigenvalues are 41.4995, 34.3574, 31.0374, 28.4767, 27.2028 and 27.1615, and
(1) fails at $`r = 5, 6, 7`$:

```math
U_5(C) \approx 162.57 > 160, \qquad U_6(C) \approx 189.74 > 181, \qquad U_7(C) \approx 211.57 > 209.
```

## 3. Further counterexamples

With one leaf at every spine vertex, (1) fails for every spine of five to nine vertices and holds for every spine of
ten to fifteen vertices. Table 1 gives the excess $`U_r(G) - W(G) - \binom{r+2}{3}`$ at the value of $`r`$ where it is
largest.

<p align="center"><sub>Table 1. Combs that violate (1).</sub></p>

<table align="center">
  <tr><th>spine vertices</th><th><i>n</i></th><th>diameter</th><th><i>r</i></th><th>excess</th></tr>
  <tr><td align="right">5</td><td align="right">10</td><td align="right">6</td><td align="right">6</td><td align="right">8.74</td></tr>
  <tr><td align="right">6</td><td align="right">12</td><td align="right">7</td><td align="right">7</td><td align="right">10.11</td></tr>
  <tr><td align="right">7</td><td align="right">14</td><td align="right">8</td><td align="right">8</td><td align="right">9.32</td></tr>
  <tr><td align="right">8</td><td align="right">16</td><td align="right">9</td><td align="right">9</td><td align="right">5.45</td></tr>
  <tr><td align="right">9</td><td align="right">18</td><td align="right">10</td><td align="right">11</td><td align="right">1.89</td></tr>
</table>

The definition leaves the two end vertices of the spine free. We tried every uniform caterpillar of diameter at least
six with $`1 \le \ell \le 4`$, a spine of at most 15 vertices and at most 4 leaves at each end, 489 trees in all. Of
these, 16 violate (1), all with $`\ell = 1`$ and a spine of five to nine vertices. If $`\ell = 0`$ is allowed, the
caterpillar is a path, and every path on 7 to 25 vertices violates (1), by an amount that grows with $`n`$. The full
search record is on the [problem page](../problems/distance-laplacian-brouwer.md).

## 4. Discussion

The last step of the proof in [1] says "for sufficiently large $`n`$", so the argument covers only large
caterpillars, while the statement covers every diameter from six. The counterexamples stop once the caterpillar grows
(a spine of ten or more vertices, or two or more leaves per spine vertex), which fits that reading. A version of (1)
for $`n`$ large enough, or for $`\ell \ge 2`$, may well be true; we found no counterexample there.

The authors have confirmed the error (personal communication, 27 December 2026). They trace it to a result on
distance Laplacian eigenvalues that the paper takes from Zhou, Wang and Chai [3], and they have submitted a
corrigendum.

The same comb had already been posted as a counterexample to Theorem 3.2 by Zhang [4] on 30 November 2026, and the
combs with five to nine spine vertices by Barlas [5] on 2 December 2026, so the first refutation is theirs. We found
these preprints on 28 December 2026, after this note was written. Both also show that the bound (1) fails for every
path on at least four vertices.

## 5. The largest eigenvalue

Theorem 5.6 of [1] states that for a uniform caterpillar of order $`n`$ and diameter at least six there is a
constant $`c < 2.2`$ with $`\lambda_1 \le cn`$, where $`\lambda_1`$ is the largest eigenvalue of $`L`$. We found no
earlier report that this fails. A. Kolumum Raja [6] refuted Theorems 3.2 and 5.6 independently, about 15 hours after
this section first appeared.

**Proposition 2.** *Let* $`C_k`$ *be the comb with* $`k \ge 5`$ *spine vertices and* $`n = 2k`$ *vertices. Then*
$`\lambda_1(C_k) \ge n^2/4 + n - 2`$*. In particular* $`\lambda_1(C) \ge 33 > 22 = 2.2n`$ *for the comb of Figure 1,
and* $`\lambda_1(C_k)/n`$ *is unbounded.*

*Proof.* For a unit vector $`e_v`$, the Rayleigh quotient gives $`\lambda_1 \ge e_v^{\mathsf T} L e_v =
\mathrm{Tr}(v)`$. Let $`v`$ be the leaf at an end of the spine. It is at distance $`j + 1`$ from the $`j`$-th spine
vertex and $`j + 2`$ from the leaf at the $`j`$-th spine vertex ($`j \ge 1`$), counting from its own end, so
$`\mathrm{Tr}(v) = \sum_{j=0}^{k-1} (j+1) + \sum_{j=1}^{k-1} (j+2) = k^2 + 2k - 2 = n^2/4 + n - 2`$. For $`k = 5`$
this is 33. $`\blacksquare`$

The same holds for every uniform caterpillar we tried, 666 trees with diameter at least six: $`\lambda_1/n`$ is always
above 4. The paper's own Table 1 lists $`\lambda_1 = 66.37`$ for a caterpillar on 15 vertices, more than
$`2.2 \cdot 15 = 33`$. The proof of Theorem 3.2 also uses the estimate $`\max_v \mathrm{Tr}(v) \le cn`$ with
$`c < 2`$, which fails for the same reason.

The last column of Table 1 of [1] also appears to use $`(r+2)/3`$ in place of $`\binom{r+2}{3}`$; for example the
entry for $`r = 2`$ is $`320 + 4/3`$ rather than $`320 + 4`$.

## 6. The ratio of the two largest eigenvalues

Theorem 5.8 of [1] states: "Let $`G`$ be a uniform caterpillar graph on $`n`$ vertices with diameter
$`\mathrm{diam}(G) \ge 6`$. Then, the spectral gap satisfies $`\lambda_1 - \lambda_2 = O(\lambda_1 / n^2)`$, as
$`n \to \infty`$. Equivalently, $`\lambda_2 / \lambda_1 \to 1`$ as $`n \to \infty`$." We found no earlier refutation
of this statement.

For $`m \ge 5`$ and $`\ell \ge 1`$, write $`G = P_m \circ \overline{K}_\ell`$ for the uniform caterpillar with spine
$`1, \dots, m`$ and $`\ell`$ leaves at every spine vertex, so that $`n = m(\ell + 1)`$ and
$`\mathrm{diam}(G) = m + 1 \ge 6`$. This is the convention of Table 1 of [1] (where $`m = 5`$ and $`\ell = 2`$ give
$`n = 15`$ and $`W = 320`$), and for $`\ell = 1`$ it is the comb $`C_m`$ under any convention on the spine ends.

**Proposition 3.** *For every uniform caterpillar* $`G = P_m \circ \overline{K}_\ell`$ *with* $`m \ge 5`$ *and*
$`\ell \ge 1`$*,*

```math
\frac{\lambda_2(G)}{\lambda_1(G)} \;<\; \frac{95}{98} \;<\; 1, \qquad\text{so}\qquad \lambda_1(G) - \lambda_2(G) \;>\; \frac{3}{98}\,\lambda_1(G).
```

*In particular,* $`\lambda_2(G)/\lambda_1(G)`$ *does not tend to* $`1`$ *along any sequence with*
$`n = m(\ell + 1) \to \infty`$*. For each fixed* $`\ell \ge 1`$*, which includes the combs* $`C_m`$*, also*

```math
\limsup_{m \to \infty} \frac{\lambda_2(G)}{\lambda_1(G)} \;\le\; \frac{5(\pi^2 + 1)}{6\pi^2} \;<\; 0.918.
```

*Proof.* On any tree $`T = (V, E)`$, the distance $`d(u, v)`$ is the number of edges separating $`u`$ from $`v`$.
Write $`V = A_e \sqcup B_e`$ for the two components of $`T - e`$. For every $`x \in \mathbb{R}^V`$ orthogonal to the
all-ones vector $`\mathbf{1}`$ we have $`\sum_{v \in B_e} x_v = -\sum_{u \in A_e} x_u`$, so
$`\sum_{u,v} d(u, v)\,x_u x_v = -2\sum_{e \in E} (\sum_{u \in A_e} x_u)^2`$ and

```math
x^{\mathsf T} L x \;=\; \sum_{v \in V} \mathrm{Tr}(v)\,x_v^2 \;+\; 2 \sum_{e \in E} \left(\sum_{u \in A_e} x_u\right)^2. \qquad\qquad (2)
```

Let cluster $`i`$ consist of spine vertex $`i`$ and its $`\ell`$ leaves. Spine vertex $`i`$ has transmission

```math
\mathrm{Tr}(i) \;=\; (\ell + 1)\sum_{r=1}^{m} |i - r| + \ell m \;=\; \frac{\ell + 1}{2}\bigl(i(i - 1) + (m - i)(m - i + 1)\bigr) + \ell m,
```

and each leaf in cluster $`i`$ has transmission $`\mathrm{Tr}(i) + n - 2`$. Because $`i(i - 1) + (m - i)(m - i + 1)`$
is convex in $`i`$ and symmetric under $`i \leftrightarrow m + 1 - i`$, the maximum transmission occurs at the end
leaves ($`i = 1, m`$):

```math
\mathrm{Tr}_{\max} \;=\; \frac{\ell + 1}{2}\,m(m - 1) + \ell m + m(\ell + 1) - 2 \;=\; \frac{\ell + 1}{2}\,m^2 + \frac{3\ell + 1}{2}\,m - 2.
```

To bound $`\lambda_2(G)`$ from above, put $`y_i = (\ell + 1)^{-1/2}\sum_{u \in \text{cluster } i} x_u`$ and
$`s_j = \sum_{i=1}^j y_i`$ ($`0 \le j \le m`$). For $`x \perp \mathbf{1}`$ we have $`s_0 = s_m = 0`$, and
$`\|y\|^2 \le \|x\|^2`$ by Cauchy–Schwarz on each cluster. In (2), the $`m\ell`$ leaf edges contribute
$`2\sum_{\text{leaves } u} x_u^2 \le 2\|x\|^2`$ and the $`j`$-th spine edge contributes $`2(\ell + 1)s_j^2`$, so

```math
x^{\mathsf T} L x \;\le\; (\mathrm{Tr}_{\max} + 2)\,\|x\|^2 \;+\; 2(\ell + 1)\sum_{j=1}^{m-1} s_j^2.
```

Let $`W = \{x \perp \mathbf{1} : \sum_{j=1}^{m-1} s_j \sin(j\pi/m) = 0\}`$. On sequences $`(s_j)`$ with
$`s_0 = s_m = 0`$, the quadratic form $`\|y\|^2 = \sum_{i=1}^m (s_i - s_{i-1})^2`$ has eigenvalues
$`4\sin^2(k\pi/(2m))`$ and orthogonal eigenvectors $`(\sin(jk\pi/m))_{j=1}^{m-1}`$ for $`1 \le k \le m - 1`$. On
$`W`$, the $`k = 1`$ mode vanishes, so $`\|y\|^2 \ge 4\sin^2(\pi/m)\sum_{j=1}^{m-1} s_j^2`$. Because
$`U = W \oplus \mathbb{R}\mathbf{1}`$ has dimension at least $`n - 1`$ and $`L\mathbf{1} = 0`$, Courant–Fischer gives

```math
\lambda_2(G) \;\le\; \max_{u \in U \setminus \{0\}} \frac{u^{\mathsf T} L u}{\|u\|^2} \;\le\; \mathrm{Tr}_{\max} + 2 + \frac{\ell + 1}{2\sin^2(\pi/m)} \;=\; \frac{\ell + 1}{2}\left(m^2 + \frac{1}{\sin^2(\pi/m)}\right) + \frac{3\ell + 1}{2}\,m. \qquad\qquad (3)
```

Since $`t \mapsto (\sin t)/t`$ decreases on $`(0, \pi/2]`$, $`m\sin(\pi/m)`$ increases with $`m \ge 2`$. At $`m = 5`$,
$`\sin^2(\pi/5) = (5 - \sqrt{5})/8`$, and $`3(5 - \sqrt{5}) > 8`$ since $`(15 - 8)^2 = 49 > 45 = (3\sqrt{5})^2`$.
Hence $`m^2\sin^2(\pi/m) > 25/3`$ for all $`m \ge 5`$, so $`1/\sin^2(\pi/m) < 3m^2/25`$ and

```math
\lambda_2(G) \;<\; U(m, \ell) \;:=\; \frac{14(\ell + 1)}{25}\,m^2 + \frac{3\ell + 1}{2}\,m.
```

To bound $`\lambda_1(G)`$ from below, define $`z_u = t_i := m + 1 - 2i`$ for every vertex $`u`$ in cluster $`i`$. Then
$`z \perp \mathbf{1}`$, $`\|z\|^2 = (\ell + 1)\sum_{i=1}^m t_i^2 = (\ell + 1)m(m^2 - 1)/3`$, and across the $`j`$-th
spine edge $`\sum_{i=1}^j t_i = j(m - j)`$, giving
$`2(\ell + 1)^2\sum_{j=1}^{m-1} j^2(m - j)^2 = (\ell + 1)^2 m(m^2 - 1)(m^2 + 1)/15`$. Using
$`i(i - 1) + (m - i)(m - i + 1) = (m^2 - 1 + t_i^2)/2`$ and $`\sum_{i=1}^m t_i^4 = m(m^2 - 1)(3m^2 - 7)/15`$ in (2),
the $`\pm 2\ell/(\ell + 1)`$ terms cancel and the Rayleigh quotient evaluates to

```math
\lambda_1(G) \;\ge\; \frac{z^{\mathsf T} L z}{\|z\|^2} \;=\; \frac{3(\ell + 1)}{5}\,m^2 + 2\ell m - \frac{2(\ell + 1)}{5} \;=:\; L(m, \ell).
```

Substitute $`m = x + 5`$ and $`\ell = y + 1`$ with $`x, y \ge 0`$:

```math
95\,L(m, \ell) - 98\,U(m, \ell) \;=\; \frac{53}{25}\,x^2 y + \frac{106}{25}\,x^2 + \frac{321}{5}\,xy + \frac{182}{5}\,x + 230y \;\ge\; 0.
```

Therefore $`98\,\lambda_2(G) < 98\,U(m, \ell) \le 95\,L(m, \ell) \le 95\,\lambda_1(G)`$. Dividing (3) by
$`L(m, \ell)`$ as $`m \to \infty`$ for fixed $`\ell`$ gives the limit bound $`5(\pi^2 + 1)/(6\pi^2)`$. $`\blacksquare`$

Definition 2.3 of [1] fixes the number of leaves only at the internal vertices of the spine and leaves the two ends
free, so $`P_m \circ \overline{K}_\ell`$ is a uniform caterpillar in the sense of [1], and Proposition 3 refutes
Theorem 5.8 as stated. The other common choice puts one leaf at each end of the spine and $`\ell`$ at the internal
vertices. Proposition 3 does not cover it for $`\ell \ge 2`$, and there we have only computations, not a proof. For
$`1 \le \ell \le 5`$ and $`5 \le m \le 80`$ the ratio $`\lambda_2/\lambda_1`$ lies between 0.823 and 0.921 (the
largest at $`m = 5`$, $`\ell = 5`$), and at $`m = 80`$ it is between 0.823 and 0.833. For fixed $`m`$ and growing
$`\ell`$ the ratio does approach 1 (0.997 at $`m = 5`$, $`\ell = 256`$), but for $`m = 5`$ the gap
$`\lambda_1 - \lambda_2`$ is above 7 at every $`\ell \le 64`$ and at $`\ell = 128, 256`$, while $`\lambda_1/n^2`$
tends to 0. So the first claim of Theorem 5.8, $`\lambda_1 - \lambda_2 = O(\lambda_1/n^2)`$, fails numerically there
too.

The proof of Theorem 5.8 in [1] fails in three places: it states that the path has
$`\lambda_1(P_m) - \lambda_2(P_m) = O(1/m^2)`$ (numerically both eigenvalues and their gap grow like $`m^2`$), treats
attaching leaves as an $`O(1)`$ low-rank perturbation of $`D^L(P_m)`$ although each leaf enlarges the matrix and shifts
every transmission, and invokes the false linear bound $`\lambda_1 \le cn`$ of Theorem 5.6. (For the path itself,
$`\lambda_1/m^2 \to 0.610`$ and $`\lambda_2/m^2 \to 1/2`$ numerically, so the gap is near $`0.11\,m^2`$ at
$`m = 160`$.)

## Appendix A. Verification

The script below needs only Python and numpy. It rebuilds the comb, computes all distances, and prints $`U_r(C)`$, the
right-hand side of (1) and their difference for $`r = 5, 6, 7`$.

```python
import numpy as np
edges = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (1, 6), (2, 7), (3, 8), (4, 9)]
n = 10
D = np.full((n, n), np.inf); np.fill_diagonal(D, 0)
for u, v in edges: D[u, v] = D[v, u] = 1
for k in range(n): D = np.minimum(D, D[:, [k]] + D[[k], :])     # all distances
W = D.sum() / 2                                                    # Wiener index, 125
ev = np.sort(np.linalg.eigvalsh(np.diag(D.sum(1)) - D))[::-1]      # distance Laplacian
for r in (5, 6, 7):
    bound = W + r * (r + 1) * (r + 2) / 6
    print(r, round(ev[:r].sum(), 3), bound, round(ev[:r].sum() - bound, 3))
```

The repository's checks compute each integer characteristic polynomial exactly, isolate roots in rational intervals,
and verify Proposition 2 for combs with up to 40 spine vertices and Proposition 3 symbolically and by primitive-integer
Sturm sequences.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_dl_brouwer.py
python verify/recheck_caterpillar_58.py
```

<details><summary>The comb as an edge list and in graph6</summary>

Spine 0–1, 1–2, 2–3, 3–4; leaves 0–5, 1–6, 2–7, 3–8, 4–9 (the labels in Figure 1). In graph6: `IhEA@?OA?`.
</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. A. S. Alali, K. Rani, S. A. Mir, and J. Nisar, *On a spectral concentration in Brouwer-type conjecture for a
   uniform caterpillar graphs*, AIMS Math. **11** (2026), no. 5, 15199–15214,
   [doi:10.3934/math.2026625](https://doi.org/10.3934/math.2026625).
2. M. Aouchiche and P. Hansen, *Two Laplacians for the distance matrix of a graph*, Linear Algebra Appl. **439**
   (2013), no. 1, 21–33, [doi:10.1016/j.laa.2013.02.030](https://doi.org/10.1016/j.laa.2013.02.030).
3. Y. Zhou, L. Wang, and Y. Chai, *Brouwer type conjecture for the eigenvalues of distance Laplacian matrix of a
   graph*, Comput. Appl. Math. **44** (2025), no. 3, Paper No. 138,
   [doi:10.1007/s40314-025-03095-0](https://doi.org/10.1007/s40314-025-03095-0).

4. R. Zhang, *Disproof and asymptotic analysis of a distance Laplacian analog of Brouwer's conjecture*, preprint,
   Zenodo, 30 November 2026, [doi:10.5281/zenodo.24684122](https://doi.org/10.5281/zenodo.24684122).
5. D. Barlas, *Asymptotic thresholds for Brouwer-type inequalities of the distance Laplacian and distance signless
   Laplacian*, preprint, Zenodo, 2 December 2026,
   [doi:10.5281/zenodo.24743869](https://doi.org/10.5281/zenodo.24743869).
6. A. Kolumum Raja, *Cubic excess in two Brouwer-type inequalities for distance matrices*, preprint,
   hexagonmath.org/abs/2612.10704 (29 December 2026).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
