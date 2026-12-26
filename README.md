<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/title-dark.png"><img src="docs/figures/title-light.png" alt="Nontheorems. Searching for counterexamples to conjectures with AI" width="100%"></picture></p>

<p align="center">
<a href="#results-so-far"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-results-dark.png"><img src="docs/figures/button-results-light.png" alt="Results" width="100"></picture></a>&nbsp;
<a href="notes/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-notes-dark.png"><img src="docs/figures/button-notes-light.png" alt="Notes" width="86"></picture></a>&nbsp;
<a href="#methods"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-methods-dark.png"><img src="docs/figures/button-methods-light.png" alt="Methods" width="106"></picture></a>&nbsp;
<a href="RESULTS.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-proofs-dark.png"><img src="docs/figures/button-proofs-light.png" alt="Details" width="96"></picture></a>&nbsp;
<a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-changes-dark.png"><img src="docs/figures/button-changes-light.png" alt="Changelog" width="116"></picture></a>
</p>

<br>

Nontheorems is an open framework for finding counterexamples to published conjectures, many of which have only been checked on small cases. An AI model reads a conjecture, attempts a proof, and turns the step where the proof breaks into an exact computer search. The counterexamples reported here have been verified by computer and are awaiting review by specialists in each area.

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/framework-v2-dark.png"><img src="docs/figures/framework-v2-light.png" alt="The framework. Collect: 25,875 arXiv abstracts, of which 2,861 state a conjecture and 1,884 of those are not on public lists; prior work is searched first, and a conjecture is kept if a finite example could refute it and it is still open. Prove: a chain of steps from claim to proof; where a step fails, ask what kind of object makes it fail. Its properties describe a possible counterexample, and the search returns patterns in small cases. Estimate: expected failures grow with size, and the search should reach the size where they pass one. Search: every small case, growing families and guided descent, using SAT, integer programming, exact solvers and annealing. Verify: the search program and a separate program must agree exactly, then Lean and minimality proofs, then the literature is searched again. Record: refuted (certificate page), proved (proof written), still open (range stated) or already known (source credited)." width="100%"></picture>

<sub>**The framework.** Each dot is ten abstracts. Proof, estimate and search run together, and each one steers the others. A candidate counts only after separate code confirms it.</sub>

## Results so far

<!-- results-table:start -->
| Statement | Source | What we found | Checked by |
|:--|:--|:--|:--|
| [**Independent domination**](notes/wowii-425e.md) | Written on the Wall II, no. 425e | Counterexample with 12 vertices, the smallest possible; the bound can fail by any amount. | Lean kernel; SAT for minimality |
| [**Remoteness and distance eigenvalues**](notes/jia-song.md) | [Jia and Song 2018](https://doi.org/10.1186/s13660-018-1663-5), Conj. 3.8 | Fails from 5 vertices (two triangles sharing a vertex) and for an infinite family; the stated equality case does not fit the bound. | Exact arithmetic; exhaustive search to 10 vertices |
| [**A theorem on caterpillar trees**](notes/caterpillar-brouwer.md) | [Alali, Rani, Mir and Nisar 2026](https://doi.org/10.3934/math.2026625), Thm. 3.2 | A published theorem that fails: the 10-vertex comb has diameter 6 and breaks the bound, as do longer combs up to diameter 10. | Exact root intervals; every uniform caterpillar to 15 spine vertices |
| [**Distance signless Laplacian sums**](notes/distance-brouwer.md) | [Alhevaz, Baghipur, Ganie and Pirzada 2021](https://doi.org/10.1080/03081087.2019.1679074) | Fails from 6 vertices, for trees too: six graphs at 6 vertices, 231 at 9. | Exact root intervals; exhaustive search to 9 vertices |
| [**Unimodal intervals of graphs**](notes/smith-poset.md) | [arXiv 1806.01821](https://arxiv.org/abs/1806.01821), Conj. 5.2 | Counterexample for connected graphs at 7 vertices; for all graphs, the smallest has 8. | Lean kernel (connected case); nauty and a second program |
| [**Eigenvalues between −1 and 0**](notes/wocjan-elphick.md) | [arXiv 1709.04009](https://arxiv.org/abs/1709.04009), withdrawn by its authors | Smaller counterexample, with 12 vertices, the smallest possible (the authors' had 31). | Exact rational inertia; factored characteristic polynomial |
| [**Intersecting partitions**](notes/intersecting-partitions.md) | [arXiv 1304.6563](https://arxiv.org/abs/1304.6563), [refuted by others](https://arxiv.org/abs/2610.01747) | Smallest failure at 57, or at 29 with the number of parts fixed, apart from one known exception. | Two separate exact programs |
| [**A squarefree sequence**](notes/oeis-a403966.md) | [OEIS A403966](https://oeis.org/A403966) | 1709² divides term 1589, so the term is not squarefree. | Exact integer arithmetic, two methods |
| [**Machine-generated inequalities**](notes/autographforge.md) | [arXiv 2609.03478](https://arxiv.org/abs/2609.03478) | 158 fail, many for the same few reasons. | Certified bounds; two exact solvers |
<!-- results-table:end -->

Each result has a [note](notes/README.md) written as a short paper: the statement as published, the counterexample, a
proof that can be checked by hand wherever the result allows one, and a script that rechecks it in seconds. Two of them
(independent domination and unimodal intervals) are also proved by the Lean kernel ([`verify/lean/`](verify/lean)). We found no earlier source for any finding in the
table. Another 26 failures had already been published, and [we credit them](RESULTS.md#refuted-first-by-others).
Conjectures that survived are kept with the range searched, among them Brouwer's conjecture, Seymour's second
neighbourhood conjecture, the 1-2 conjecture and the DeLaViña–Waller conjecture
([named searches](RESULTS.md#searched-without-success); every entry is in the [registry](docs/REGISTRY.md)).

```bash
pip install -r requirements.txt && python -m nontheorems verify --ci     # every fast check, about a minute
```

What each check does, and what it does not cover, is in [docs/verify.md](docs/verify.md).

## Other findings

Results that are not counterexamples, in the same form as the table above. As far as we know each is new; like the
rest, they are computer-checked and not yet reviewed. More detail is in [RESULTS.md](RESULTS.md#other-findings).

<!-- findings-table:start -->
| Statement | Source | What we found | Kind |
|:--|:--|:--|:--|
| [**Cops and attacking robbers**](problems/december-2026.md) | Brendle, Lacaze-Masmonteil and Ueckerdt, 2026 | A 13-vertex graph whose attacking cop number exceeds its cop number by 2, one vertex fewer than the published example. A graph needing 4 attacking cops first appears at 12 vertices. | Smaller example |
| [**Laplacian spectral radius bounds**](problems/laplacian-radius-bounds.md) | Brankov, Hansen and Stevanović, 2006 | 21 bounds already refuted with 12 or more vertices first fail at 10, the smallest possible. | Smallest counterexamples |
| [**Zombie damage, Conjecture 22**](problems/arxiv-2607.16382-zombie.md) | Davila, 2026 | Refuted by others first. The smallest counterexamples have 9 vertices; there are 151 of them. | Smallest counterexamples |
| [**Orders of simple groups are Zumkeller**](problems/oeis-conjectures.md) | OEIS A001034 | Refuted by others at a(175). Among the first 10,000 terms, 148 more fail. | More counterexamples |
| [**Eccentricity minus remoteness**](problems/agx-ecc-remoteness.md) | Aouchiche and Hansen, 2011 | The bound holds, but for odd n the extremal graph is the path, not the cycle. | Wrong equality case |
| [**Distance Laplacian eigenvalues, Conjecture 5.3**](problems/aouchiche-hansen-distance-laplacian.md) | Aouchiche and Hansen, 2013 | At 5 vertices a spider ties the path, which was claimed to be the only maximiser. | Wrong equality case |
| [**Remoteness and the least distance eigenvalue**](problems/lin-das-wu-remoteness.md) | Lin, Das and Wu, 2016 | The bound holds, but the star also attains it; the complete graph was said to be the only case. | Wrong equality case |
| [**Graffiti.pc conjectures**](problems/wowii-leftovers-2.md) | Written on the Wall II | Proofs of 318, 343, 397c, 412b, 412d, 418b and 436c; 343 with computer help. | Proof |
| [**Three OEIS conjectures**](problems/oeis-conjectures.md) | OEIS A072041, A394407, A256386 | A proof of each. | Proof |
| [**Semicharacters of finite groups**](problems/semicharacters.md) | Alon, 2011 | The order of the group divides the number of semicharacters for every group of nilpotency class at most 2. | Proof |
| [**r-good primes for coloured partitions**](problems/arxiv-2612.35186-rgood.md) | arXiv 2612.35186, 2026 | Every prime from 61 to 397 is r-good for r = 2 to 5, each with a certificate. The authors' list stops at 59. | Proof |
| [**Hamilton paths in vertex-transitive graphs**](problems/dupuis-wagon.md) | Dupuis and Wagon, 2015 | No counterexample among 1,409 graphs up to 306 vertices. The published check stopped at 31. | Range checked |
| [**Trees with a vertex of degree 4 are not e-positive**](problems/dsw-trees-e-positivity.md) | Dahlberg, She and van Willigenburg, 2020 | Every tree to 23 vertices. The published check stopped at 12. | Range checked |
| [**Locally irregular colourings of snarks**](problems/december-2026.md) | Botler and Lomenha, 2026 | Every snark of girth at least 4 to 24 vertices. The published check stopped at 20. | Range checked |
| [**Divisor sums c(2^n) mod 4**](problems/arxiv-2612.14686-c6.12.md) | Sarmah and Kalita, 2026 | Holds for every n from 2 to 52. The published check stopped at 30. | Range checked |
| [**Restricted overpartition congruences**](problems/arxiv-2612.27900-overpartitions.md) | Alanazi and Saikia, 2026 | Holds in every case checked, including k = 6 of Conjecture 7.1 and k = 8 of 7.2, which the authors did not check. | Range checked |
| [**r-dynamic colourings of planar graphs**](problems/december-2026.md) | Song, Fan, Chen, Sun and Lai, 2014 | Every connected planar graph to 11 vertices, at every r. | Range checked |
<!-- findings-table:end -->

## Methods

| Stage | What happens | Output |
|:--|:--|:--|
| **Collect** | Harvest conjectures from arXiv full texts, new OEIS entries and problem lists, including finite claims stated in passing | A ranked reading list |
| **Triage** | Search papers, code and other refutation projects before any computing; keep a target if one finite object could refute it and the published checks stop early | Targets, with a dated prior-work record |
| **Prove** | Write out a proof and find the first step that cannot be justified; ask which objects break it | The shape of a counterexample, often a growing family |
| **Estimate** | Treat each case as a trial with a small chance of failure and add up the chances | How far to search, or a reason to stop and prove instead |
| **Search** | Exhaustive generation with nauty, SAT, integer programming, exact game and dynamic-programming solvers, algebraic families, annealing | A candidate, or a range with no counterexample |
| **Verify** | Rebuild the object with separate code in exact arithmetic, reread the original wording, search the literature again; before outreach, recheck from a fresh clone with new code; for finite claims, a Lean certificate; for "smallest", a certificate that nothing smaller exists | A checked candidate |
| **Record** | Every target ends as refuted, proved, open with its checked range, or already known; results get a generated certificate page | A registry entry |

The stages feed each other. A failed search shows which properties always hold in small cases, and the proof is tried
again with them. A negative result means only what its tool allows: exhaustive generation and SAT clear every object up to
a size, a construction clears only its family, and annealing proves nothing. New search code is first tested on cases with
known answers. Prior work comes first because several groups now settle fresh conjectures within days of posting.

## Using the framework

The method is written as [playbooks](docs/playbooks/README.md) that a person or an AI agent can follow ([agent instructions](AGENTS.md)).
The Python package handles the bookkeeping and the common searches:

```bash
pip install -e .                                   # or the Docker image / dev container
python -m nontheorems scan --category math.CO --max 200 --out research/scans/co.jsonl   # harvest conjectures from full texts
python -m nontheorems rank research/scans/co.jsonl           # reading list by triage score
python -m nontheorems priorwork "<phrase>"          # arXiv, OEIS, GitHub code and issues
python -m nontheorems graphcheck "gamma <= n/2" --orders 3-10 --connected   # every graph in range
python -m nontheorems graphcheck "..." --optimise 30 --connected           # optimise the violation beyond that
python -m nontheorems new <id> --title "..." --ref <source> --statement "..."
python -m nontheorems validate | verify --ci | tables
lean verify/lean/Nontheorems/Wowii425e.lean                # a Lean certificate (core library only)
```

| Folder | Contents |
|:--|:--|
| [`registry/`](registry) | One entry per conjecture: statement, source, status, range checked, prior work, verify steps |
| [`notes/`](notes) | One short paper per result, written for the authors of the original statement |
| [`problems/`](problems) | The full search record for each conjecture, including the searches that found nothing |
| [`nontheorems/`](nontheorems) | Command line; graph search over nauty, SAT encoding, invariant library, squarefree scans, annealing |
| [`src/`](src) | Search programs, one folder per topic |
| [`verify/`](verify) | Independent checks, with the per-result [certificates](verify/certificates), stored [witnesses](verify/results) and [Lean proofs](verify/lean) |
| [`docs/`](docs) | The [playbooks](docs/playbooks/README.md), the full [registry table](docs/REGISTRY.md), [related work](docs/related-work.md), the [verify guide](docs/verify.md) and figures |
| [`research/`](research) | Working notebook, arXiv and OEIS scans, the benchmark of known-false conjectures, and page templates |
| [`site/`](site), [`tests/`](tests) | The project page and the unit tests |

The project page is at [nahatav.github.io/nontheorems](https://nahatav.github.io/nontheorems/). To add a conjecture, a counterexample or a tool, see [CONTRIBUTING.md](.github/CONTRIBUTING.md). [Related work](docs/related-work.md)
covers the projects we learned from and others doing similar work, among them [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures),
the [Erdős problems database](https://github.com/teorth/erdosproblems) and [OpenEvolve](https://github.com/codelion/openevolve).

## Citation

If you use the framework or its results, please cite this repository, and cite the original source of each conjecture.

```bibtex
@software{nahata2026nontheorems,
  title  = {Nontheorems: Searching for Counterexamples to Conjectures with AI},
  author = {Nahata, Valmik},
  year   = {2026},
  url    = {https://github.com/nahatav/nontheorems},
  note   = {Version 0.2.0}
}
```

GitHub's "Cite this repository" button reads the same details from [CITATION.cff](CITATION.cff).

## Scope and license

The framework finds and checks candidates; it does not replace expert review, and a misread statement would defeat
every computer check. "No earlier source" means that our searches, dated in each entry, found none. The framework does not
depend on a particular AI model. Code is under [Apache-2.0](LICENSE); text, figures and data under [CC BY 4.0](LICENSE-docs).
