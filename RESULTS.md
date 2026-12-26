# Results in detail

[Back to the front page](README.md)

"New" means that searches of arXiv, Zenodo, GitHub and the web on 24 or 25 December 2026 (dated in each registry entry) found nothing earlier. They can miss things. "Computer-assisted" means that part of the argument is a computation. **Nothing here has been peer reviewed.** Each counterexample is a computer-checked candidate: two independent programs agree on it, but an expert still needs to confirm that we read the conjecture as its authors meant it.

<p align="center"><img src="figures/wowii-425e.png" width="520" alt="A 12-vertex graph. A smallest independent dominating set of 5 vertices is filled in blue; the single vertex in fewest triangles and the single neighbour dominator are outlined."></p>
<p align="center"><b>Figure 1.</b> A smallest counterexample to conjecture 425e. It needs five vertices (blue) where the conjecture allows four.</p>

## 1. Independent domination (WOWII 425e)

For a connected graph $G$ let $i(G)$ be the independent domination number, $T_{\min}$ the set of vertices lying in the fewest triangles, and $D$ the set of vertices $v$ with $N[u] \subseteq N[v]$ for some $u \ne v$.

> **Conjecture** (Graffiti.pc, *Written on the Wall II*, no. 425e, 8 December 2010). If $G$ is connected with $n > 3$ vertices, then $i(G) \le 4\,|T_{\min}| + |E(G[D])|$.

**Theorem 1.** *The conjecture is false, and the gap is unbounded.* Take the complete tripartite graph $K_{m,m,m}$ and attach one pendant vertex. Then $i(G) = m$, while $|T_{\min}| = 1$ and $G[D]$ has no edges, so the bound is $4$. It fails for every $m \ge 5$.

**Theorem 2** (computer-assisted). *The smallest counterexamples have 12 vertices.* Two of them, in graph6 form, are `K_??ww[XJNNd` (27 edges) and `Ko?BBHe]JrNd` (29 edges). Both have $i(G) = 5 > 4$. Figure 1 shows the first.

$T_{\min}$ is read as a set because the statement writes $|T_{\min}(G)|$. If it meant the smallest triangle count instead, both examples would still be counterexamples. Proof, method and checks: [problems/wowii-425e.md](problems/wowii-425e.md).

## 2. Eigenvalues in the interval (-1, 0)

Wocjan and Elphick conjectured that at most $(n-1)/2$ adjacency eigenvalues lie strictly between $-1$ and $0$, and that $n^-(G) + n^-(\overline{G}) \le \tfrac{3}{2}(n-1)$. They withdrew both after finding a counterexample on 31 vertices. We add:

- **The smallest counterexample has 12 vertices** (computer-assisted): `KCOapYS^Txzr` has 6 such eigenvalues against a bound of 5.5, and negative counts summing to 17 against 16.5.
- **The trivial bounds are asymptotically best possible.** For every $\varepsilon > 0$ some graph has at least $(1-\varepsilon)n$ eigenvalues in $(-1,0)$, so no constant below 1 can replace $\tfrac12$. The same construction rules out any constant below 2 in the second bound.

Proof: [problems/inertia-interval.md](problems/inertia-interval.md).

## 3. Intersecting integer partitions

Two partitions of $n$ intersect if they share a part. Borg conjectured that the partitions containing a 1 form a largest intersecting family, both among all partitions of $n$ and among those with exactly $k$ parts. [arXiv 2610.01747](https://arxiv.org/abs/2610.01747) refuted both, with examples at $n = 57$ and at $(n,k) = (31,8)$. We add (computer-assisted):

- **Exactly $k$ parts.** Apart from the known exception $(8,3)$, the first failure is $(n,k) = (29,8)$: the largest intersecting family has 439 members, against 436.
- **Any number of parts.** The conjecture holds for every $n \le 56$. At $n = 57$ the maximum is exactly 527,254, against 526,823, so the published family is a largest one.

Proof and tables: [problems/intersecting-partitions.md](problems/intersecting-partitions.md).

## 4. A squarefreeness claim (OEIS A403966)

The entry, dated 22 December 2026, conjectured that $a(n)$ is squarefree for $n \ge 7$. It is not: $1709^2$ divides $a(1589)$, a number with 4,469 digits. We do not claim that 1589 is the smallest such $n$. Details: [problems/oeis-conjectures.md](problems/oeis-conjectures.md).

## 5. Machine-generated graph inequalities

AutoGraphForge published statements that had survived its own tests on 348,207 graphs. We refute 158 of them. Several overlap, and many fail for the same few reasons, so they amount to far fewer than 158 separate ideas. Tables, witnesses and caveats: [problems/autographforge.md](problems/autographforge.md).

## 6. Unimodal intervals in the poset of graphs

J. P. Smith ([arXiv 1806.01821](https://arxiv.org/abs/1806.01821), J. Combin. Theory Ser. A 2019) orders unlabelled graphs by induced containment, with connected graphs as a subposet,
and conjectured that every interval of either poset has a unimodal rank sequence (Conjecture 5.2).

Take a 6-cycle and join one new vertex to every other vertex of it. Counted up to isomorphism, its connected induced subgraphs on 1 to 7 vertices number
1, 1, 1, 3, **2**, 3, 1, so the interval from the one-vertex graph to it is not unimodal. No graph with 6 or fewer vertices fails, so this is the smallest counterexample.
For all graphs the smallest failures have 8 vertices (rank sequence 1, 2, 3, 6, **5**, 6, 2, 1). That half of the conjecture was already false by older results on partitions
(Stanton 1987; a 24-vertex graph is noted in [arXiv 2602.16355](https://arxiv.org/abs/2602.16355)), so the connected case is the new part.
Details and both checking programs: [problems/graph-poset-unimodal.md](problems/graph-poset-unimodal.md).

## 7. Remoteness and the second distance eigenvalue

H. Jia and H. Song (J. Inequal. Appl. 2018, Conjecture 3.8; listed as open in the 2023 survey [arXiv 2310.12777](https://arxiv.org/abs/2310.12777)) conjectured that $\rho + \partial_2 \ge \frac{n}{n-1} + \frac{n-1-\sqrt{(n-1)^2+8}}{2}$ for connected graphs other than $K_n$ and $K_n - e$, where $\rho$ is the remoteness and $\partial_2$ the second largest distance eigenvalue. The bowtie (5 vertices) fails by $\sqrt{41}/2 - 3/4 - \sqrt6 \approx 0.002$, and joining one vertex to two copies of $K_k$ fails for every $k \ge 2$, with the gap tending to $1/6$. The stated equality case does not match the printed bound ($K_n - e$ meets it, $K_n$ minus two disjoint edges is above it), so the authors may have meant a different bound; the counterexamples also break the obvious alternative. Details: [problems/jia-song-remoteness.md](problems/jia-song-remoteness.md).

## 8. A Brouwer-type theorem for caterpillars

A caterpillar is a tree that becomes a path, its spine, when the leaves are removed; it is uniform if every internal spine vertex has exactly $\ell$ leaves. Let $U_r(G)$ be the sum of the $r$ largest eigenvalues of the distance Laplacian $\mathrm{diag}(\mathrm{Tr}) - D$ and $W(G)$ the Wiener index.

> **Theorem 3.2** (A. S. Alali, K. Rani, S. A. Mir and J. Nisar, AIMS Math. 11(5) (2026), [doi:10.3934/math.2026625](https://doi.org/10.3934/math.2026625)). If $G$ is a uniform caterpillar of diameter at least six, then $U_r(G) \le W(G) + \binom{r+2}{3}$ for every $1 \le r \le n-1$.

The comb on 10 vertices (a path on five vertices with one leaf at each) is a uniform caterpillar of diameter 6 with $W = 125$, and $U_6 > 189.7 > 125 + \binom{8}{3} = 181$. Of 489 uniform caterpillars of diameter at least six (1 to 4 leaves per spine vertex, spines of up to 15 vertices, up to 4 leaves at each end), 16 fail, all with one leaf per spine vertex and a spine of 5 to 9 vertices. None fails with more leaves or a longer spine, which fits the "sufficiently large $n$" at the end of the proof. If $\ell = 0$ is allowed, every path on 7 to 25 vertices fails as well. Each failure is certified by rational intervals around the roots of the integer characteristic polynomial. Details: [notes/caterpillar-brouwer.md](notes/caterpillar-brouwer.md).

## 9. Brouwer-type bounds for distance Laplacians

Let $M_k(G)$ be the sum of the $k$ largest eigenvalues of the distance signless Laplacian $\mathrm{diag}(\mathrm{Tr}) + D$.

> **Conjecture** (A. Alhevaz, M. Baghipur, H. A. Ganie and S. Pirzada, Linear Multilinear Algebra 69 (2021), [doi:10.1080/03081087.2019.1679074](https://doi.org/10.1080/03081087.2019.1679074), as stated in Rev. Un. Mat. Argentina 69 (2026)). If $G$ is connected, of order $n$ and not a path, then $M_k(G) \le W(G) + \binom{k+2}{3}$ for $k = 2, \dots, n$.

A path on five vertices with a leaf added at its second-to-last vertex has $W = 32$ and $M_3 > 43.5 > 42$. Among connected graphs that are not paths, none fails on 5 or fewer vertices, 6 fail on 6 vertices (two of them trees), 16 on 7, 61 on 8 and 231 on 9. All have diameter at least 4, and all fail at a middle value of $k$.

The distance Laplacian version, $U_r(G) \le W(G) + \binom{r+2}{3}$, is attributed to Zhou, Wang and Chai (Comput. Appl. Math. 2025) by three later papers. As they state it, the path $P_4$ already fails: its spectrum is $0, 6, 7 \pm \sqrt5$, so $U_2 = 13 + \sqrt5 > 14$. We have not been able to read the 2025 paper, which may exclude such graphs, so that part is not counted as a result. Details: [notes/distance-brouwer.md](notes/distance-brouwer.md).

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
| [Overfull conjecture](problems/overfull.md) | all connected graphs to 10 vertices |
| [Erdős Problem 149](problems/erdos-149.md) (strong edge colouring), maximum degree 4 | all connected graphs to 13 vertices |
| [Erdős Problem 64](problems/erdos-64.md) (Erdős–Gyárfás) | annealing over cubic graphs, 50 to 120 vertices |
| [Distance antimagic conjecture](problems/aim-problem-lists.md) | all graphs to 11 vertices |
| [DeLaViña–Waller conjecture](problems/delavina-waller-wiener.md) | all graphs on 7, 9 and 11 vertices, 13 vertices with at most 20 edges, trees to 21; annealing at 13 to 17 |

Three recent claimed proofs were also tested on every small graph without finding a problem: arXiv [2609.06442](problems/mojallal-laplacian-energy.md) (to 9 vertices), [2610.29048](problems/induced-subgraph-spectral-radius.md) (to 8) and [2609.31355](problems/spectral-sum-bounds.md) (to 9). The [registry](docs/REGISTRY.md) lists every conjecture searched and how far each was checked.
