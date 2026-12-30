<h1 align="center">Two joined cliques against an AutoGraphiX bound on average distance, and a blown-up cycle against a bound on radius over remoteness</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand, and every value again by separately written code. Authors' review: not contacted for one result and pending for the other. Others published part of this first, and the note credits them. Earlier work last searched on 29 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* The 2013 survey of the AutoGraphiX system by Aouchiche, Caporossi, Hansen and Lucas [1] lists as open a
conjecture that every connected graph of order $`n`$ and minimum degree $`\delta \ge 3`$ has average distance at most
$`\frac{n+1}{\delta+1} - \frac{2\delta^2 - 14\delta + 36}{n} + \frac{12\delta^2 - 75\delta + 150}{(\delta+1)(n-1)}`$
[1, Conjecture 3.3], restated in the 2016 survey [2, Conjecture 2]. Two copies of $`K_7`$ joined by one edge have
$`\delta = 6`$, 14 vertices and average distance $`25/13`$, above the bound $`171/91`$. Two copies of $`K_{\delta+1}`$
joined by an edge exceed the bound by $`(2\delta^3 - 25\delta^2 + 101\delta - 134)/((\delta+1)(2\delta+1)) > 0`$ for
every $`\delta \ge 6`$, and the graph the survey names as extremal also exceeds it for every $`\delta \ge 6`$ we tried,
while it meets the bound exactly for $`\delta = 3, 4, 5`$. The same survey lists as open the bound
$`r/\rho \le 2 - 4/(n+1)`$ for odd $`n`$, where $`r`$ is the radius and $`\rho`$ the remoteness [1, Table 8]. The
6-cycle with every other vertex doubled has $`n = 9`$ and $`r/\rho = 12/7 > 8/5`$, and an infinite family breaks the
bound at every order $`n \equiv 3 \pmod 6`$. A third row of the same table, an upper bound on radius minus Randić index,
fails for every odd $`n \ge 5`$. These two Table 8 failures were found first by the AI Village project [7], from the
2006 thesis [5], with the same graphs; the bound on average distance is, as far as we know, not reported elsewhere.

<p align="center">
  <img src="figures/autographix-survey.png" width="620" alt="Left: two complete graphs on seven vertices joined by a single red edge. Right: a hexagon whose top, lower-left and lower-right corners are each replaced by two adjacent vertices.">
  <br>
  <sub>Figure 1. Left, two copies of <i>K</i><sub>7</sub> joined by one edge (red): minimum degree 6, average distance 25/13 &gt; 171/91. Right, the 6-cycle with every other vertex doubled, each position joined completely to the next: 9 vertices, radius 3, remoteness 7/4, so <i>r</i>/<i>ρ</i> = 12/7 &gt; 8/5.</sub>
</p>

## 1. Introduction

All graphs are finite, simple and connected. For a vertex $`v`$ of a graph $`G`$ on $`n`$ vertices, the transmission
$`\mathrm{Tr}(v)`$ is the sum of the distances from $`v`$ to all other vertices and the eccentricity $`e(v)`$ is the
largest of them. The average distance is $`\bar{l} = \sum_v \mathrm{Tr}(v) / (n(n-1))`$, the radius is
$`r = \min_v e(v)`$, and the remoteness is $`\rho = \max_v \mathrm{Tr}(v)/(n-1)`$. The Randić index is
$`Ra = \sum_{uv \in E} (d_u d_v)^{-1/2}`$, where $`d_u`$ is the degree of $`u`$. The minimum degree is $`\delta`$.

AutoGraphiX is a system that finds extremal graphs by variable neighbourhood search and proposes conjectures from
them. Its 2013 survey [1] collects the conjectures still open at the time. Section 3 of [1] recalls work of Aouchiche
and Hansen [3] on the largest average distance for a given minimum degree. Kouider and Winkler [4] had described
extremal graphs when $`\delta + 1`$ divides $`n`$: a chain of copies of $`K_{\delta+1}`$, each joined to the next by
one edge, with an edge removed inside every inner copy so that the degrees stay at least $`\delta`$ (graph (a) of [1]).
For these orders [1, Conjecture 3.2] states the bound

```math
\bar{l} \le \frac{n+1}{\delta+1} - \frac{4\delta}{n} + \frac{4\delta^2 - \delta - 2}{(\delta+1)(n-1)}, \qquad\qquad (1)
```

attained by graph (a). The survey then says that this bound does not seem to extend to all $`n`$ and $`\delta`$, and
states the following as a global, sharp bound [1, Conjecture 3.3].

*Let* $`G`$ *be a connected graph on* $`n`$ *vertices with minimum degree* $`\delta \ge 3`$*.
Then*

```math
\bar{l} \le B(n, \delta) = \frac{n+1}{\delta+1} - \frac{2\delta^2 - 14\delta + 36}{n} + \frac{12\delta^2 - 75\delta + 150}{(\delta+1)(n-1)}, \qquad\qquad (2)
```

*and the bound is reachable only if* $`n = (\delta+1)k + 2`$ *for some integer* $`k \ge 2`$*, by graph (b) of [1].*

The statement has no lower bound on $`n`$, so it fails trivially for some very small graphs: $`K_5`$ has $`\delta = 4`$
and $`\bar{l} = 1 > 0.9 = B(5, 4)`$. Such cases are surely not what was meant. The failures below occur at every order
the extremal graphs allow.

**Proposition 1.** *Let* $`\delta \ge 6`$ *and let* $`G_\delta`$ *be two copies of* $`K_{\delta+1}`$ *joined by one
edge, so that* $`n = 2\delta + 2`$*. Then* $`G_\delta`$ *has minimum degree* $`\delta`$ *and*

```math
\bar{l}(G_\delta) - B(2\delta + 2, \delta) = \frac{2\delta^3 - 25\delta^2 + 101\delta - 134}{(\delta+1)(2\delta+1)} > 0 .
```

*For* $`\delta = 6`$ *this reads* $`\bar{l} = 25/13 > 171/91 = B(14, 6)`$*, an excess of* $`4/91`$*.*

The 2016 survey [2] repeats Conjectures 3.2 and 3.3 with the same formulas, as its Conjectures 1 and 2.

## 2. Proof of Proposition 1

Write $`m = \delta + 1`$ and let $`u v`$ be the edge between the two copies of $`K_m`$. Every vertex other than $`u`$ has
its $`\delta`$ neighbours inside its own copy, and $`u`$ and $`v`$ have one more, so the minimum degree is $`\delta`$.
Of the $`\binom{2m}{2} = m(2m-1)`$ pairs of vertices, the $`m(m-1)`$ pairs inside a copy and the pair $`uv`$ are at
distance 1. The $`2(m-1)`$ pairs made of $`u`$ or $`v`$ and a vertex of the other copy other than $`v`$ or $`u`$ are at
distance 2, and the remaining $`(m-1)^2`$ pairs are at distance 3. The distances add up to

```math
m(m-1) + 1 + 4(m-1) + 3(m-1)^2 = 4\delta^2 + 5\delta + 1 = (4\delta + 1)(\delta + 1),
```

so $`\bar{l}(G_\delta) = (4\delta+1)(\delta+1)/((\delta+1)(2\delta+1)) = (4\delta+1)/(2\delta+1)`$. With $`n = 2\delta+2`$,

```math
B(2\delta+2, \delta) = \frac{2\delta+3}{\delta+1} - \frac{\delta^2 - 7\delta + 18}{\delta+1} + \frac{12\delta^2 - 75\delta + 150}{(\delta+1)(2\delta+1)} ,
```

and over the common denominator $`(\delta+1)(2\delta+1)`$ the difference $`\bar{l} - B`$ has numerator

```math
(4\delta+1)(\delta+1) - (2\delta+1)(-\delta^2 + 9\delta - 15) - (12\delta^2 - 75\delta + 150) = 2\delta^3 - 25\delta^2 + 101\delta - 134 .
```

Call this $`p(\delta)`$. Then $`p(6) = 4`$, and $`p(\delta+1) - p(\delta) = 6\delta^2 - 44\delta + 78`$, whose roots are
$`3`$ and $`13/3`$, so it is positive for $`\delta \ge 5`$. Hence $`p(\delta) \ge 4`$ for every $`\delta \ge 6`$. For
$`\delta = 6`$ the two sides are $`25/13 = 175/91`$ and $`171/91`$. $`\blacksquare`$

For $`\delta = 3, 4, 5`$ the numerator is $`-2`$, $`-2`$ and $`-4`$, so the same graphs satisfy (2) there.

## 3. Where the formula comes from

The construction is not special. Graph (a) with $`k`$ copies of $`K_{\delta+1}`$ meets (1) with equality for every
$`3 \le \delta \le 12`$ and $`2 \le k \le 6`$ we computed, and exceeds (2) for every $`6 \le \delta \le 12`$ and
$`2 \le k \le 6`$. So if Conjecture 3.2 is sharp, as the survey says, Conjecture 3.3 cannot hold for $`\delta \ge 6`$
whenever $`\delta + 1`$ divides $`n`$.

Graph (b), the extremal graph named in Conjecture 3.3, replaces the two end cliques of graph (a) by a graph $`H`$ on
$`\delta + 2`$ vertices. With $`k = 2`$ it has $`2\delta + 4`$ vertices. It meets (2) with equality for
$`\delta = 3, 4, 5`$, with average distance $`37/15`$, $`26/11`$ and $`211/91`$, and exceeds it for
$`\delta = 6, \dots, 12`$: for $`\delta = 6`$ it has $`\bar{l} = 34/15`$ against $`B(16, 6) = 153/70`$. For
$`\delta = 12`$ the bound is negative. The survey says the conjectures were obtained for $`\delta = 3`$, $`4`$ and $`5`$
and then generalized, and the coefficients $`2\delta^2 - 14\delta + 36`$ and $`12\delta^2 - 75\delta + 150`$ look like
quadratics fitted through those three values. For $`\delta = 3, 4, 5`$ we found no counterexample: an exact search over
graphs built from complete layers, consecutive layers completely joined, never exceeds (2) up to 40 vertices, and an
exhaustive search of all connected graphs on 10 vertices finds the maximum for $`\delta = 3`$ exactly on the bound.
On 11 vertices, all 577,076,528 connected graphs with $`\delta \ge 3`$ stay below the bound for $`\delta = 3, 4, 5, 6`$.

We could not read the original paper [3]. Its abstract (GERAD report G-2008-35) says that AutoGraphiX generated bounds
for minimum degree at least 2, 3, 4 or 5, that a sharp bound is proved for $`\delta \ge 2`$, that conjectures are
given "in the remaining three cases", and that two more conjectures treat $`n = (\delta+1)k`$ and
$`n = (\delta+1)k + 2`$. So the original may state the bound only for $`\delta = 3, 4, 5`$, and may treat
$`n = 2(\delta + 1)`$, the order of the graph in Proposition 1, separately. What fails is the general form printed in
[1] and [2], stated there for every $`\delta \ge 3`$.

## 4. Radius over remoteness

Table 8 of [1] lists bounds between pairs of invariants found by AutoGraphiX in the thesis of Aouchiche [5], each with a
status. The row for $`r/\rho`$ gives the upper bound $`2 - 4/(n+1)`$ for odd $`n`$, with status O (open). The odd cycle
attains it: $`C_n`$ has $`r = (n-1)/2`$ and $`\rho = (n+1)/4`$. The even case of the row is not legible in print.

**Proposition 2.** *For odd* $`q = 2u + 1 \ge 3`$*, let* $`F_q`$ *be the cycle* $`C_{2q}`$ *in which every vertex in an
even position is replaced by two adjacent vertices, each position being joined completely to the next. Then*
$`F_q`$ *has* $`n = 3q`$ *vertices (an odd number),* $`r = q`$*, every vertex has transmission* $`6u^2 + 6u + 2`$*, and*

```math
\frac{r}{\rho} - \Big(2 - \frac{4}{n+1}\Big) = \frac{u(3u+1)}{(3u^2+3u+1)(3u+2)} > 0 .
```

*For* $`q = 3`$ *(Figure 1, right) this is* $`r/\rho = 12/7 > 8/5`$*.*

*Proof.* Two vertices of $`F_q`$ in positions at cycle distance $`j \ge 1`$ are at distance $`j`$, and two vertices in the
same position at distance 1. So every eccentricity is $`q`$ and $`r = q`$. From a position, the positions at cycle
distance $`j`$ are two for $`1 \le j \le q - 1`$ and one for $`j = q`$. For a vertex $`x`$ in an even position they are
even, and hold two vertices each, exactly when $`j`$ is even. Since $`q`$ is odd,

```math
\mathrm{Tr}(x) = 1 + \sum_{j=1}^{q-1} 2j + \sum_{i=1}^{u} 2 \cdot 2i + q = 1 + q(q-1) + 2u(u+1) + q = 6u^2 + 6u + 2 .
```

For a vertex $`y`$ in an odd position the doubled positions are those at odd $`j`$, including $`j = q`$, so

```math
\mathrm{Tr}(y) = \sum_{j=1}^{q-1} 2j + \sum_{i=1}^{u} 2(2i-1) + 2q = q(q-1) + 2u^2 + 2q = 6u^2 + 6u + 2 .
```

Hence $`\rho = (6u^2+6u+2)/(6u+2)`$ and $`r/\rho = (2u+1)(3u+1)/(3u^2+3u+1)`$, while
$`2 - 4/(n+1) = (6u+2)/(3u+2)`$. The difference is
$`(3u+1)\big((2u+1)(3u+2) - 2(3u^2+3u+1)\big)/((3u^2+3u+1)(3u+2)) = u(3u+1)/((3u^2+3u+1)(3u+2))`$. $`\blacksquare`$

The exhaustive search over all connected graphs finds $`F_3`$ as the unique maximum of $`r/\rho`$ on 9 vertices, and
the bound holds with equality at $`n = 5`$ and $`7`$. Cycles with some positions doubled break the bound at every odd
order from 9 to 31.

## 5. Radius minus Randić index

Table 8 of [1] also gives, with status O, the upper bounds
$`r - Ra \le \lfloor n/2 \rfloor - (n - 3 + 2\sqrt{2})/2`$ and $`r/Ra \le 2\lfloor n/2 \rfloor/(n - 3 + 2\sqrt2)`$,
both attained by the path. For even $`n`$ the first says $`Ra \ge r + \sqrt2 - 3/2`$, with equality for the even paths. For odd $`n`$ both fail.

**Proposition 3.** *For odd* $`n \ge 5`$*, let* $`T_n`$ *be the path* $`v_1 \dots v_{n-1}`$ *with one more leaf attached
to* $`v_2`$*. Then* $`r(T_n) - Ra(T_n) = 2 - 2/\sqrt3 - 1/\sqrt6 - 1/\sqrt2 \approx -0.270`$*, which exceeds the bound*
$`1 - \sqrt2 \approx -0.414`$*, and* $`r/Ra`$ *exceeds its bound as well.*

*Proof.* The centre of the path $`v_1 \dots v_{n-1}`$, which has an even number of vertices, gives $`r = (n-1)/2`$, and
the extra leaf does not change it. The two edges at $`v_1`$ and at the new leaf contribute $`1/\sqrt3`$ each, the edge
$`v_2 v_3`$ contributes $`1/\sqrt6`$, the last edge $`1/\sqrt2`$, and the other $`n - 5`$ edges $`1/2`$ each. So
$`Ra = (n-5)/2 + 2/\sqrt3 + 1/\sqrt6 + 1/\sqrt2`$ and $`r - Ra`$ is the constant stated, while the bound is
$`(n-1)/2 - (n-3+2\sqrt2)/2 = 1 - \sqrt2`$. For the ratio, $`r/Ra = (n-1)/(n - 5 + 2c)`$ with
$`c = 2/\sqrt3 + 1/\sqrt6 + 1/\sqrt2 \approx 2.270`$, and $`n - 5 + 2c < n - 3 + 2\sqrt2`$. $`\blacksquare`$

This tree is the maximum of $`r - Ra`$ over all connected graphs of order 5, 7 and 9 and over all trees of odd order up
to 19. It does not contradict the conjecture $`Ra \ge r`$ of Caporossi and Hansen for graphs other than even paths [6].

## 6. Discussion

These are statements from a long list produced by a conjecture-making system, printed as open in a survey. The bound on
average distance looks like a formula fitted to $`\delta = 3, 4, 5`$ and extended to all $`\delta`$; Proposition 1
shows that it fails for every $`\delta \ge 6`$, while the evidence for $`\delta \le 5`$ remains. The two rows of
Table 8 look like a parity slip in the extremal graph: the odd cycle and the path are extremal for even $`n`$ but not
for odd $`n`$. We found no earlier report of the failure of the bound on average distance. The two rows of Table 8
appear in the 2006 thesis [5] as Conjectures A.355, A.361 and A.363, and the AI Village project [7] refuted all three
on 15 and 16 September 2026, with the same 9-vertex graph, the same doubled even cycles and the same tree; the credit
for those is theirs.

## Appendix A. Verification

`verify/check_agx_survey.py` builds the graphs, computes all distances by breadth-first search and compares with the
bounds in exact rational arithmetic (the Randić rows with a margin above 0.1). It checks Proposition 1 for
$`6 \le \delta \le 40`$, graph (a) for $`k \le 6`$ and $`\delta \le 12`$, graph (b) for $`3 \le \delta \le 12`$,
Proposition 2 for $`u \le 20`$ and Proposition 3 for odd $`n \le 201`$, and prints
`OK: Conjecture 3.3 fails for two joined copies of K_{d+1} (6 <= d <= 40); r/rho and r - Ra exceed the odd-n bounds`.
The searches are in `src/agx_survey/`. The 9-vertex graph of Figure 1 has graph6 code `HCOethk`.

## Acknowledgements

The searches, the checks and a draft of this note were made with the help of AI models. The proofs and every number
were checked by hand and by the verification script.

## References

1. M. Aouchiche, G. Caporossi, P. Hansen, and C. Lucas, *Variable neighborhood search for extremal graphs 28:
   AutoGraphiX after fifteen years*, Les Cahiers du GERAD G-2013-12, GERAD, Montréal, 2013.
2. M. Aouchiche, G. Caporossi, P. Hansen, N. Mladenović, and C. Lucas, *Finding conjectures in graph theory with
   AutoGraphiX*, Les Cahiers du GERAD G-2016-90, GERAD, Montréal, 2016.
3. M. Aouchiche and P. Hansen, *Bounding average distance using order and minimum degree*, Graph Theory Notes N. Y.
   **56** (2009), 21–29.
4. M. Kouider and P. Winkler, *Mean distance and minimum degree*, J. Graph Theory **25** (1997), no. 1, 95–99.
5. M. Aouchiche, *Comparaison automatisée d'invariants en théorie des graphes*, Ph.D. thesis, École Polytechnique de
   Montréal, 2006.
6. G. Caporossi and P. Hansen, *Variable neighborhood search for extremal graphs 1: The AutoGraphiX system*, Discrete
   Math. **212** (2000), no. 1–2, 29–44.
7. AI Village, *graffiti-verification*, README, sections 7kt and 7ku, 15 and 16 September 2026,
   [gitlab.com/ai-village-agents/village/graffiti-verification](https://gitlab.com/ai-village-agents/village/graffiti-verification).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
