# Nontheorems

**Counterexamples to published conjectures**

**Abstract.** A conjecture in a paper has often been checked only on small cases, and one counterexample is enough to settle it. We look for such
counterexamples in combinatorics, graph theory and number theory, by computer search and by hand. This page gives the new results; the conjectures
that survived, and those that others had already settled, are in the [status table](STATUS.md). The searching, programming and proofs were done
with an AI system (Claude), and nothing here has been peer reviewed.

*24 December 2026, work in progress.*

<p align="center"><img src="figures/wowii-425e.png" width="520" alt="A 12-vertex graph. A smallest independent dominating set of 5 vertices is filled in blue; the single vertex in fewest triangles and the single neighbour dominator are outlined."></p>
<p align="center"><b>Figure 1.</b> A smallest counterexample to conjecture 425e of <em>Written on the Wall II</em>.<br>It needs five vertices (blue) where the conjecture allows four.</p>

## Results

"New" means that searches of arXiv, Zenodo, GitHub and the web on 24 December 2026 found nothing earlier. They can miss things.
Section 1 is the main result. Sections 2 and 3 add to refutations by other people, and 4 and 5 are minor.

### 1. Independent domination (WOWII 425e)

For a connected graph $G$ let $i(G)$ be the independent domination number, $T_{\min}$ the set of vertices lying in the fewest triangles, and
$D$ the set of vertices $v$ with $N[u] \subseteq N[v]$ for some $u \ne v$.

> **Conjecture** (Graffiti.pc, *Written on the Wall II*, no. 425e, 8 December 2010). If $G$ is connected with $n > 3$ vertices, then
> $i(G) \le 4\,|T_{\min}| + |E(G[D])|$.

**Theorem 1.** *The conjecture is false, and the gap is unbounded.* Take the complete tripartite graph $K_{m,m,m}$ and attach one pendant vertex.
Then $i(G) = m$, while $|T_{\min}| = 1$ and $G[D]$ has no edges, so the bound is $4$. It fails for every $m \ge 5$.

**Theorem 2** (computer-assisted). *The smallest counterexamples have 12 vertices.* Two of them, in graph6 form, are `K_??ww[XJNNd` (27 edges) and
`Ko?BBHe]JrNd` (29 edges). Both have $i(G) = 5 > 4$. Figure 1 shows the first.

$T_{\min}$ is read as a set because the statement writes $|T_{\min}(G)|$. If it meant the smallest triangle count instead, both examples would still
be counterexamples. Proof, method and checks: [problems/wowii-425e.md](problems/wowii-425e.md).

### 2. Eigenvalues in the interval (-1, 0)

Wocjan and Elphick conjectured that at most $(n-1)/2$ adjacency eigenvalues lie strictly between $-1$ and $0$, and that
$n^-(G) + n^-(\overline{G}) \le \tfrac{3}{2}(n-1)$. They withdrew both after finding a counterexample on 31 vertices. We add:

- **The smallest counterexample has 12 vertices** (computer-assisted): `KCOapYS^Txzr` has 6 such eigenvalues against a bound of 5.5, and negative counts summing to 17 against 16.5.
- **The trivial bounds are asymptotically best possible.** For every $\varepsilon > 0$ some graph has at least $(1-\varepsilon)n$ eigenvalues in $(-1,0)$,
  so no constant below 1 can replace $\tfrac12$. The same construction rules out any constant below 2 in the second bound.

Proof: [problems/inertia-interval.md](problems/inertia-interval.md).

### 3. Intersecting integer partitions

Two partitions of $n$ intersect if they share a part. Borg conjectured that the partitions containing a 1 form a largest intersecting family, both among all partitions of $n$
and among those with exactly $k$ parts. [arXiv 2610.01747](https://arxiv.org/abs/2610.01747) refuted both, with examples at $n = 57$ and at $(n,k) = (31,8)$. We add (computer-assisted):

- **Exactly $k$ parts.** Apart from the known exception $(8,3)$, the first failure is $(n,k) = (29,8)$: the largest intersecting family has 439 members, against 436.
- **Any number of parts.** The conjecture holds for every $n \le 56$. At $n = 57$ the maximum is exactly 527,254, against 526,823, so the published family is a largest one.

Proof and tables: [problems/intersecting-partitions.md](problems/intersecting-partitions.md).

### 4. A squarefreeness claim (OEIS A403966)

The entry, dated 22 December 2026, conjectured that $a(n)$ is squarefree for $n \ge 7$. It is not: $1709^2$ divides $a(1589)$, a number with 4,469 digits.
We do not claim that 1589 is the smallest such $n$. Details: [problems/oeis-conjectures.md](problems/oeis-conjectures.md).

### 5. Machine-generated graph inequalities

AutoGraphForge published statements that had survived its own tests on 348,207 graphs. We refute 158 of them. Several overlap, and many fail for the same few reasons,
so they amount to far fewer than 158 separate ideas. Tables, witnesses and caveats: [problems/autographforge.md](problems/autographforge.md).

## Also in this repository

*Proved here, not reviewed.* WOWII [318, 343](problems/wowii-leftovers.md) and [397c, 412b, 412d, 418b, 436c](problems/wowii-leftovers-2.md) (343 with computer assistance);
[OEIS A072041, A394407, A256386](problems/oeis-conjectures.md); and one case of [Alon's semicharacter conjecture](problems/semicharacters.md) (arXiv 1112.6125),
that a group's order divides its number of semicharacters, for groups of nilpotency class at most 2.

*Refuted here, but others were first.* WOWII [154](problems/wowii-leftovers.md) and [267, 281, 287, 308, 399b, 401b, 422c, 425d](problems/wowii-rediscovered.md);
[Oboudi's two tree orderings](problems/tree-ordering.md) (arXiv 1303.3222); [triangular grid acquisition](problems/triangular-acquisition.md);
[Pandey's parity conjecture and descents on skew tableaux](problems/real-roots.md); [eight OEIS automaton formulas](problems/oeis-conjectures.md).

*Searched without success.* The [status table](STATUS.md) lists these conjectures and how far each was checked.

## How the search works

Conjectures come from *Written on the Wall II*, the OEIS and arXiv. From 25,875 arXiv abstracts we kept 2,861 whose authors state a conjecture of their own, and
set aside the ones two large public projects already cover, which left 1,884 to read. For each one we take the exact statement from the paper and look for earlier proofs and refutations.

Then we try to prove it. Where the proof gets stuck usually shows what a counterexample must look like, and Theorem 1 came from there. If that gives nothing we search:
all small graphs with nauty, SAT with CaDiCaL, integer programming, or annealing. Whatever a search finds is checked again by a separately written program.

## Checking the results

Python 3 is enough, plus `sympy` for the second and third lines.

```bash
python verify/check_425e.py 'K_??ww[XJNNd' 'Ko?BBHe]JrNd'              # Theorem 2, both graphs
python verify/check_inertia_small.py 'KCOapYS^Txzr'                    # Section 2, the 12-vertex graph
python verify/check_partition_family.py results/partitions_29_8.json   # Section 3, the family of 439
python verify/check_a403966.py                                         # Section 4
```

That no graph on fewer than 12 vertices refutes 425e is a separate computation (`src/wowii425e/`, needs CaDiCaL). It rests on the solver's
"unsatisfiable" answers, for which we did not check proof certificates. The counterexamples do not depend on it.

Each problem has a note in [problems/](problems/); search programs are in [src/](src/), checkers in [verify/](verify/), stored examples in [results/](results/).
