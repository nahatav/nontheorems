<div align="center">

# Counterexamples to Published Conjectures

**An AI-driven framework for finding, checking and recording conjectures that fail**

[Framework](#framework) &nbsp;•&nbsp; [Main results](#main-results) &nbsp;•&nbsp; [Other results](#other-results) &nbsp;•&nbsp; [Reproduce](#reproducing-the-results) &nbsp;•&nbsp; [Problem notes](problems/)

<img src="figures/framework.png" width="860" alt="The framework in six steps. Collect conjectures from papers, problem lists and the OEIS. Screen them for earlier proofs or refutations. Think: try a proof and see where it breaks. Search with exhaustive generation, exact solvers, constructions and guided search, with near misses feeding back into step 3. Verify with separate code. Record the outcome as a counterexample, a proof, a conjecture that survived, or a rediscovery.">

<em><b>Figure 1.</b> The framework. An AI system (Claude) works through every step, and each conjecture ends in one of four recorded outcomes.</em>

</div>

## Abstract

Mathematicians often publish conjectures: statements they believe are true but have not proved. A single counterexample is enough to show that one is false.
This project looks for those counterexamples. An AI system reads papers and problem lists, picks conjectures that can be tested on finite examples, and combines computer search with
mathematical reasoning to find cases where they fail. Each counterexample is written out explicitly and checked by separate code, so that anyone can verify it.
We also record the conjectures that survived, the ones that turned out to be true, and the ones others had already settled.

*Research in progress, last updated 24 December 2026. Not peer reviewed.*

## Framework

| Step | What happens | Why |
|---|---|---|
| **1. Collect** | We harvested 25,875 arXiv abstracts and kept 2,861 whose authors state a conjecture of their own. The open list *Written on the Wall II* and the OEIS are further sources. | Most conjectures sit in papers that few people revisit |
| **2. Screen** | We read the exact statement and search papers, the web and GitHub for earlier proofs *and* refutations. | Avoids redoing settled problems; 1,884 papers were left after removing those on two large public lists |
| **3. Think** | We try to prove the conjecture. The step that fails says what a counterexample must look like. | Often points to an infinite family that small searches would miss |
| **4. Search** | Exhaustive generation (nauty), SAT solving (CaDiCaL), integer programming, explicit constructions, or guided search. | Different conjectures break in different ways |
| **5. Verify** | A hit is only a candidate until separately written code confirms it. Then the literature is searched again. | Catches bugs and claims made by others in the meantime |
| **6. Record** | Every outcome is kept, including failures and rediscoveries, with the exact range searched. | "No counterexample up to $N$" is never reported as a proof |

### One conjecture, start to finish

<table><tr><td width="50%" valign="top">

**Collect and screen.** Conjecture 425e of *Written on the Wall II* bounds the independent domination number of a graph. It was listed as open since 2010, and we found no earlier refutation.

**Think.** The bound stays at 4 if a single vertex lies in the fewest triangles and the vertices that dominate a neighbour have no edges between them. A complete tripartite graph with one pendant vertex does exactly that, while its independent domination number grows without limit. The conjecture is false.

**Search.** How small can a counterexample be? A SAT solver ruled out everything up to 11 vertices and we found two examples on 12.

**Verify and record.** A separate checker confirms both graphs. [Full note](problems/wowii-425e.md)

</td><td width="50%" align="center">

<img src="figures/wowii-425e.png" width="420" alt="A 12-vertex graph. A smallest independent dominating set of 5 vertices is filled in blue; the single vertex in fewest triangles and the single neighbour dominator are outlined.">

<em><b>Figure 2.</b> One of the smallest counterexamples. It needs five vertices (blue) where the conjecture allows at most four.</em>

</td></tr></table>

## Main results

"New" below means that no earlier refutation was found in GitHub, Zenodo, arXiv and web searches made on 24 December 2026. It is not a guarantee of priority.

| Result | New? | Significance |
|---|---|---|
| 1. WOWII 425e (Graffiti.pc, 2010) | Yes | Main result |
| 2. Eigenvalues in $(-1,0)$, arXiv 1709.04009 | These additions, yes. The refutation itself is the authors' | Moderate |
| 3. Borg's star conjectures, arXiv 1304.6563 | These additions, yes. The refutation itself is [others'](https://arxiv.org/abs/2610.01747) | Low to moderate |
| 4. OEIS A403966 | Yes | Low |
| 5. AutoGraphForge statements, arXiv 2609.03478 | Yes, with [caveats](problems/autographforge.md) | Low |

### 1. Independent domination (WOWII 425e)

For a connected graph $G$ let $i(G)$ be the independent domination number, $T_{\min}$ the set of vertices lying in the fewest triangles, and
$D$ the set of vertices $v$ with $N[u] \subseteq N[v]$ for some $u \ne v$.

> **Conjecture** (Graffiti.pc, *Written on the Wall II*, no. 425e, 8 December 2010). If $G$ is connected with $n > 3$ vertices, then
> $i(G) \le 4\,|T_{\min}| + |E(G[D])|$.

**Theorem 1.** *The conjecture is false, and the gap is unbounded.* Take the complete tripartite graph $K_{m,m,m}$ and attach one pendant vertex.
Then $i(G) = m$, while $|T_{\min}| = 1$ and $G[D]$ has no edges, so the bound is $4$. It fails for every $m \ge 5$.

**Theorem 2** (computer-assisted). *The smallest counterexamples have 12 vertices.* Two of them, in graph6 form, are `K_??ww[XJNNd` (27 edges) and
`Ko?BBHe]JrNd` (29 edges). Both have $i(G) = 5 > 4$. The first is drawn in Figure 2.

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

The entry, dated 22 December 2026, conjectured that $a(n)$ is squarefree for $n \ge 7$. **It is not: $1709^2$ divides $a(1589)$**, a number with 4,469 digits.
We do not claim that 1589 is the smallest such $n$. Details: [problems/oeis-conjectures.md](problems/oeis-conjectures.md).

### 5. Machine-generated graph inequalities

AutoGraphForge published statements that had survived its own tests on 348,207 graphs. We refute 158 of them. Several overlap, and many fail for the same few reasons,
so they amount to far fewer than 158 separate ideas. Tables and witnesses: [problems/autographforge.md](problems/autographforge.md).

## Other results

**Conjectures that appear to be true.** Short proofs, reviewed by nobody else.

| Statement | Notes |
|---|---|
| WOWII 397c, 412b, 412d, 418b, 436c | Hand proofs; 436c uses a published bound. [Notes](problems/wowii-leftovers-2.md) |
| WOWII 318, 343 | Hand proof and computer-assisted proof. [Notes](problems/wowii-leftovers.md) |
| A group's order divides its number of semicharacters (arXiv 1112.6125), for groups of nilpotency class at most 2 | Hand proof of this case only; the full conjecture is open. [Notes](problems/semicharacters.md) |
| OEIS A072041, A394407, A256386 | [Notes](problems/oeis-conjectures.md) |

**Rediscoveries.** We found these failures independently and then learned that others had published them first. They are not claimed as ours.

| Statement | Notes |
|---|---|
| WOWII 154, 267, 281, 287, 308, 399b, 401b, 422c, 425d | [154](problems/wowii-leftovers.md), [the rest](problems/wowii-rediscovered.md) |
| Oboudi's two ordering conjectures for trees, arXiv 1303.3222 | [Notes](problems/tree-ordering.md) |
| Triangular grid acquisition; Pandey's parity conjecture; descents on skew tableaux | [Notes](problems/triangular-acquisition.md), [notes](problems/real-roots.md) |
| Eight OEIS cellular automaton formulas | [Notes](problems/oeis-conjectures.md) |

**Searches without a counterexample** are listed with their exact ranges in [STATUS.md](STATUS.md).

## Reproducing the results

Python 3 is enough for the main results; `check_inertia_small.py` and `check_partition_family.py` also need `sympy`.

```bash
python verify/check_425e.py 'K_??ww[XJNNd' 'Ko?BBHe]JrNd'   # Theorem 2, the two graphs
python verify/check_inertia_small.py 'KCOapYS^Txzr'         # Result 2, the 12-vertex graph
python verify/check_partition_family.py results/partitions_29_8.json   # Result 3, the family of 439
python verify/check_a403966.py                              # Result 4
```

The proof that nothing smaller than 12 vertices works for 425e uses `src/wowii425e/` with `cadical` installed. Exhaustive graph searches need `nauty` and `g++`.

## Limitations

- Nothing here has been peer reviewed or submitted anywhere.
- The code, searches and proofs were produced with an AI system (Claude) and should be checked with that in mind.
- The minimality claim in Theorem 2 relies on the solver's "unsatisfiable" answers; no proof certificates were checked. The counterexamples themselves do not depend on it.
- Novelty rests on literature searches, which can miss things.

## Repository

| Path | Contents |
|---|---|
| [problems/](problems/) | One note per problem: exact statement, sources, prior work, method, result |
| [src/](src/) | Search programs |
| [verify/](verify/) | Independent checkers |
| [results/](results/) | Stored witnesses and run summaries |
| [figures/](figures/) | Figures and the scripts that draw them |
| [STATUS.md](STATUS.md) | Full results table, search ranges, next steps |
| [logs/timer.md](logs/timer.md) | Work log |
