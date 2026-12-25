<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/header-dark.png"><img src="figures/header-light.png" alt="Nontheorems. Finding counterexamples to published conjectures with AI" width="100%"></picture></p>

<p align="center">
<a href="#results"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-results-dark.png"><img src="figures/button-results-light.png" alt="Results" width="100"></picture></a>&nbsp;
<a href="#methods"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-methods-dark.png"><img src="figures/button-methods-light.png" alt="Methods" width="106"></picture></a>&nbsp;
<a href="RESULTS.md"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-proofs-dark.png"><img src="figures/button-proofs-light.png" alt="Proofs" width="92"></picture></a>&nbsp;
<a href="STATUS.md"><picture><source media="(prefers-color-scheme: dark)" srcset="figures/button-log-dark.png"><img src="figures/button-log-light.png" alt="Full log" width="102"></picture></a>
</p>

<br>

Many published conjectures have only been checked on small cases, and one counterexample is enough to settle them. The hard part is knowing where to look.

Nontheorems is an open framework in which an AI model reads conjectures, tries to prove them, and uses the point where a proof fails to aim an exact computer search. What comes out is a set of candidates for expert review: counterexamples that two independent programs agree on, and search ranges that rule out small ones, each recorded with the evidence needed to check it.

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/framework-dark.png"><img src="figures/framework-light.png" alt="The framework. Collect: 25,875 arXiv abstracts, of which 2,861 state a conjecture and 1,884 of those are not on public lists; kept if a finite example could refute it and it is still open. Prove: a chain of steps from claim to proof; where a step fails, ask what kind of object makes it fail. This gives the search the shape of a counterexample, and the search returns patterns in small cases. Estimate: expected failures grow with size, and the search should reach the size where they pass one. Search: every small case, growing families and guided descent, using SAT, integer programming, matching and annealing. Verify: two separate programs must agree exactly, then the literature is searched again. Record: refuted, proved, still open or already known." width="100%"></picture>

<sub>**The framework.** Each dot is ten abstracts. Proof, estimate and search run together, and each one steers the others. A candidate counts only after separate code confirms it.</sub>

## Results

<!-- results-table:start -->
| Conjecture | Source | What we found |
|:--|:--|:--|
| [**Independent domination**](RESULTS.md#1-independent-domination-wowii-425e) | Written on the Wall II, no. 425e | **False.** The smallest counterexample has 12 vertices, and the bound can fail by any amount. |
| [**Unimodal intervals of graphs**](RESULTS.md#6-unimodal-intervals-in-the-poset-of-graphs) | [arXiv 1806.01821](https://arxiv.org/abs/1806.01821), Conj. 5.2 | **False for connected graphs** at 7 vertices; smallest example for all graphs, 8 vertices. |
| [**Eigenvalues between −1 and 0**](RESULTS.md#2-eigenvalues-in-the-interval--1-0) | [arXiv 1709.04009](https://arxiv.org/abs/1709.04009), withdrawn by its authors | **Smallest counterexample,** with 12 vertices. The authors' had 31. |
| [**Intersecting partitions**](RESULTS.md#3-intersecting-integer-partitions) | [arXiv 1304.6563](https://arxiv.org/abs/1304.6563), [refuted by others](https://arxiv.org/abs/2610.01747) | **First failure** at 57, or at 29 with the number of parts fixed, apart from one known exception. |
| [**A squarefree sequence**](RESULTS.md#4-a-squarefreeness-claim-oeis-a403966) | [OEIS A403966](https://oeis.org/A403966) | **False.** 1709² divides term 1589. |
| [**Machine-generated inequalities**](RESULTS.md#5-machine-generated-graph-inequalities) | [arXiv 2609.03478](https://arxiv.org/abs/2609.03478) | **158 refuted,** many for the same few reasons. |
<!-- results-table:end -->

Each counterexample passes an independent computer check; none has yet been reviewed by experts, who may read a statement differently. We found no earlier source for these. The first two are the most significant and the last two are minor. Another 22 failures we found had already been published, and [we credit them](RESULTS.md#also-in-this-repository). Conjectures that survived our searches are listed in the [registry](docs/REGISTRY.md) with the range checked.

To rerun every check (about a minute), see [VERIFY.md](VERIFY.md) for what each one proves:

```bash
pip install -r requirements.txt && python -m nontheorems verify --ci
```

## Methods

| Stage | What happens | Output |
|:--|:--|:--|
| **Collect** | Harvest stated conjectures from arXiv full texts, problem lists and the OEIS; drop those that large public projects already cover | A ranked reading list |
| **Triage** | Keep a conjecture if one finite object could refute it, the published evidence stops at small sizes, and searches of papers and code find it still open | Targets, with a prior-work record |
| **Prove** | Write out a proof and find the first step that cannot be justified; ask which objects break it | The shape of a counterexample, often a growing family |
| **Estimate** | Treat each case as a trial with a small chance of failure and add up the chances | How far to search, or a reason to stop and prove instead |
| **Search** | Exhaustive generation, SAT, integer programming, algebraic families, annealing | A candidate, or a range with no counterexample |
| **Verify** | A second program with no shared code rebuilds the object and checks every condition in exact arithmetic; reread the original wording; search the literature again | A confirmed candidate |
| **Record** | Every target ends as refuted, proved, open with its checked range, or already known | A registry entry |

Proof, estimate and search run together and steer each other: a failed search shows which properties always hold in small cases, and the proof is tried again with them. A negative search result means only what its tool allows: exhaustive generation and SAT clear every object up to a size, a construction clears only its family, and annealing proves nothing. New search code is first tested on cases with known answers or against a slower, simpler program.

## Use the framework

The method is written as [playbooks](playbooks/README.md) that a person or an AI agent can follow ([agent instructions](AGENTS.md)). The Python package handles the bookkeeping and the common searches:

```bash
pip install -e .                                   # or the Docker image / dev container
python -m nontheorems scan --category math.CO --max 200 --out scans/co.jsonl   # harvest conjectures from full texts
python -m nontheorems rank scans/co.jsonl           # reading list by triage score
python -m nontheorems priorwork "<phrase>"          # arXiv, OEIS, GitHub, and a manual checklist
python -m nontheorems graphcheck "gamma <= n/2" --orders 3-10 --connected   # every graph in range
python -m nontheorems graphcheck "..." --optimise 30 --connected           # optimise the violation beyond that
python -m nontheorems new <id> --title "..." --ref <source> --statement "..."
python -m nontheorems validate | verify --ci | tables
```

| Path | Contents |
|:--|:--|
| [`registry/`](registry) | One entry per conjecture: statement, source, status, range checked, prior work, verify steps |
| [`nontheorems/`](nontheorems) | Command line; graph search over nauty, SAT encoding, invariant library, squarefree scans, annealing |
| [`playbooks/`](playbooks), [`problems/`](problems) | The stages, and notes for each conjecture |
| [`src/`](src), [`verify/`](verify) | Search programs, and the independent checks |
| [`benchmark/`](benchmark) | Known-false conjectures for measuring a system |

To add a conjecture, a counterexample or a tool, see [CONTRIBUTING.md](CONTRIBUTING.md). [Related work](docs/related-work.md) covers the projects we learned from, among them [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures), the [Erdős problems database](https://github.com/teorth/erdosproblems) and [OpenEvolve](https://github.com/codelion/openevolve).

## Scope

The framework finds and checks candidates; it does not replace expert review, and a misread statement would defeat every computer check. "No earlier source" means that our searches, dated in each entry, found none. The results above came from runs using Claude, but the framework does not depend on a particular model. Code is under [Apache-2.0](LICENSE); text, figures and data under [CC BY 4.0](LICENSE-docs). Please also cite the original source of each conjecture.
