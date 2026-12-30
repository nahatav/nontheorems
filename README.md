# An Open Search for Counterexamples with AI

[Paper](https://nahatav.github.io/nontheorems/paper/) ·
[Project page](https://nahatav.github.io/nontheorems/) ·
[Dataset](https://huggingface.co/datasets/vnahata/open-search-counterexamples) ·
[Notes](notes/README.md) ·
[Changelog](CHANGELOG.md)

This project is an open framework for testing published conjectures beyond the small cases where they were checked. An AI model reads a conjecture and attempts a proof. The step where the proof fails tells an exact computer search what to look for.

## Overview

Each conjecture is taken from a paper, a survey, a conjecture list or the OEIS. Earlier work is searched first, and
a conjecture is kept only if it is still open and a finite example could refute it. A candidate counts as a result
only after a second, separately written program confirms it exactly. The method is described in the
[paper](https://nahatav.github.io/nontheorems/paper/) and in [docs/methods.md](docs/methods.md).

## Results

The [project page](https://nahatav.github.io/nontheorems/#results) lists every result with its review status.
Each result has a [note](notes/README.md) written as a short paper, with the statement as published, the
counterexample, a proof wherever one is possible, and a script that rechecks it in seconds.
[RESULTS.md](RESULTS.md) gives more detail, including the conjectures that survived and the range searched.

The results are computer-checked and not yet peer reviewed. Several turned out to have been published first by
others; those are credited to their authors, and every change of credit is recorded in
[docs/corrections.md](docs/corrections.md). [docs/trust.md](docs/trust.md) says what the checks cover and what they
cannot rule out. If you know of earlier work on anything here, please
[open an issue](https://github.com/nahatav/nontheorems/issues).

## Checking a result

```bash
git clone https://github.com/nahatav/nontheorems && cd nontheorems
pip install -r requirements.txt
python -m nontheorems verify --ci     # every fast check, a few minutes
```

Each note's appendix also has a short standalone script for that result.

## Repository layout

| Folder | Contents |
|:--|:--|
| [`notes/`](notes/README.md) | One short paper per result |
| [`problems/`](problems/README.md) | The full search record for each conjecture, including searches that found nothing |
| [`registry/`](registry/README.md) | One entry per conjecture: source, status, range checked and prior work |
| [`verify/`](verify/README.md) | Independent checks for every result, and the Lean proofs |
| [`src/`](src/README.md) | The search programs, one folder per topic |
| [`paper/`](paper/nontheorems.pdf) | The paper and its LaTeX source |
| [`docs/`](docs/README.md) | Methods, playbooks, the full registry table and related work |

## Citation

Please cite the paper, and the original source of each conjecture.

```bibtex
@misc{nahata2026search,
  title  = {An Open Search for Counterexamples with AI},
  author = {Nahata, Valmik},
  year   = {2026},
  url    = {https://nahatav.github.io/nontheorems/paper/}
}
```

## License

Code is under [Apache-2.0](LICENSE). Text, figures and data are under [CC BY 4.0](LICENSE-docs).
