<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/header-dark.png"><img src="figures/header-light.png" alt="Nontheorems. Finding counterexamples to published conjectures with AI" width="100%"></picture></p>

<p align="center">
<a href="#results"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-results-dark.png"><img src="figures/button-results-light.png" alt="Results" width="100"></picture></a>&nbsp;
<a href="#methods"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-methods-dark.png"><img src="figures/button-methods-light.png" alt="Methods" width="106"></picture></a>&nbsp;
<a href="RESULTS.md"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-proofs-dark.png"><img src="figures/button-proofs-light.png" alt="Proofs" width="92"></picture></a>&nbsp;
<a href="STATUS.md"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-log-dark.png"><img src="figures/button-log-light.png" alt="Full log" width="102"></picture></a>
</p>

<br>

Many published conjectures have only been checked on small cases, and one counterexample is enough to settle them. The hard part is knowing where to look.

Nontheorems is an open framework in which an AI model reads conjectures, tries to prove them, and uses the point where a proof fails to direct an exact computer search. Every counterexample is confirmed by separate code, and every outcome is recorded.

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/framework-dark.png"><img src="figures/framework-light.png" alt="The framework. Collect: 25,875 arXiv abstracts, of which 2,861 state a conjecture and 1,884 of those are not on public lists; kept if a finite example could refute it and it is still open. Prove: a chain of steps from claim to proof; where a step fails, ask what kind of object makes it fail. This gives the search the shape of a counterexample, and the search returns patterns in small cases. Estimate: expected failures grow with size, and the search should reach the size where they pass one. Search: every small case, growing families and guided descent, using SAT, integer programming, matching and annealing. Verify: two separate programs must agree exactly, then the literature is searched again. Record: refuted, proved, still open or already known." width="100%"></picture>

<sub>**The framework.** Each dot is ten abstracts. Proof, estimate and search run together, and each one steers the others. A candidate counts only after separate code confirms it.</sub>

## Results

| Conjecture | Source | What we found |
|:--|:--|:--|
| [**Independent domination**](RESULTS.md#1-independent-domination-wowii-425e) | Written on the Wall II, no. 425e | **False.** The smallest counterexample has 12 vertices, and the bound can fail by any amount. |
| [**Eigenvalues between −1 and 0**](RESULTS.md#2-eigenvalues-in-the-interval--1-0) | [arXiv 1709.04009](https://arxiv.org/abs/1709.04009), withdrawn by its authors | **Smallest counterexample,** with 12 vertices. The authors' had 31. |
| [**Intersecting partitions**](RESULTS.md#3-intersecting-integer-partitions) | [arXiv 1304.6563](https://arxiv.org/abs/1304.6563), [refuted by others](https://arxiv.org/abs/2610.01747) | **First failure** at 57, or at 29 with the number of parts fixed, apart from one known exception. |
| [**A squarefree sequence**](RESULTS.md#4-a-squarefreeness-claim-oeis-a403966) | [OEIS A403966](https://oeis.org/A403966) | **False.** 1709² divides term 1589. |
| [**Unimodal intervals of graphs**](RESULTS.md#6-unimodal-intervals-in-the-poset-of-graphs) | [arXiv 1806.01821](https://arxiv.org/abs/1806.01821), Conj. 5.2 | **False for connected graphs** at 7 vertices; smallest example for all graphs, 8 vertices. |
| [**Machine-generated inequalities**](RESULTS.md#5-machine-generated-graph-inequalities) | [arXiv 2609.03478](https://arxiv.org/abs/2609.03478) | **158 refuted,** many for the same few reasons. |

We found no earlier source for these findings. The first is the most significant and the last two are minor. Another 22 failures we found turned out to be published already, and [we credit them to others](RESULTS.md#also-in-this-repository).

### Check the results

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

## Methods

### Collect

A text filter goes through arXiv abstracts and keeps those whose authors state a conjecture of their own. Papers that large public projects already cover are removed. Lists of open problems and the OEIS add more candidates.

A conjecture is worth attacking if it passes three tests:

- **It can fail.** A single finite object would refute it, and a computer can check that object.
- **It is lightly tested.** The published evidence stops at small sizes, or covers only special cases.
- **It is still open.** We search papers, the web and public code for earlier proofs and refutations.

### Prove

The model writes out a proof and looks for the first step that cannot be justified. That step often rests on a property that not every object has. Asking which objects lack it gives a description of a possible counterexample, often as a whole family with a size that can grow.

If no step fails, the conjecture is proved. If the search finds nothing, its small cases show which properties always hold, and the proof is tried again with those.

### Estimate

Some conjectures hold for small sizes only because failures are rare. We treat each case as a random trial with a small chance of failing and add up those chances.

- **The total keeps growing.** A counterexample is likely to exist, and the total suggests how far to search.
- **The total levels off.** A long search is unlikely to help, so the effort goes into a proof.

This is a guide and not evidence. It only decides where the computing time goes.

### Search

The tool depends on the kind of object and on what a negative answer should mean.

| Tool | How we use it | If nothing is found |
|:--|:--|:--|
| Exhaustive generation | Build every object up to a given size, once each | No counterexample up to that size |
| SAT solving | Describe a counterexample as a logical formula and ask for a solution | No counterexample of that size, if the solver is right |
| Integer programming | Compute hard quantities exactly on promising objects | Only those objects are cleared |
| Matching certificates | Pair objects off to prove that nothing larger exists | A proof for that size |
| Algebraic construction | Build large structured families from the failed proof step | Only that family is cleared |
| Simulated annealing | Change an object step by step to bring it closer to failure | Nothing is proved |

New search code is first tested on cases with known answers, or against a slower and simpler program.

### Verify

1. **Separate code.** A second program, which shares no code with the search, rebuilds the object and checks every condition in the conjecture.
2. **Exact arithmetic.** Integers and fractions replace floating point wherever possible. Where they cannot, we state the margin of error.
3. **The exact statement.** We reread the original wording. If a definition can be read in two ways, we check both.
4. **The literature again.** We search once more before calling anything new.

### Record

Every conjecture ends as refuted, proved, still open or already known. Those still open are listed with the range we checked, so nobody has to repeat it. The [full log](STATUS.md) has all of them.

## Limitations

None of this has been peer reviewed. "No earlier source" means that our searches on 24 December 2026 found none, and searches can miss things. The results listed here came from runs using Claude; the framework itself does not depend on a particular model.
