# Results in detail

[Back to the front page](README.md)

"New" means that searches of arXiv, Zenodo, GitHub and the web on 24 December 2026 found nothing earlier. They can miss things. "Computer-assisted" means that part of the argument is a computation. **Nothing here has been peer reviewed.** Each counterexample is a computer-checked candidate: two independent programs agree on it, but an expert still needs to confirm that we read the conjecture as its authors meant it.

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

## Also in this repository

*Proved here, not reviewed.* WOWII [318, 343](problems/wowii-leftovers.md) and [397c, 412b, 412d, 418b, 436c](problems/wowii-leftovers-2.md) (343 with computer assistance); [OEIS A072041, A394407, A256386](problems/oeis-conjectures.md); and one case of [Alon's semicharacter conjecture](problems/semicharacters.md) (arXiv 1112.6125), that a group's order divides its number of semicharacters, for groups of nilpotency class at most 2.

*Refuted here, but others were first.* WOWII [154](problems/wowii-leftovers.md) and [267, 281, 287, 308, 399b, 401b, 422c, 425d](problems/wowii-rediscovered.md); [Oboudi's two tree orderings](problems/tree-ordering.md) (arXiv 1303.3222); [triangular grid acquisition](problems/triangular-acquisition.md); [Pandey's parity conjecture and descents on skew tableaux](problems/real-roots.md); [eight OEIS automaton formulas](problems/oeis-conjectures.md).

*Searched without success.* The [registry](docs/REGISTRY.md) lists these conjectures and how far each was checked.
