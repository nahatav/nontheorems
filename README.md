<div align="center">

# An Open Search for Counterexamples with AI

[![Paper](https://img.shields.io/badge/Paper-PDF-b31b1b?logo=adobeacrobatreader&logoColor=white)](https://nahatav.github.io/nontheorems/paper/)
[![Project page](https://img.shields.io/badge/Project-Page-1a73e8?logo=googlechrome&logoColor=white)](https://nahatav.github.io/nontheorems/)
[![Dataset](https://img.shields.io/badge/%F0%9F%A4%97%20Dataset-Hugging%20Face-ffd21e)](https://huggingface.co/datasets/vnahata/open-search-counterexamples)
[![Notes](https://img.shields.io/badge/Notes-one%20per%20result-34a853?logo=readthedocs&logoColor=white)](notes/README.md)
[![Lean 4](https://img.shields.io/badge/Lean-4-5e81ac)](verify/README.md)
[![Contribute](https://img.shields.io/badge/Contribute-welcome-2ea44f)](.github/CONTRIBUTING.md)
[![Code license](https://img.shields.io/badge/Code-Apache%202.0-blue)](LICENSE)
[![Docs license](https://img.shields.io/badge/Docs-CC%20BY%204.0-lightgrey)](LICENSE-docs)

</div>

This project is an open framework for testing published conjectures beyond the small cases where they were checked. An AI model reads a conjecture and attempts a proof. The step where the proof fails tells an exact computer search what to look for.

The conjectures come from recent arXiv papers, journal articles and surveys, computer-generated conjecture lists such
as Written on the Wall II, problem lists and the OEIS. So far 138 have been examined: 35 turned out to be false, 5 were
proved, and 76 are still open, with the range searched recorded for each. Besides counterexamples, the results include
counterexamples smaller than the published ones, equality cases that a published theorem states incorrectly, proofs of
conjectures, and checks that extend the range in which a conjecture is known to hold. Most of the refutations had
already been published by others, often only weeks earlier, and those are credited to their authors; for these, our
contribution is an independent check with separately written code and, where possible, an extension such as a smaller
example, a count of all counterexamples up to a given size, or an infinite family. Each result has a short note with
the counterexample, a proof that can be checked by hand where the result allows one, and a script that rechecks it in
seconds. The results are computer-checked and not yet peer reviewed, and the authors of each original statement are
asked to review them.

We are grateful to everyone who has helped with this project, including the authors of several of the original
conjectures, who took the time to check our results.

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

## Contributing

We welcome contributions of every size: checking a result in [RESULTS.md](RESULTS.md) by hand or with your own code and
opening a [result check](https://github.com/nahatav/nontheorems/issues/new?template=check-result.yml) (confirmations
and earlier sources are credited on the entry), [suggesting a conjecture](https://github.com/nahatav/nontheorems/issues/new?template=conjecture.yml)
to test, extending the range searched on one of the [open problems](docs/REGISTRY.md#open-with-the-range-checked), or
submitting a counterexample, proof or Lean formalization. Contributions from people and from AI agents are equally
welcome under the same verification rules; see the [contributing guide](.github/CONTRIBUTING.md) to get started.

## Citation

```bibtex
@misc{nahata2026search,
  title  = {An Open Search for Counterexamples with AI},
  author = {Nahata, Valmik},
  year   = {2026},
  url    = {https://nahatav.github.io/nontheorems/}
}
```

Please also cite the original source of each conjecture. If you know of earlier work on any result,
[open an issue](https://github.com/nahatav/nontheorems/issues).

## License

Code: [Apache-2.0](LICENSE). Text, figures and data: [CC BY 4.0](LICENSE-docs).
