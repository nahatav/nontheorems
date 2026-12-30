<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/title-dark.png"><img src="docs/figures/title-light.png" alt="An Open Search for Counterexamples with AI" width="100%"></picture></p>

<p align="center">
<a href="#results"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-results-dark.png"><img src="docs/figures/button-results-light.png" alt="Results" width="100"></picture></a>&nbsp;
<a href="notes/README.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-notes-dark.png"><img src="docs/figures/button-notes-light.png" alt="Notes" width="86"></picture></a>&nbsp;
<a href="docs/methods.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-methods-dark.png"><img src="docs/figures/button-methods-light.png" alt="Methods" width="106"></picture></a>&nbsp;
<a href="RESULTS.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-proofs-dark.png"><img src="docs/figures/button-proofs-light.png" alt="Details" width="96"></picture></a>&nbsp;
<a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/button-changes-dark.png"><img src="docs/figures/button-changes-light.png" alt="Changelog" width="116"></picture></a>
</p>

<br>

This project is an open framework for testing published conjectures beyond the small cases where they were checked. An AI model reads a conjecture and attempts a proof. The step where the proof fails tells an exact computer search what to look for.

The method and an overview of the results are described in the paper [An Open Search for Counterexamples with AI](https://nahatav.github.io/nontheorems/paper/).

<br>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/figures/framework-v2-dark.png"><img src="docs/figures/framework-v2-light.png" alt="The framework. Collect: 25,875 arXiv abstracts, of which 2,861 state a conjecture and 1,884 of those are not on public lists; prior work is searched first, and a conjecture is kept if a finite example could refute it and it is still open. Prove: a chain of steps from claim to proof; where a step fails, ask what kind of object makes it fail. Its properties describe a possible counterexample, and the search returns patterns in small cases. Estimate: expected failures grow with size, and the search should reach the size where they pass one. Search: every small case, growing families and guided descent, using SAT, integer programming, exact solvers and annealing. Verify: the search program and a separate program must agree exactly, then Lean and minimality proofs, then the literature is searched again. Record: refuted (certificate page), proved (proof written), still open (range stated) or already known (source credited)." width="100%"></picture>

<sub>The framework. Each dot is ten abstracts. Proof, estimate and search run together, and each one steers the others. A candidate counts only after separate code confirms it.</sub>

## Results

The results are listed on the [project page](https://nahatav.github.io/nontheorems/#results), with the review
status of each.

Each result has a [note](notes/README.md) written as a short paper: the statement as published, the counterexample, a
proof that can be checked by hand wherever the result allows one, and a script that rechecks it in seconds.
[RESULTS.md](RESULTS.md) describes every result in more detail, including those that others published first,
and lists the conjectures that survived, with the range searched.

Some of these may have been found before. Before calling a result new we search arXiv, Zenodo, GitHub, the web and
the papers that cite the source, but refutations now often appear first as preprints or in repositories, sometimes in
the same week as ours, and a search can miss them. When earlier work turns up, the result is credited to its authors
and moved to the failures published first by others. This has happened to several results, including the first one,
conjecture 425e, whose earlier refutation was pointed out by the maintainer of the list. If you know of earlier work on anything here,
please [open an issue](https://github.com/nahatav/nontheorems/issues). [How far to trust these results](docs/trust.md)
says what the checks cover and what they cannot rule out, and the [corrections list](docs/corrections.md) records
every change of credit.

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
