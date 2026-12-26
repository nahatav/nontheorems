# Results in detail

[Back to the front page](README.md)

Each result below has a note written as a short paper, with the statement, the counterexample, a proof and a script
that checks it, and a problem page with the full record of what was searched. "New" means that searches of arXiv,
Zenodo, GitHub and the web on 24 or 25 December 2026, dated in each registry entry, found nothing earlier; they can
miss things. Nothing here has been peer reviewed. Each counterexample has been confirmed by two independent programs,
but an expert still needs to confirm that we read each conjecture as its authors meant it.

<p align="center"><img src="docs/figures/wowii-425e.png" width="520" alt="A 12-vertex graph. A smallest independent dominating set of 5 vertices is filled in blue; the single vertex in fewest triangles and the single neighbour dominator are outlined."></p>
<p align="center"><sub>Figure 1. A smallest counterexample to conjecture 425e. It needs five vertices (blue) where the conjecture allows four.</sub></p>

## 1. Independent domination (Written on the Wall II, 425e)

The Graffiti.pc conjecture 425e states that a connected graph on $`n > 3`$ vertices has
$`i(G) \le 4\,\lvert T_{\min}\rvert + \lvert E(G[D])\rvert`$, where $`i`$ is the independent domination number,
$`T_{\min}`$ the set of vertices in the fewest triangles and $`D`$ the set of vertices whose closed neighbourhood
contains another's. The smallest counterexamples have 12 vertices; two of them are `K_??ww[XJNNd` and
`Ko?BBHe]JrNd`, both with $`i(G) = 5`$ against a bound of 4. The complete tripartite graph $`K_{m,m,m}`$ with a pendant
vertex has $`i = m`$ and bound 4, so the excess is unbounded. If $`T_{\min}`$ meant the smallest triangle count rather
than the set, both examples would still be counterexamples. The values are also proved in Lean 4.
[Note](notes/wowii-425e.md) · [search record](problems/wowii-425e.md)

## 2. Remoteness and the second distance eigenvalue

Jia and Song (J. Inequal. Appl. 2018, Conjecture 3.8) conjectured a lower bound for $`\rho + \partial_2`$, the
remoteness plus the second largest distance eigenvalue. The bowtie on 5 vertices violates it by
$`\sqrt{41}/2 - 3/4 - \sqrt6 \approx 0.0021`$, and joining one vertex to two copies of $`K_k`$ violates it for every
$`k \ge 2`$, by an amount tending to $`1/6`$. The stated equality case does not match the printed bound.
[Note](notes/jia-song.md) · [search record](problems/jia-song-remoteness.md)

## 3. A Brouwer-type theorem for uniform caterpillars

Theorem 3.2 of Alali, Rani, Mir and Nisar (AIMS Math. 2026) bounds $`U_r(G)`$, the sum of the $`r`$ largest distance
Laplacian eigenvalues of a uniform caterpillar of diameter at least six, by $`W(G) + \binom{r+2}{3}`$. The comb on 10
vertices has $`U_6 > 187 > 181`$, with an exact proof from its characteristic polynomial. Of 489 uniform caterpillars
checked, 16 fail, all with one leaf per spine vertex and a spine of 5 to 9 vertices, which fits the "sufficiently
large $`n`$" at the end of the published proof. If $`\ell = 0`$ is allowed, every path on 7 to 25 vertices fails too.
[Note](notes/caterpillar-brouwer.md) · [search record](problems/distance-laplacian-brouwer.md)

## 4. Brouwer-type bounds for the distance signless Laplacian

Alhevaz, Baghipur, Ganie and Pirzada (Linear Multilinear Algebra 2021) conjectured that $`M_k(G) \le W(G) + \binom{k+2}{3}`$
for connected graphs other than paths, where $`M_k`$ sums the $`k`$ largest distance signless Laplacian eigenvalues.
A tree on 6 vertices has $`M_3 > 42.5 > 42`$. Among connected graphs that are not paths, none fails on 5 or fewer
vertices, and 6, 16, 61 and 231 fail on 6, 7, 8 and 9 vertices, all at a middle value of $`k`$. The distance Laplacian
version attributed to Zhou, Wang and Chai (2025) fails for $`P_4`$ as later papers quote it; we have not read the
original, so that part is not counted.
[Note](notes/distance-brouwer.md) · [search record](problems/distance-laplacian-brouwer.md)

## 5. Unimodal intervals in the poset of graphs

Smith (J. Combin. Theory Ser. A 2019, Conjecture 5.2) conjectured that every interval in the poset of graphs ordered
by induced containment, and in its subposet of connected graphs, has a unimodal rank sequence. Below $`K_4`$ with one
triangle's edges subdivided, the connected interval has rank sequence 1, 1, 1, 3, 2, 3, 1, and no smaller connected
graph fails. For all graphs the smallest failures have 8 vertices, with rank sequence 1, 2, 3, 6, 5, 6, 2, 1; that
half was already false by older results, so the connected case is the new part. The counts are also proved in Lean 4.
[Note](notes/smith-poset.md) · [search record](problems/graph-poset-unimodal.md)

## 6. Eigenvalues in the interval (−1, 0)

Wocjan and Elphick conjectured that at most $`(n-1)/2`$ adjacency eigenvalues lie in $`(-1, 0)`$, and that
$`n^-(G) + n^-(\overline{G}) \le \tfrac32(n-1)`$, and withdrew both after finding a counterexample on 31 vertices. The
smallest counterexample has 12 vertices: `KCOapYS^Txzr` has 6 such eigenvalues against 5.5, and negative counts summing
to 17 against 16.5. The trivial bounds are also asymptotically best possible: for every $`\varepsilon > 0`$ some graph
has at least $`(1-\varepsilon)n`$ eigenvalues in $`(-1, 0)`$, and the same construction rules out any constant below 2
in the second bound.
[Note](notes/wocjan-elphick.md) · [search record](problems/inertia-interval.md)

## 7. Intersecting integer partitions

Borg conjectured that the partitions containing a 1 form a largest intersecting family, among all partitions of $`n`$
and among those with exactly $`k`$ parts; Person and Schweser refuted both. The first failures are at
$`(n, k) = (29, 8)`$, apart from the known exception $`(8, 3)`$, where the largest family has 439 members against 436,
and at $`n = 57`$ with any number of parts, where the maximum is exactly 527,254 against 526,823.
[Note](notes/intersecting-partitions.md) · [search record](problems/intersecting-partitions.md)

## 8. A squarefree sequence (OEIS A403966)

The entry conjectured that $`a(n)`$ is squarefree for $`n \ge 7`$. It is not: $`1709^2`$ divides $`a(1589)`$, a number
with 4,469 digits. We do not claim that 1589 is the smallest such $`n`$; squares of primes up to 65,500 were ruled out
below it.
[Note](notes/oeis-a403966.md) · [search record](problems/oeis-conjectures.md)

## 9. Machine-generated graph inequalities

AutoGraphForge published statements that had survived its own tests on 348,207 graphs. We refute 158 of them. Many
overlap or fail for the same few reasons, so they amount to far fewer than 158 separate ideas.
[Note](notes/autographforge.md) · [search record](problems/autographforge.md)

## Also in this repository

*Proved here, not reviewed.* WOWII [318, 343](problems/wowii-leftovers.md) and [397c, 412b, 412d, 418b, 436c](problems/wowii-leftovers-2.md) (343 with computer assistance); [OEIS A072041, A394407, A256386](problems/oeis-conjectures.md); and one case of [Alon's semicharacter conjecture](problems/semicharacters.md) (arXiv 1112.6125), that a group's order divides its number of semicharacters, for groups of nilpotency class at most 2.

*Equality cases stated wrongly* (the inequality itself holds in every case checked). Aouchiche and Hansen's bound on average eccentricity minus remoteness: for odd $n$ the unique extremal graph is the path, not the cycle ([notes](problems/agx-ecc-remoteness.md)). Their Conjecture 5.3 on distance Laplacian eigenvalues: at 5 vertices a spider ties the path, which was claimed to be the only maximiser ([notes](problems/aouchiche-hansen-distance-laplacian.md)). A theorem of Lin, Das and Wu (Discrete Appl. Math. 2016, Theorem 3.2) on remoteness plus the least distance eigenvalue: the star $K_{1,n-1}$ meets the bound for every $n \ge 3$, although $K_n$ is claimed to be the only extremal graph ([notes](problems/lin-das-wu-remoteness.md)).

*Refuted here, but others were first.* WOWII [154](problems/wowii-leftovers.md) and [267, 281, 287, 308, 399b, 401b, 422c, 425d](problems/wowii-rediscovered.md); [Oboudi's two tree orderings](problems/tree-ordering.md) (arXiv 1303.3222); [triangular grid acquisition](problems/triangular-acquisition.md); [Pandey's parity conjecture and descents on skew tableaux](problems/real-roots.md); [eight OEIS automaton formulas](problems/oeis-conjectures.md); [OEIS A083020 and A001034](problems/oeis-conjectures.md) (for A001034 we add 148 later failures); [Davila's two zombie-damage conjectures](problems/arxiv-2607.16382-zombie.md) (arXiv 2607.16382, Conjectures 21 and 22; for 22 we add that the smallest counterexamples have 9 vertices).

*Searched without success.* Named conjectures, with how far each was taken here:

| Conjecture | Range searched |
|:--|:--|
| [Brouwer's Laplacian conjecture](problems/brouwer.md) | annealing, 2 hours each at 12 to 40 vertices (others: exhaustive to 11) |
| [Seymour's second neighbourhood conjecture](problems/seymour-snc.md) | annealing, 1 hour each at 15 to 60 vertices |
| [Sullivan's second neighbourhood conjecture](problems/sullivan-second-neighbourhood.md) | all oriented graphs to 8 vertices |
| [The 1-2 conjecture](problems/one-two-conjecture.md) | all graphs to 11 vertices |
| [Total colouring conjecture](problems/total-colouring.md) | all graphs to 10 vertices |
| [Overfull conjecture](problems/overfull.md) | all connected graphs to 11 vertices |
| [Erdős Problem 149](problems/erdos-149.md) (strong edge colouring), maximum degree 4 | all connected graphs to 13 vertices |
| [Erdős Problem 64](problems/erdos-64.md) (Erdős–Gyárfás) | annealing over cubic graphs, 50 to 120 vertices |
| [Distance antimagic conjecture](problems/aim-problem-lists.md) | all graphs to 11 vertices |
| [DeLaViña–Waller conjecture](problems/delavina-waller-wiener.md) | all graphs on 7, 9 and 11 vertices, 13 vertices with at most 20 edges, trees to 21; annealing at 13 to 17 |
| [Dahlberg–She–van Willigenburg conjecture](problems/dsw-trees-e-positivity.md) (trees of maximum degree ≥ 4 are not e-positive) | all trees to 23 vertices |
| [Dupuis–Wagon conjecture](problems/dupuis-wagon.md) (Hamilton paths in vertex-transitive graphs) | 1,409 vertex-transitive graphs to 306 vertices, past the published 31 |
| [Botler–Lomenha conjecture](problems/december-2026.md) (locally irregular 2-colourings of snarks of girth ≥ 4) | all snarks to 24 vertices |
| [Song et al. conjecture](problems/december-2026.md) (r-dynamic colourings of planar graphs) | all planar graphs to 11 vertices |
| [Sarmah–Kalita Conjecture 6.12](problems/arxiv-2612.14686-c6.12.md) (divisor sums c(2^n) mod 4) | every n from 2 to 52 (authors: 30) |
| [Alanazi–Saikia Conjectures 7.1 and 7.2](problems/arxiv-2612.27900-overpartitions.md) (restricted overpartitions) | series to 2·10^7 terms, including cases the authors did not check |

*Open questions answered or improved.* Cops and attacking robbers ([arXiv 2612.35905](problems/december-2026.md), Question 7.2): a 13-vertex graph with c = 2 and cc = 4, one vertex fewer than the published example, and the least order of a graph with attacking cop number 4 is 12. The r-good primes of [arXiv 2612.35186](problems/arxiv-2612.35186-rgood.md): every prime from 61 to 397 is r-good for r = 2 to 5, each proved by a certificate (the authors list primes to 59).

Three recent claimed proofs were also tested on every small graph without finding a problem: arXiv [2609.06442](problems/mojallal-laplacian-energy.md) (to 9 vertices), [2610.29048](problems/induced-subgraph-spectral-radius.md) (to 9) and [2609.31355](problems/spectral-sum-bounds.md) (to 9). The [registry](docs/REGISTRY.md) lists every conjecture searched and how far each was checked.
