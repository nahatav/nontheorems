<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/title-dark.png"><img src="docs/figures/title-light.png" alt="Nontheorems. Searching for counterexamples to conjectures with AI" width="100%"></picture></p>

<p align="center">
<a href="#results"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-results-dark.png"><img src="docs/figures/button-results-light.png" alt="Results" width="100"></picture></a>&nbsp;
<a href="notes/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-notes-dark.png"><img src="docs/figures/button-notes-light.png" alt="Notes" width="86"></picture></a>&nbsp;
<a href="docs/methods.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-methods-dark.png"><img src="docs/figures/button-methods-light.png" alt="Methods" width="106"></picture></a>&nbsp;
<a href="RESULTS.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-proofs-dark.png"><img src="docs/figures/button-proofs-light.png" alt="Details" width="96"></picture></a>&nbsp;
<a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-changes-dark.png"><img src="docs/figures/button-changes-light.png" alt="Changelog" width="116"></picture></a>
</p>

<br>

Nontheorems is an open framework for testing published conjectures beyond the small cases where they were checked. An AI model reads a conjecture and attempts a proof. The step where the proof fails tells an exact computer search what to look for.

The method and an overview of the results are described in the paper [An Open Search for Counterexamples with AI](https://nahatav.github.io/nontheorems/paper/).

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/framework-v2-dark.png"><img src="docs/figures/framework-v2-light.png" alt="The framework. Collect: 25,875 arXiv abstracts, of which 2,861 state a conjecture and 1,884 of those are not on public lists; prior work is searched first, and a conjecture is kept if a finite example could refute it and it is still open. Prove: a chain of steps from claim to proof; where a step fails, ask what kind of object makes it fail. Its properties describe a possible counterexample, and the search returns patterns in small cases. Estimate: expected failures grow with size, and the search should reach the size where they pass one. Search: every small case, growing families and guided descent, using SAT, integer programming, exact solvers and annealing. Verify: the search program and a separate program must agree exactly, then Lean and minimality proofs, then the literature is searched again. Record: refuted (certificate page), proved (proof written), still open (range stated) or already known (source credited)." width="100%"></picture>

<sub>The framework. Each dot is ten abstracts. Proof, estimate and search run together, and each one steers the others. A candidate counts only after separate code confirms it.</sub>

## Results

<!-- results-table:start -->
| Statement | Source | What we found | Checked by | Review |
|:--|:--|:--|:--|:--|
| [**Independent domination**](notes/wowii-425e.md) | Written on the Wall II, no. 425e | Counterexample with 12 vertices, the smallest possible; the bound can fail by any amount. | Lean kernel; SAT for minimality | ⏳ Pending |
| [**Remoteness and distance eigenvalues**](notes/jia-song.md) | [Jia and Song 2018](https://doi.org/10.1186/s13660-018-1663-5), Conj. 3.8 | Fails from 5 vertices (two triangles sharing a vertex) and for an infinite family; the stated equality case does not fit the bound. | Exact arithmetic; exhaustive search to 10 vertices | ⏳ Pending |
| [**A theorem on caterpillar trees**](notes/caterpillar-brouwer.md) | [Alali, Rani, Mir and Nisar 2026](https://doi.org/10.3934/math.2026625), Thm. 3.2, [refuted by others](https://doi.org/10.5281/zenodo.24684122) | A published theorem that fails: the 10-vertex comb has diameter 6 and breaks the bound, as do longer combs up to diameter 10. | Exact root intervals; every uniform caterpillar to 15 spine vertices | ✅ Confirmed by the authors |
| [**Largest eigenvalue of caterpillars**](notes/caterpillar-brouwer.md#5-the-largest-eigenvalue) | [Alali, Rani, Mir and Nisar 2026](https://doi.org/10.3934/math.2026625), Thm. 5.6 | A second theorem in the same paper fails: the largest eigenvalue is not at most 2.2n. For the 10-vertex comb it is at least 33, against 22. | Exact transmissions; 666 caterpillars | ⏳ Pending |
| [**Distance signless Laplacian sums**](notes/distance-brouwer.md) | [Alhevaz, Baghipur, Ganie and Pirzada 2021](https://doi.org/10.1080/03081087.2019.1679074), [refuted by others](https://doi.org/10.5281/zenodo.24984394) | Fails from 6 vertices, for trees too: six graphs at 6 vertices, 231 at 9. | Exact root intervals; exhaustive search to 9 vertices | ⏳ Pending |
| [**Unimodal intervals of graphs**](notes/smith-poset.md) | [arXiv 1806.01821](https://arxiv.org/abs/1806.01821), Conj. 5.2 | Counterexample for connected graphs at 7 vertices; for all graphs, the smallest has 8. | Lean kernel (connected case); nauty and a second program | ⏳ Pending |
| [**Eigenvalues between −1 and 0**](notes/wocjan-elphick.md) | [arXiv 1709.04009](https://arxiv.org/abs/1709.04009), withdrawn by its authors | Smaller counterexample, with 12 vertices, the smallest possible (the authors' had 31). | Exact rational inertia; factored characteristic polynomial | ⏳ Pending |
| [**Intersecting partitions**](notes/intersecting-partitions.md) | [arXiv 1304.6563](https://arxiv.org/abs/1304.6563), [refuted by others](https://arxiv.org/abs/2610.01747) | Smallest failure at 57, or at 29 with the number of parts fixed, apart from one known exception. | Two separate exact programs | ⏳ Pending |
| [**A squarefree sequence**](notes/oeis-a403966.md) | [OEIS A403966](https://oeis.org/A403966) | 1709² divides term 1589, so the term is not squarefree. | Exact integer arithmetic, two methods | ⏳ Pending |
| [**Machine-generated inequalities**](notes/autographforge.md) | [arXiv 2609.03478](https://arxiv.org/abs/2609.03478) | 158 fail, many for the same few reasons. | Certified bounds; two exact solvers | ⏳ Pending |
| [**Median eigenvalues and average degree**](notes/median-eigenvalues.md) | [arXiv 2603.27434](https://arxiv.org/abs/2603.27434), Conj. 6.4 | Fails for the Petersen graph and the 4 x 4 rook's graph taken together: 26 vertices, average degree 63/13, lower median eigenvalue -2. Copies of the two give a family. No connected counterexample found. | Exact characteristic polynomials; hand proof from the two spectra | ⏳ Pending |
<!-- results-table:end -->

Each result has a [note](notes/README.md) written as a short paper: the statement as published, the counterexample, a
proof that can be checked by hand wherever the result allows one, and a script that rechecks it in seconds.
[RESULTS.md](RESULTS.md) has the rest: smaller examples, wrong equality cases and proofs, failures that others
published first, and the conjectures that survived, with the range searched.

Some of these may have been found before. Before calling a result new we search arXiv, Zenodo, GitHub, the web and
the papers that cite the source, but refutations now often appear first as preprints or in repositories, sometimes in
the same week as ours, and a search can miss them. When earlier work turns up, the result is credited to its authors
and moved to the failures published first by others; three were moved this way on 28 December 2026. If you know of
earlier work on anything here, please [open an issue](https://github.com/nahatav/nontheorems/issues).

## Check a result

```bash
git clone https://github.com/nahatav/nontheorems && cd nontheorems
pip install -r requirements.txt
python -m nontheorems verify --ci     # every fast check, a few minutes
```

## Where things are

| Folder | Contents |
|:--|:--|
| [`notes/`](notes/README.md) | One short paper per result, written for the authors of the original statement |
| [`problems/`](problems/README.md) | The full search record for each conjecture, including the searches that found nothing |
| [`registry/`](registry/README.md) | One entry per conjecture: source, status, range checked and prior work |
| [`verify/`](verify/README.md) | Separate checks for every result, and the Lean proofs |
| [`src/`](src/README.md) | The search programs, one folder per topic |
| [`paper/`](paper/nontheorems.pdf) | The overview paper and its LaTeX source |
| [`docs/`](docs/README.md) | The [methods](docs/methods.md), playbooks, the full registry table and related work |

## Citation

If you use the framework or its results, please cite the paper, and cite the original source of each conjecture.
If you find it useful, please ⭐ star the repository; it helps the project reach more readers.

```bibtex
@misc{nahata2026search,
  title  = {An Open Search for Counterexamples with AI},
  author = {Nahata, Valmik},
  year   = {2026},
  url    = {https://nahatav.github.io/nontheorems/paper/}
}
```

The results are computer-checked and not yet peer reviewed. Code is under [Apache-2.0](LICENSE); text, figures and
data under [CC BY 4.0](LICENSE-docs).
