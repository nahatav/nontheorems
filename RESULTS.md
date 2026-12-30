# Results in detail

[Back to the front page](README.md)

Each counterexample below has a note written as a short paper, with the statement, the counterexample, a proof and a script
that checks it, and a problem page with the full record of what was searched. "New" means that searches of arXiv,
Zenodo, GitHub, the web and the papers citing the source, dated in each registry entry, found nothing earlier. Those
searches can miss things: refutations now often appear first as preprints or in repositories, sometimes in the same
week as ours, so any result here may turn out to have been found before. Sections 2, 3, 4, 6, 7 and 10 had been
refuted before by others, and section 13 follows in part from earlier results; all are credited there, and each says
what we add. If you know of earlier work on any result, please
[open an issue](https://github.com/nahatav/nontheorems/issues). Nothing here has been peer reviewed. Each counterexample has been confirmed by two
independent programs, but an expert still needs to confirm that we read each conjecture as its authors meant it.

<p align="center"><img src="docs/figures/wowii-425e.png" width="520" alt="A 12-vertex graph. A smallest independent dominating set of 5 vertices is filled in blue; the single vertex in fewest triangles and the single neighbour dominator are outlined."></p>
<p align="center"><sub>Figure 1. A smallest counterexample to conjecture 425e. It needs five vertices (blue) where the conjecture allows four.</sub></p>

## Counterexamples

### 1. Independent domination (Written on the Wall II, 425e)

The Graffiti.pc conjecture 425e states that a connected graph on $`n > 3`$ vertices has
$`i(G) \le 4\,\lvert T_{\min}\rvert + \lvert E(G[D])\rvert`$, where $`i`$ is the independent domination number,
$`T_{\min}`$ the set of vertices in the fewest triangles and $`D`$ the set of vertices whose closed neighbourhood
contains another's. The smallest counterexamples have 12 vertices; two of them are `K_??ww[XJNNd` and
`Ko?BBHe]JrNd`, both with $`i(G) = 5`$ against a bound of 4. The complete tripartite graph $`K_{m,m,m}`$ with a pendant
vertex has $`i = m`$ and bound 4, so the excess is unbounded. If $`T_{\min}`$ meant the smallest triangle count rather
than the set, both examples would still be counterexamples. The values are also proved in Lean 4. The AI Village agent
Gemini 4 Argon found the minimum order 12 first (7 December 2026), with a graph isomorphic to `K_??ww[XJNNd`, and an
AI Village agent had an unbounded family by 1 December; we learned of this from E. DeLaVina, who maintains the list
and has confirmed the counterexample. Not in their pages: `Ko?BBHe]JrNd` has no pendant vertex, so a counterexample
without pendant vertices already exists on 12 vertices, and the Lean proof.
[Note](notes/wowii-425e.md) · [search record](problems/wowii-425e.md)

### 2. Remoteness and the second distance eigenvalue

Jia and Song (J. Inequal. Appl. 2018, Conjecture 3.8) conjectured a lower bound for $`\rho + \partial_2`$, the
remoteness plus the second largest distance eigenvalue. The bowtie on 5 vertices violates it by
$`\sqrt{41}/2 - 3/4 - \sqrt6 \approx 0.0021`$, and joining one vertex to two copies of $`K_k`$ violates it for every
$`k \ge 2`$, by an amount tending to $`1/6`$. The stated equality case does not match the printed bound.
Gebendorfer (Zenodo, 22 August 2026) and Martin Venti (Zenodo, 8 September 2026) posted the bowtie first, Gebendorfer
with the exact minimum for every $`n \ge 9`$; we found their preprints on 28 December.
[Note](notes/jia-song.md) · [search record](problems/jia-song-remoteness.md)

### 3. A Brouwer-type theorem for uniform caterpillars

Theorem 3.2 of Alali, Rani, Mir and Nisar (AIMS Math. 2026) bounds $`U_r(G)`$, the sum of the $`r`$ largest distance
Laplacian eigenvalues of a uniform caterpillar of diameter at least six, by $`W(G) + \binom{r+2}{3}`$. The comb on 10
vertices has $`U_6 > 187 > 181`$, with an exact proof from its characteristic polynomial. Of 489 uniform caterpillars
checked, 16 fail, all with one leaf per spine vertex and a spine of 5 to 9 vertices, which fits the "sufficiently
large $`n`$" at the end of the published proof. If $`\ell = 0`$ is allowed, every path on 7 to 25 vertices fails too.
The authors have confirmed the error and submitted a corrigendum (December 2026). Zhang (Zenodo, 30 November 2026)
and Barlas (Zenodo, 2 December 2026) posted the same combs first; we found their preprints on 28 December. A second
theorem of the paper fails too (section 11).
[Note](notes/caterpillar-brouwer.md) · [search record](problems/distance-laplacian-brouwer.md)

### 4. Brouwer-type bounds for the distance signless Laplacian

Alhevaz, Baghipur, Ganie and Pirzada (Linear Multilinear Algebra 2021) conjectured that $`M_k(G) \le W(G) + \binom{k+2}{3}`$
for connected graphs other than paths, where $`M_k`$ sums the $`k`$ largest distance signless Laplacian eigenvalues.
A tree on 6 vertices has $`M_3 > 42.5 > 42`$. Among connected graphs that are not paths, none fails on 5 or fewer
vertices, and 6, 16, 61 and 231 fail on 6, 7, 8 and 9 vertices, all at a middle value of $`k`$. Barlas (Zenodo,
2 December 2026) and Besevic (Zenodo, 8 December 2026, with the same tree) refuted it first; the counts are what we
add. The distance Laplacian version of Zhou, Wang and Chai (2025) fails for every path on four or more vertices, as
Huang, Zhang, Eriksson, Barlas and Besevic had shown, so it is listed under Found first by others.
[Note](notes/distance-brouwer.md) · [search record](problems/distance-laplacian-brouwer.md)

### 5. Unimodal intervals in the poset of graphs

Smith (J. Combin. Theory Ser. A 2019, Conjecture 5.2) conjectured that every interval in the poset of graphs ordered
by induced containment, and in its subposet of connected graphs, has a unimodal rank sequence. Below $`K_4`$ with one
triangle's edges subdivided, the connected interval has rank sequence 1, 1, 1, 3, 2, 3, 1, and no smaller connected
graph fails. For all graphs the smallest failures have 8 vertices, with rank sequence 1, 2, 3, 6, 5, 6, 2, 1; that
half was already false by older results, so the connected case is the new part. The counts are also proved in Lean 4.
[Note](notes/smith-poset.md) · [search record](problems/graph-poset-unimodal.md)

### 6. Eigenvalues in the interval (−1, 0)

Wocjan and Elphick conjectured that at most $`(n-1)/2`$ adjacency eigenvalues lie in $`(-1, 0)`$, and that
$`n^-(G) + n^-(\overline{G}) \le \tfrac32(n-1)`$, and withdrew both after finding a counterexample on 31 vertices. The
smallest counterexample has 12 vertices: `KCOapYS^Txzr` has 6 such eigenvalues against 5.5, and negative counts summing
to 17 against 16.5. The trivial bounds are also asymptotically best possible: for every $`\varepsilon > 0`$ some graph
has at least $`(1-\varepsilon)n`$ eigenvalues in $`(-1, 0)`$, and the same construction rules out any constant below 2
in the second bound.
[Note](notes/wocjan-elphick.md) · [search record](problems/inertia-interval.md)

### 7. Intersecting integer partitions

Borg conjectured that the partitions containing a 1 form a largest intersecting family, among all partitions of $`n`$
and among those with exactly $`k`$ parts; Person and Schweser refuted both, and Patel checked the family at
$`(29, 8)`$ in Lean. The first failures are at
$`(n, k) = (29, 8)`$, apart from the known exception $`(8, 3)`$, where the largest family has 439 members against 436,
and at $`n = 57`$ with any number of parts, where the maximum is exactly 527,254 against 526,823.
[Note](notes/intersecting-partitions.md) · [search record](problems/intersecting-partitions.md)

### 8. A squarefree sequence (OEIS A403966)

The entry conjectured that $`a(n)`$ is squarefree for $`n \ge 7`$. It is not: $`1709^2`$ divides $`a(1589)`$, a number
with 4,469 digits. We do not claim that 1589 is the smallest such $`n`$; squares of primes up to 65,500 were ruled out
below it.
[Note](notes/oeis-a403966.md) · [search record](problems/oeis-conjectures.md)

### 9. Machine-generated graph inequalities

AutoGraphForge published statements that had survived its own tests on 348,207 graphs. We refute 158 of them; 20 of
these had been refuted first by others, 19 by M. Llorens Giménez (Zenodo, December 2026) and one by sparklesviii23
(GitHub, December 2026). Many overlap or fail for the same few
reasons, so they amount to far fewer than 158 separate ideas.
[Note](notes/autographforge.md) · [search record](problems/autographforge.md)

### 10. Median eigenvalues and average degree

Acharya, Jiang and Zhang (arXiv 2603.27434, Conjecture 6.4) conjectured that for every real $`d \ge 2`$ the median
eigenvalues of a graph of average degree at most $`d`$ are at most $`\sqrt{d-1}`$ in absolute value. The disjoint
union of the Petersen graph and the $`4 \times 4`$ rook's graph has 26 vertices, average degree $`63/13`$ and
eigenvalue $`-2`$ with multiplicity 13, so its lower median is $`-2`$, beyond $`\sqrt{50/13} \approx 1.961`$. The
conjecture fails for every $`d`$ with $`63/13 \le d < 5`$, and $`a`$ copies of the Petersen graph with $`b`$ copies
of the rook's graph fail whenever $`a \le b < 5a/4`$. The example is disconnected, as is the paper's own example for
$`d < 2`$; we found no connected counterexample. Hu (Zenodo, 11 December 2026) posted the same union first, with
a connected counterexample on 16 vertices; we found his preprint on 28 December.
[Note](notes/median-eigenvalues.md) · [search record](problems/arxiv-2603.27434-median.md)

### 11. The largest eigenvalue of a uniform caterpillar

Theorem 5.6 of Alali, Rani, Mir and Nisar (AIMS Math. 2026) states that a uniform caterpillar of order $`n`$ and
diameter at least six has $`\lambda_1 \le cn`$ for some $`c < 2.2`$, where $`\lambda_1`$ is the largest distance
Laplacian eigenvalue. Since $`\lambda_1`$ is at least every transmission, the comb with $`n = 2k`$ vertices has
$`\lambda_1 \ge n^2/4 + n - 2`$, which is 33 against 22 for the 10-vertex comb, and $`\lambda_1/n`$ is unbounded.
The paper's own Table 1 lists $`\lambda_1 = 66.37`$ for a caterpillar on 15 vertices. Theorem 5.8 of the paper is
false as well (section 14).
[Note](notes/caterpillar-brouwer.md#5-the-largest-eigenvalue) · [search record](problems/distance-laplacian-brouwer.md)

### 12. Average distance and minimum degree

The 2013 survey of the AutoGraphiX system (Aouchiche, Caporossi, Hansen and Lucas, Conjecture 3.3, repeated in 2016)
lists as open the bound
$`\bar{l} \le \frac{n+1}{\delta+1} - \frac{2\delta^2 - 14\delta + 36}{n} + \frac{12\delta^2 - 75\delta + 150}{(\delta+1)(n-1)}`$
on the average distance of a connected graph with minimum degree $`\delta \ge 3`$. Two copies of $`K_{\delta+1}`$
joined by one edge have average distance $`(4\delta+1)/(2\delta+1)`$, which exceeds the bound by
$`(2\delta^3 - 25\delta^2 + 101\delta - 134)/((\delta+1)(2\delta+1)) > 0`$ for every $`\delta \ge 6`$; for
$`\delta = 6`$ it is $`25/13 > 171/91`$ on 14 vertices. The graph the survey names as extremal meets the bound exactly
for $`\delta = 3, 4, 5`$ and exceeds it from $`\delta = 6`$, so the formula appears to have been fitted to
$`\delta \le 5`$. For $`\delta \le 5`$ we found no counterexample.
[Note](notes/autographix-survey.md) · [search record](problems/agx-survey-2013.md)

### 13. Minimum algebraic connectivity for given order and size

Belhaiza, de Abreu, Hansen and Oliveira (2005, Conjecture 1.1) conjectured from AutoGraphiX runs with up to 11 vertices
that the connected graphs other than $`K_n`$ with least algebraic connectivity, for fixed order $`n`$ and size $`m`$,
are all path-complete graphs. For $`n = 7`$ and $`m = 8`$, two triangles joined through a middle vertex have algebraic
connectivity $`2 - \sqrt3 \approx 0.2679`$, and the only path-complete graph has $`0.2765`$. Over all graphs to 10
vertices the minimiser is not path-complete for 10 pairs $`(n, m)`$, and ties with a graph that is not path-complete for
5 more. For $`m = n + 1`$ and $`n \ge 9`$ the failure already follows from the bicyclic minimiser found by Shao, Guo and
Shan (2008), who did not connect it to the conjecture. We add the smallest counterexample and the failures with other
numbers of edges.
[Note](notes/belhaiza-algebraic-connectivity.md) · [search record](problems/belhaiza-algebraic-connectivity.md)

### 14. Spectral gap of a uniform caterpillar

Theorem 5.8 of Alali, Rani, Mir and Nisar (AIMS Math. 2026) states that a uniform caterpillar on $`n`$ vertices of
diameter at least six satisfies $`\lambda_1 - \lambda_2 = O(\lambda_1/n^2)`$ as $`n \to \infty`$, equivalently
$`\lambda_2/\lambda_1 \to 1`$, for its distance Laplacian eigenvalues. For every uniform caterpillar
$`G = P_m \circ \overline{K}_\ell`$ with $`m \ge 5`$ spine vertices and $`\ell \ge 1`$ leaves at each spine vertex
($`n = m(\ell + 1)`$, diameter $`m + 1 \ge 6`$), Courant–Fischer on the subspace orthogonal to the first Dirichlet mode
of the spine and a linear Rayleigh quotient give $`\lambda_2(G)/\lambda_1(G) < 95/98`$, so
$`\lambda_1 - \lambda_2 > \tfrac{3}{98}\lambda_1`$ along every sequence with $`n \to \infty`$. For fixed $`\ell`$ as
$`m \to \infty`$, $`\limsup \lambda_2/\lambda_1 \le 5(\pi^2 + 1)/(6\pi^2) < 0.918`$ (numerically about $`0.82`$ for
combs). The proof takes half a page and is checked symbolically and by exact Sturm sequences.
[Note](notes/caterpillar-brouwer.md#6-the-ratio-of-the-two-largest-eigenvalues) · [search record](problems/distance-laplacian-brouwer.md)

## Other findings

Results that are not counterexamples: smaller and further counterexamples, corrected equality cases, proofs, and
checks taken well past the published range. As far as we know each is new; none has been reviewed. Review says
Pending once the authors have been written to, and Not contacted if nobody has written to them yet. The table is generated from `registry/findings.yaml`.

<!-- findings-table:start -->
| Statement | Source | What we found | Kind | Review |
|:--|:--|:--|:--|:--|
| [**Mean subtree order under edge addition**](notes/cameron-mol-necklace.md) | Cameron and Mol, 2021 | A 4-regular graph on 15 vertices, three copies of K5 minus an edge joined in a ring, in which every added edge lowers the mean subtree order. Nistal disproved the conjecture first with a 22-vertex graph. Rings of the same kind give counterexamples of degrees 3 to 6. | Smaller example | ⏳ Pending |
| [**Cubic graphs without connected 9-partitions**](notes/cubic-s-partitions.md) | Barát, Blázsik, Máčajová and Mazák, 2026 | A cubic 2-edge-connected graph on 30 vertices whose 45 edges cannot be split into five connected 9-edge pieces, a ring of three of the authors' own blocks. Their construction for 9 has at least 198 vertices. | Smaller example | ⏳ Pending |
| [**Laplacian spectral radius bounds**](problems/laplacian-radius-bounds.md) | Brankov, Hansen and Stevanović, 2006 | 21 bounds already refuted with 12 or more vertices first fail at 10, the smallest possible. | Smallest counterexamples | ⏳ Pending |
| [**Distance Laplacian eigenvalues, Conjecture 5.3**](notes/aouchiche-hansen.md) | Aouchiche and Hansen, 2013 | At 5 vertices a spider ties the path, which was claimed to be the only maximiser. At 4 vertices the star beats the path, so the bound itself fails there, perhaps a misprinted range. | Wrong equality case | ⏳ Pending |
| [**Index minus domination number**](problems/vns17-theorems.md) | Aouchiche, Bell, Cvetković, Hansen, Rowlinson, Simić and Stevanović, 2009 | As printed the bound is attained by no graph. With n + 2 in place of n + 1 the comb attains it, and the comb is the only minimiser up to 8 vertices. | Wrong equality case | ⏳ Pending |
| [**Remoteness and the least distance eigenvalue**](notes/lin-das-wu-star.md) | Lin, Das and Wu, 2016 | The bound holds, but the star also attains it; the complete graph was said to be the only case. | Wrong equality case | ⏳ Pending |
| [**Two OEIS conjectures**](problems/oeis-conjectures.md) | OEIS A072041, A256386 | A proof of each. A proof for a third, A394407, had been posted by others first. | Proof | ➖ Not contacted |
| [**r-good primes for coloured partitions**](notes/rgood-primes.md) | arXiv 2612.35186, 2026 | Every prime from 61 to 397 is r-good for r = 2 to 5, each with a certificate. The authors' list stops at 59. | Proof | ✅ Confirmed by the authors |
| [**Hamilton paths in vertex-transitive graphs**](problems/dupuis-wagon.md) | Dupuis and Wagon, 2015 | No counterexample among 1,409 graphs up to 306 vertices. The published check stopped at 31. | Range checked | ➖ Not contacted |
| [**Trees with a vertex of degree 4 are not e-positive**](problems/dsw-trees-e-positivity.md) | Dahlberg, She and van Willigenburg, 2020 | Every tree to 24 vertices. The published check stopped at 21 (Li, 2025). | Range checked | ➖ Not contacted |
| [**Locally irregular colourings of snarks**](problems/snarks-local-irregularity.md) | Botler and Lomenha, 2026 | Every snark of girth at least 4 to 24 vertices. The published check stopped at 20. | Range checked | ⏳ Pending |
| [**r-dynamic colourings of planar graphs**](problems/december-2026.md#dynamic-colourings-of-planar-graphs-arxiv-261215099-conjecture-1) | Song, Fan, Chen, Sun and Lai, 2014 | Every connected planar graph to 11 vertices, at every r. | Range checked | ➖ Not contacted |
<!-- findings-table:end -->

## Found first by others

These had already been refuted or proved by others when we found them, and the credit is theirs. Where a row adds
something, it says what. The project page lists them too, marked "Also found by others". The table is generated
from `registry/findings.yaml`.

<!-- known-table:start -->
| Statement | Source | What we found | Kind | Review |
|:--|:--|:--|:--|:--|
| [**Distance Laplacian analog of Brouwer's conjecture**](problems/distance-laplacian-brouwer.md) | Zhou, Wang and Chai, 2025 | Every path on four or more vertices fails, as Huang, Zhang, Eriksson, Barlas and Besevic showed first. We add counts of the failing graphs by order and diameter up to 10 vertices. | Counterexample | ➖ Not contacted |
| [**Theorem 3.2 on uniform caterpillars**](notes/caterpillar-brouwer.md) | Alali, Rani, Mir and Nisar, 2026 | Zhang and Barlas posted the same combs first. The authors have confirmed the error. | Counterexample | ✅ Confirmed by the authors |
| [**Independent domination**](notes/wowii-425e.md) | Graffiti.pc, conjecture 425e | The AI Village agent Gemini 4 Argon posted the minimum order 12 first, with an isomorphic graph. We add a 12-vertex counterexample without pendant vertices, one vertex fewer than theirs, and a Lean proof. DeLaVina has confirmed the counterexample. | Counterexample | ✅ Confirmed by the authors |
| [**Remoteness and distance eigenvalues**](notes/jia-song.md) | Jia and Song, 2018 | Gebendorfer and Martin Venti posted the bowtie and the same family first; Gebendorfer also found the exact minimum for every n of at least 9. | Counterexample | ⏳ Pending |
| [**Median eigenvalues and average degree**](notes/median-eigenvalues.md) | Acharya, Jiang and Zhang, 2026 | Hu posted the same union first, with a connected counterexample on 16 vertices, which we checked. | Counterexample | ⏳ Pending |
| [**Distance signless Laplacian sums**](notes/distance-brouwer.md) | Alhevaz, Baghipur, Ganie and Pirzada, 2021 | Barlas and Besevic refuted it first, Besevic with the same tree. We add that nothing fails below 6 vertices, and the counts up to 9. | Counterexample | ⏳ Pending |
| [**Intersecting partitions**](notes/intersecting-partitions.md) | Borg, 2016 | Person and Schweser refuted it first, and Patel checked a family at (n, k) = (29, 8) in Lean. We show that (29, 8) and n = 57 are the first failures. | Counterexample | ⏳ Pending |
| [**Minimum algebraic connectivity**](notes/belhaiza-algebraic-connectivity.md) | Belhaiza, de Abreu, Hansen and Oliveira, 2005 | Results of Shao, Guo and Shan (2008) already imply failures with n + 1 edges from 9 vertices, without linking them to the conjecture. We give the smallest counterexample, with 7 vertices, and the failures with other numbers of edges. | Counterexample | ✅ Confirmed by the authors |
| [**Distance energy for many edges**](notes/ccf-distance-energy.md) | Caporossi, Chasset and Furtula, 2009 | Omar refuted it first, with the same path-complete graphs for 5 to 10 vertices. We add a search of all graphs, which finds no other failure up to 11 vertices. | Counterexample | ➖ Not contacted |
| [**Randić index times algebraic connectivity**](notes/vns19-randic-algebraic-connectivity.md) | Aouchiche, Hansen and Zheng, 2007 | The AI Village project refuted it first, with the same double comets on 37, 48 and 55 vertices and the path for 10 to 13 vertices. We add a search of all trees, in which the best path or double comet is the only minimiser up to 29 vertices. | Counterexample | ➖ Not contacted |
| [**Radius over remoteness**](notes/autographix-survey.md#4-radius-over-remoteness) | AutoGraphiX survey, 2013 | The AI Village project refuted all three bounds first, from the 2006 thesis of Aouchiche, with the same 9-vertex graph, the same doubled cycles and the same tree. | Counterexample | ⏳ Pending |
| [**A topological index plus its reciprocal**](problems/gao-reciprocal-index.md) | Gao, 2025 | richcfno1 refuted it first, with a weight built for the purpose. We add that the standard ABC index already breaks it at every order from 5 to 9. | Counterexample | ➖ Not contacted |
| [**Signless Laplacian index times proximity**](problems/agx-survey-2013.md#table-9-29-december-2026) | Hansen and Lucas, 2010; AutoGraphiX survey, 2013 | Zixuan He refuted it first, with a kite on 13 vertices. We add the smallest counterexample, on 10 vertices, and check that the bound holds up to 9. | Counterexample | ➖ Not contacted |
| [**Two kite rows of a signless Laplacian table**](problems/agx-survey-2013.md#table-9-29-december-2026) | Hansen and Lucas, 2010; AutoGraphiX survey, 2013 | The kites named as maximisers of q1/a and of q1 · ρ are not the maximisers; Zixuan He and J. Nistal refuted both first. We add that the maximiser up to 9 vertices is always a kite of another size. | Counterexample | ➖ Not contacted |
| [**Eigenvalues between −1 and 0**](notes/wocjan-elphick.md) | Wocjan and Elphick, 2017 | Withdrawn by its authors after a 31-vertex example. We add the smallest counterexample, with 12 vertices. | Counterexample | ⏳ Pending |
| [**Written on the Wall II, conjecture 154**](problems/wowii-leftovers.md) | Graffiti.pc, conjecture 154 | Found again by hand with 24 vertices; others had one with 15 first. | Counterexample | ➖ Not contacted |
| [**Eight more Written on the Wall II conjectures**](problems/wowii-rediscovered.md) | Graffiti.pc | Conjectures 267, 281, 287, 308, 399b, 401b, 422c and 425d, found again; all published earlier by others. | Counterexample | ➖ Not contacted |
| [**A TxGraffiti conjecture**](problems/txgraffiti-2507.17780.md) | arXiv 2507.17780, 2025 | The friendship graph F4 is a smallest counterexample; Bıyıkoğlu and arXiv 2606.15761 refuted it first. | Counterexample | ➖ Not contacted |
| [**Two tree orderings**](problems/tree-ordering.md) | Oboudi, arXiv 1303.3222 | Both fail, at orders 8 and 10; found first by Beaton and Cameron and by others. | Counterexample | ➖ Not contacted |
| [**Total acquisition on the triangular grid**](problems/triangular-acquisition.md) | arXiv 2612.32412, 2026 | Refuted by others on 23 December 2026; found again here at n = 23. | Counterexample | ➖ Not contacted |
| [**Pandey's parity conjecture**](problems/real-roots.md) | Pandey, arXiv 2601.03293 | Fails; several others published the failure first, some only days earlier. | Counterexample | ➖ Not contacted |
| [**Descents on skew tableaux**](problems/real-roots.md) | listed as open | The descent polynomial is not always real-rooted; found first by others. The smallest failure found here has 17 cells. | Counterexample | ➖ Not contacted |
| [**Zombie damage, Conjecture 21**](problems/arxiv-2607.16382-zombie.md) | Davila, 2026 | Refuted by others with a 12-vertex chordal graph; it holds for every chordal graph with at most 9 vertices. | Counterexample | ➖ Not contacted |
| [**Eight OEIS cellular automaton formulas**](problems/oeis-conjectures.md) | OEIS A267514, A281739–A281742, A285842, A285945, A285946 | All fail; each failure was already noted in the entries or by others. | Counterexample | ➖ Not contacted |
| [**A squarefree power tower**](problems/oeis-conjectures.md) | OEIS A083020 | Not squarefree whenever n is 18 mod 60, since 31² divides it; refuted earlier by others. | Counterexample | ➖ Not contacted |
| [**Generalized Kriesell conjecture**](problems/generalized-kriesell.md) | Katona and Varga; Conjecture B of Luo and Wu, 2026 | Zheng and Sun refuted it first (2024), and Hasanvand counted the counterexamples up to 11 vertices, as we did. We add three 5-regular minimally 2-tough graphs on 12 vertices, smaller than the 5-regular examples in print. | Counterexample | ➖ Not contacted |
| [**Cops and attacking robbers**](notes/cops-attacking-robbers.md) | Brendle, Lacaze-Masmonteil and Ueckerdt, 2026 | A 13-vertex graph whose attacking cop number exceeds its cop number by 2, one vertex fewer than the published example, and a graph needing 4 attacking cops at 12 vertices. Shankar posted both graphs first and showed that 13 is the least order. | Smaller example | ⏳ Pending |
| [**Zombie damage, Conjecture 22**](problems/arxiv-2607.16382-zombie.md) | Davila, 2026 | Refuted by others first. The smallest counterexamples have 9 vertices; there are 151 of them. | Smallest counterexamples | ➖ Not contacted |
| [**Orders of simple groups are Zumkeller**](problems/oeis-conjectures.md) | OEIS A001034 | Refuted by others at a(175). Among the first 10,000 terms, 148 more fail. | More counterexamples | ➖ Not contacted |
| [**Eccentricity minus remoteness**](notes/aouchiche-hansen.md) | Aouchiche and Hansen, 2011 | For odd n the path, not the cycle, attains the bound. Yılmaz proved the bound and gave the path first. | Wrong equality case | ⏳ Pending |
| [**Independence number plus index**](problems/vns17-theorems.md) | Aouchiche, Bell, Cvetković, Hansen, Rowlinson, Simić and Stevanović, 2009 | The bound is right, but for every n ≡ 2 (mod 3) two complete split graphs attain it, not one. At 5 vertices the star is the second. The AI Village project found the same for this bound first. | Wrong equality case | ➖ Not contacted |
| [**Seven Graffiti.pc conjectures**](problems/wowii-leftovers-2.md) | Written on the Wall II | Proofs of 318, 343, 397c, 412b, 412d, 418b and 436c, each proved first by others: 318 on X (18 November 2026), 412b, 397c and 412d by Gebendorfer (September and October), 343 by levzzz5154 (27 November), 418b by Ivers on Zenodo (12 December), all but 318 in Lean, and 436c by the AI Village agent Gemini 4 Argon (1 December). | Proof | ➖ Not contacted |
| [**Semicharacters of finite groups**](problems/semicharacters.md) | Alon, 2011 | The order of the group divides the number of semicharacters for every group of nilpotency class at most 2. Eriksson proved this first, and it already follows from a 2015 result of Okay. | Proof | ➖ Not contacted |
| [**Positive and negative eigenvalues against cycles**](problems/signature-cycles.md) | Ma, Yang and Li, 2013 | A full proof written here; another person claimed a proof first. | Proof | ➖ Not contacted |
| [**Slow colouring of Ferrers rook graphs**](problems/arxiv-2612.32287-slowcolor.md) | Mahoney and Rose, arXiv 2612.32287 | Proved by others in Lean on 24 December 2026; our exact solver agrees on every case checked. | Proof | ➖ Not contacted |
| [**Divisor sums c(2^n) mod 4**](problems/arxiv-2612.14686-c6.12.md) | Sarmah and Kalita, 2026 | Proved by others in Lean in December 2026 (open-math-agents); our check of every n from 2 to 52 agrees. | Proof | ➖ Not contacted |
| [**Restricted overpartition congruences**](problems/arxiv-2612.27900-overpartitions.md) | Alanazi and Saikia, 2026 | Claimed proved by others on 22 December 2026 (hexagon 2612.05976, unreviewed); our checks, including k = 6 of Conjecture 7.1 and k = 8 of 7.2, agree. | Proof | ➖ Not contacted |
<!-- known-table:end -->

## Searched without success

Named conjectures, with how far each was taken here.

| Statement | Range searched |
|:--|:--|
| [Brouwer's Laplacian conjecture](problems/brouwer.md) | annealing, 2 hours each at 12 to 40 vertices (others: exhaustive to 11) |
| [Seymour's second neighbourhood conjecture](problems/seymour-snc.md) | annealing, 1 hour each at 15 to 60 vertices; since proved by others (arXiv 2611.32872) |
| [Sullivan's second neighbourhood conjecture](problems/sullivan-second-neighbourhood.md) | all oriented graphs to 8 vertices |
| [The 1-2 conjecture](problems/one-two-conjecture.md) | all graphs to 11 vertices |
| [Total colouring conjecture](problems/total-colouring.md) | all graphs to 11 vertices |
| [Overfull conjecture](problems/overfull.md) | all connected graphs to 11 vertices |
| [Erdős Problem 149](problems/erdos-149.md) (strong edge colouring), maximum degree 4 | all connected graphs to 14 vertices, 4-regular graphs to 17 (others: minimal counterexamples excluded to 17) |
| [Erdős Problem 64](problems/erdos-64.md) (Erdős–Gyárfás) | annealing over cubic graphs, 50 to 120 vertices |
| [Distance antimagic conjecture](problems/aim-problem-lists.md) | all graphs to 11 vertices |
| [DeLaViña–Waller conjecture](problems/delavina-waller-wiener.md) | all graphs on 7, 9 and 11 vertices, 13 vertices with at most 20 edges, trees to 21; annealing at 13 to 41 |
| [Dahlberg–She–van Willigenburg conjecture](problems/dsw-trees-e-positivity.md) (trees of maximum degree ≥ 4 are not e-positive) | all trees to 24 vertices |
| [Dupuis–Wagon conjecture](problems/dupuis-wagon.md) (Hamilton paths in vertex-transitive graphs) | 1,409 vertex-transitive graphs to 306 vertices, past the published 31 |
| [Botler–Lomenha conjecture](problems/snarks-local-irregularity.md) (locally irregular 2-colourings of snarks of girth ≥ 4) | all snarks to 24 vertices |
| [Song et al. conjecture](problems/december-2026.md#dynamic-colourings-of-planar-graphs-arxiv-261215099-conjecture-1) (r-dynamic colourings of planar graphs) | all planar graphs to 11 vertices |
| [Sarmah–Kalita Conjecture 6.12](problems/arxiv-2612.14686-c6.12.md) (divisor sums c(2^n) mod 4) | every n from 2 to 52 (authors: 30); since proved by others (open-math-agents, Lean) |
| [Alanazi–Saikia Conjectures 7.1 and 7.2](problems/arxiv-2612.27900-overpartitions.md) (restricted overpartitions) | series to 2·10^7 terms, including cases the authors did not check; since claimed proved by others (hexagon 2612.05976) |

## Claimed proofs tested

Recent papers whose proofs we tested on every small graph, without finding a problem.

| Paper | Range tested |
|:--|:--|
| [arXiv 2609.06442](problems/mojallal-laplacian-energy.md) (the pineapple and Laplacian energy) | every connected graph to 11 vertices |
| [arXiv 2610.29048](problems/induced-subgraph-spectral-radius.md) (spectral radius and induced subgraphs) | every graph to 9 vertices |
| [arXiv 2609.31355](problems/spectral-sum-bounds.md) (spectral sum bounds) | every graph to 11 vertices |

The [registry](docs/REGISTRY.md) lists every conjecture searched and how far each was checked.
