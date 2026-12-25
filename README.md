<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/header-dark.png"><img src="figures/header-light.png" alt="Nontheorems. Finding counterexamples to published conjectures with AI" width="100%"></picture></p>

<p align="center">
<a href="#results"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-results-dark.png"><img src="figures/button-results-light.png" alt="Results" width="100"></picture></a>&nbsp;
<a href="#methods"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-methods-dark.png"><img src="figures/button-methods-light.png" alt="Methods" width="106"></picture></a>&nbsp;
<a href="RESULTS.md"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-proofs-dark.png"><img src="figures/button-proofs-light.png" alt="Proofs" width="92"></picture></a>&nbsp;
<a href="STATUS.md"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-log-dark.png"><img src="figures/button-log-light.png" alt="Full log" width="102"></picture></a>
</p>

<br>

Many published conjectures have only been checked on small cases, and one counterexample is enough to settle them. The hard part is knowing where to look. Nontheorems is a framework in which an AI system, Claude, reads conjectures, tries to prove them, and uses the point where a proof fails to direct an exact computer search.

It has disproved a graph theory conjecture listed as open since 2010, found the smallest counterexamples to two others, and refuted 158 machine-generated statements.

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/framework-dark.png"><img src="figures/framework-light.png" alt="The framework. Collect: a field of dots stands for 25,875 arXiv abstracts, of which 2,861 state a conjecture and 1,884 of those are not on public lists. An arrow leads to three linked parts. Prove: a claimed bound breaks on a family of graphs. Estimate: a curve of expected failures, with a failure found at the prime 1709. Search: graphs on 6 to 12 vertices, with a counterexample at 12. The proof tells the search where it breaks, the search returns small cases, and the estimate says how far to look. Verify: the 12-vertex counterexample, which needs 5 vertices where 4 are allowed." width="100%"></picture>

<sub>**The framework.** *Collect:* each dot is ten abstracts. *Prove, Estimate, Search:* three attacks that inform one another. *Verify:* nothing counts until separate code confirms it. The examples are our own: conjecture 425e under Prove, Search and Verify, and sequence A403966 under Estimate.</sub>

## Results

| Conjecture | Source | What we found |
|:--|:--|:--|
| [**Independent domination**](RESULTS.md#1-independent-domination-wowii-425e) | Written on the Wall II, no. 425e | **False.** The smallest counterexample has 12 vertices, and the bound can fail by any amount. |
| [**Eigenvalues between −1 and 0**](RESULTS.md#2-eigenvalues-in-the-interval--1-0) | [arXiv 1709.04009](https://arxiv.org/abs/1709.04009), withdrawn by its authors | **Smallest counterexample,** with 12 vertices. The authors' had 31. |
| [**Intersecting partitions**](RESULTS.md#3-intersecting-integer-partitions) | [arXiv 1304.6563](https://arxiv.org/abs/1304.6563), [refuted by others](https://arxiv.org/abs/2610.01747) | **First failure** at 57, or at 29 with the number of parts fixed, apart from one known exception. |
| [**A squarefree sequence**](RESULTS.md#4-a-squarefreeness-claim-oeis-a403966) | [OEIS A403966](https://oeis.org/A403966) | **False.** 1709² divides term 1589. |
| [**Machine-generated inequalities**](RESULTS.md#5-machine-generated-graph-inequalities) | [arXiv 2609.03478](https://arxiv.org/abs/2609.03478) | **158 refuted,** many for the same few reasons. |

We found no earlier source for these findings. The first is the most significant and the last two are minor.

## Methods

### Collect

We gathered 25,875 arXiv abstracts and used a text filter to keep the 2,861 whose authors state a conjecture of their own. Removing papers already covered by two large public projects leaves 1,884. We also draw on *Written on the Wall II*, a long list of computer-generated graph conjectures, and on the OEIS.

We search papers, the web and GitHub code for earlier proofs and refutations, before starting and again before calling anything new. This matters: 22 of the failures we found turned out to be published already, and we credit them to others.

### Prove

Where a proof looks possible, Claude tries to write one. If it works, the conjecture is settled. If it does not, the step that fails often describes what a counterexample must look like.

For conjecture 425e, the bound depends on how many vertices lie in the fewest triangles. Attaching one extra vertex to a complete tripartite graph brings that number down to one, so the bound stays at 4 while the other side grows without limit.

### Estimate

Some conjectures hold for small numbers only because failures are rare. We estimate how many failures chance alone would produce, which shows whether a search is worth running and how far it must go.

For sequence A403966, the expected number of square factors grows without limit, though very slowly. A search over primes up to 65,500 found one, 1709².

### Search

We choose the tool by the shape of the problem.

| Tool | What it does | Example |
|:--|:--|:--|
| Exhaustive generation | Checks every case up to a given size | All connected graphs up to 11 vertices, for four conjectures |
| SAT solving | Shows that no counterexample of a given size exists | Conjecture 425e, 6 to 11 vertices |
| Matching certificates | Prove that a family is as large as possible | Integer partitions, every size up to 56 |
| Integer programming | Computes hard graph quantities exactly | Machine-generated inequalities, 12 to 48 vertices |
| Algebraic construction | Builds infinite families of counterexamples | Eigenvalue conjectures, from finite geometry |
| Simulated annealing | Explores sizes too large to exhaust | Sum-Balaban index, up to 60 vertices |

### Verify

A hit is only a candidate until separately written code confirms it, using exact arithmetic wherever we can. We then search the literature again. Every outcome is recorded, including conjectures that held, with the exact range we checked.

## Check the results

```bash
# 1. Independent domination: both 12-vertex counterexamples
python verify/check_425e.py 'K_??ww[XJNNd' 'Ko?BBHe]JrNd'

# 2. Eigenvalues: the 12-vertex counterexample (needs sympy)
python verify/check_inertia_small.py 'KCOapYS^Txzr'

# 3. Partitions: the family at 29 (needs sympy)
python verify/check_partition_family.py results/partitions_29_8.json

# 4. The squarefree sequence
python verify/check_a403966.py
```

The claim that no smaller counterexample to 425e exists is a separate computation in [`src/wowii425e`](src/wowii425e). It relies on a SAT solver, and we did not check proof certificates for its answers.

## Limitations

None of this has been peer reviewed. "No earlier source" means that our searches on 24 December 2026 found none, and searches can miss things. The code, proofs and text were produced with Claude.
