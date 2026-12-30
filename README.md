<div align="center">

# An Open Search for Counterexamples with AI

[![Paper](https://img.shields.io/badge/Paper-PDF-b31b1b?logo=adobeacrobatreader&logoColor=white)](https://nahatav.github.io/nontheorems/paper/)
[![Project page](https://img.shields.io/badge/Project-Page-1a73e8?logo=googlechrome&logoColor=white)](https://nahatav.github.io/nontheorems/)
[![Dataset](https://img.shields.io/badge/%F0%9F%A4%97%20Dataset-Hugging%20Face-ffd21e)](https://huggingface.co/datasets/vnahata/open-search-counterexamples)
[![Notes](https://img.shields.io/badge/Notes-one%20per%20result-34a853?logo=readthedocs&logoColor=white)](notes/README.md)
[![Lean 4](https://img.shields.io/badge/Lean-4-5e81ac)](verify/README.md)
[![Code license](https://img.shields.io/badge/Code-Apache%202.0-blue)](LICENSE)
[![Docs license](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](LICENSE-docs)

</div>

This project is an open framework for testing published conjectures beyond the small cases where they were checked. An AI model reads a conjecture and attempts a proof. The step where the proof fails tells an exact computer search what to look for.

The conjectures come from recent arXiv papers, journal articles and surveys, computer-generated conjecture lists such
as Written on the Wall II, problem lists and the OEIS. So far 129 have been examined: 33 turned out to be false, 5 were
proved, and 70 are still open, with the range searched recorded for each. Most of the refutations had already been
published by others, often only weeks earlier, and those are credited to their authors. Each result has a short
[note](notes/README.md) written for the authors of the original statement, with the counterexample, a proof that can be
checked by hand where the result allows one, and a script that rechecks it in seconds. The authors are then asked to
review it, and the [project page](https://nahatav.github.io/nontheorems/#results) shows where each review stands.
The results are computer-checked and not yet peer reviewed; every change of credit is recorded in the
[corrections list](docs/corrections.md).

## Getting started

```bash
git clone https://github.com/nahatav/nontheorems && cd nontheorems
pip install -r requirements.txt
python -m nontheorems verify --ci     # rerun every fast check, a few minutes
```

## Repository structure

```
notes/       one short paper per result
problems/    the search record for each conjecture, including searches that found nothing
registry/    one entry per conjecture: source, status, range checked, prior work
verify/      independent checks for every result, and the Lean proofs
src/         the search programs
paper/       the paper and its LaTeX source
docs/        methods, playbooks and related work
```

## Citation

```bibtex
@misc{nahata2026search,
  title  = {An Open Search for Counterexamples with AI},
  author = {Nahata, Valmik},
  year   = {2026},
  url    = {https://nahatav.github.io/nontheorems/paper/}
}
```

Please also cite the original source of each conjecture. If you know of earlier work on any result,
[open an issue](https://github.com/nahatav/nontheorems/issues).

## License

Code: [Apache-2.0](LICENSE). Text, figures and data: [CC BY 4.0](LICENSE-docs).
