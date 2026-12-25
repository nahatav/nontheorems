<div align="center">

# Nontheorems

**Counterexamples to published conjectures, found with AI**

[Results in detail](RESULTS.md) · [Problem notes](problems/) · [Everything we tried](STATUS.md) · [Check it yourself](#check-it-yourself)

</div>

Many conjectures in papers have only been checked on small cases, and one counterexample is enough to settle them. We use an AI system (Claude) to read conjectures in combinatorics, graph theory and number theory, work out where they might fail, and search for the example that breaks them.

## Results

| Conjecture | What we found | |
|---|---|---|
| **Independent domination in graphs**<br>*Written on the Wall II*, no. 425e, listed as open since 2010 | **False.** The smallest counterexample has 12 vertices, and the bound can fail by any amount | [Proof](RESULTS.md#1-independent-domination-wowii-425e) |
| **Graph eigenvalues between −1 and 0**<br>[arXiv 1709.04009](https://arxiv.org/abs/1709.04009), withdrawn by its authors | **Smallest counterexample:** 12 vertices, where theirs had 31. No better constant can save the bound | [Proof](RESULTS.md#2-eigenvalues-in-the-interval--1-0) |
| **Intersecting integer partitions**<br>[arXiv 1304.6563](https://arxiv.org/abs/1304.6563), [refuted by others](https://arxiv.org/abs/2610.01747) | **Where it first fails:** at 57, or at 29 if the number of parts is fixed (apart from one known exception) | [Details](RESULTS.md#3-intersecting-integer-partitions) |
| **A sequence claimed to be squarefree**<br>[OEIS A403966](https://oeis.org/A403966), December 2026 | **False.** 1709² divides term 1589 | [Details](RESULTS.md#4-a-squarefreeness-claim-oeis-a403966) |
| **Machine-generated graph inequalities**<br>[arXiv 2609.03478](https://arxiv.org/abs/2609.03478) | **158 refuted,** each with a stored graph. Many fail for the same reasons | [Details](RESULTS.md#5-machine-generated-graph-inequalities) |

The first result is the main one, and the last two are minor. We found no earlier source for these findings, but none has been peer reviewed.

## Framework

<p align="center"><img src="figures/method.png" width="100%" alt="The four steps, shown on conjecture 425e. 1, Read: take the exact statement and look for earlier proofs and refutations. 2, Try to prove it: the proof breaks on a complete tripartite graph with one extra vertex, where the bound stays at 4 and the left side grows. 3, Search: a SAT solver excludes 6 to 11 vertices and a counterexample is found at 12. 4, Check: separate code confirms that the graph needs five vertices where four are allowed."></p>
<p align="center"><em>The four steps, shown on conjecture 425e.</em></p>

The second step matters most: the place where a proof gets stuck usually shows what a counterexample must look like. When it does not, we search with exhaustive generation (nauty), SAT solving (CaDiCaL), integer programming or annealing. Every outcome is written down, including the conjectures that held and the ones that others had already settled.

So far we have collected 25,875 arXiv abstracts. In 2,861 of them the authors state a conjecture of their own, and 1,884 of those are on neither of the two large public lists we compared with. We are working through these, along with *Written on the Wall II* and the OEIS.

## Check it yourself

```bash
python verify/check_425e.py 'K_??ww[XJNNd' 'Ko?BBHe]JrNd'              # result 1, two 12-vertex graphs
python verify/check_inertia_small.py 'KCOapYS^Txzr'                    # result 2, the 12-vertex graph (needs sympy)
python verify/check_partition_family.py results/partitions_29_8.json   # result 3, the family at 29 (needs sympy)
python verify/check_a403966.py                                         # result 4
```

That nothing smaller than 12 vertices works for result 1 is a separate computation in `src/wowii425e/`. It relies on the SAT solver's "unsatisfiable" answers, for which we did not check proof certificates.

<sub>Work in progress, 24 December 2026. The code, searches and proofs were produced with Claude and should be read with that in mind.</sub>
