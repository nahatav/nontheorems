<div align="center">

# Nontheorems

A framework that uses AI to find counterexamples to published conjectures

[Results and proofs](RESULTS.md) · [Everything tried](STATUS.md) · [Problem notes](problems/) · [Project page](docs/index.html)

<img src="figures/framework.svg" width="100%" alt="The framework. Collect: 25,875 arXiv abstracts, 2,861 that state a new conjecture, 1,884 on neither of two large public lists, plus open problem lists and the OEIS. Filter: can it fail on a finite example, how well was it tested, is it still open. Attack: prove, estimate and search, each feeding the others. Verify: independent code, exact arithmetic, the literature again. Record every outcome: refuted, proved, still standing or already known.">

</div>

## Abstract

Many published conjectures were only ever checked on small cases, and a single counterexample settles one. The hard part is choosing where to look. Our framework has an AI system (Claude) read conjectures at scale, discard the ones already settled, and attack the rest from three sides at once: a proof attempt, an estimate of how likely failure is, and a computer search. Every counterexample is checked by separately written code, and every outcome is recorded, including failures.

## How each step pays off

**Filter.** Many conjectures that look open are already settled. Even with this step, 22 of the failures we found turned out to be published already. They are listed as rediscoveries, not results.

**Prove.** A bound on independent domination in graphs, listed as open since 2010, fell to a failed proof. The step that broke pointed straight at an infinite family of counterexamples.

**Estimate.** A sequence was claimed to be squarefree. A probability estimate said such claims should eventually fail, and a targeted search then found the square factor 1709².

**Search.** For intersecting integer partitions, matching certificates proved the conjecture for every size up to 56, which makes 57 exactly the first failure.

## Results

| Conjecture | What we found | |
|---|---|---|
| **Independent domination in graphs**<br>*Written on the Wall II*, no. 425e, listed as open since 2010 | **False.** The smallest counterexample has 12 vertices, and the bound can fail by any amount | [Proof](RESULTS.md#1-independent-domination-wowii-425e) |
| **Graph eigenvalues between −1 and 0**<br>[arXiv 1709.04009](https://arxiv.org/abs/1709.04009), withdrawn by its authors | **Smallest counterexample:** 12 vertices, where theirs had 31. No better constant can save the conjecture | [Proof](RESULTS.md#2-eigenvalues-in-the-interval--1-0) |
| **Intersecting integer partitions**<br>[arXiv 1304.6563](https://arxiv.org/abs/1304.6563), [refuted by others](https://arxiv.org/abs/2610.01747) | **Where it first fails:** at 57, or at 29 if the number of parts is fixed (apart from one known exception) | [Details](RESULTS.md#3-intersecting-integer-partitions) |
| **A sequence claimed to be squarefree**<br>[OEIS A403966](https://oeis.org/A403966), December 2026 | **False.** 1709² divides term 1589 | [Details](RESULTS.md#4-a-squarefreeness-claim-oeis-a403966) |
| **Machine-generated graph inequalities**<br>[arXiv 2609.03478](https://arxiv.org/abs/2609.03478) | **158 refuted,** each with a stored graph. Many fail for the same reasons | [Details](RESULTS.md#5-machine-generated-graph-inequalities) |

The first result is the main one, and the last two are minor. We found no earlier source for these findings, but none has been peer reviewed.

## Check it yourself

```bash
python verify/check_425e.py 'K_??ww[XJNNd' 'Ko?BBHe]JrNd'              # result 1, two 12-vertex graphs
python verify/check_inertia_small.py 'KCOapYS^Txzr'                    # result 2, the 12-vertex graph (needs sympy)
python verify/check_partition_family.py results/partitions_29_8.json   # result 3, the family at 29 (needs sympy)
python verify/check_a403966.py                                         # result 4
```

That nothing smaller than 12 vertices works for result 1 is a separate computation in `src/wowii425e/`. It relies on the SAT solver's "unsatisfiable" answers, for which we did not check proof certificates.

<sub>Work in progress, 24 December 2026. The code, searches and proofs were produced with Claude and should be read with that in mind.</sub>
